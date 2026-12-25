# downloads the skeletons in ids.txt and thins them: getsk.py ids.txt OUT.npz STEP PRUNE (units of 8 nm)
import sys,numpy as np,urllib.request,time
from concurrent.futures import ThreadPoolExecutor
from numba import njit
U='https://storage.googleapis.com/flyem-male-cns/v1.0/segmentation/skeletons-malecns/skeletons-swc/%s.swc'
ids=open(sys.argv[1]).read().split();STEP=float(sys.argv[3]);PRUNE=float(sys.argv[4])
@njit(cache=True)
def thin(p,xyz,STEP,PRUNE):
    n=len(p);kids=np.zeros(n,np.int32);d=np.zeros(n,np.float32);far=np.zeros(n,np.float32);el=np.zeros(n,np.float32)
    # order: roots first
    order=np.empty(n,np.int32);first=np.full(n,-1,np.int32);nxt=np.full(n,-1,np.int32);m=0
    for i in range(n):
        if p[i]>=0: nxt[i]=first[p[i]];first[p[i]]=i
        else: order[m]=i;m+=1
    q=0
    while q<m:
        c=first[order[q]];q+=1
        while c>=0: order[m]=c;m+=1;c=nxt[c]
    for q in range(m):
        i=order[q]
        if p[i]>=0: el[i]=np.sqrt(((xyz[i]-xyz[p[i]])**2).sum());d[i]=d[p[i]]+el[i]
    for q in range(m-1,-1,-1):
        i=order[q]
        if p[i]>=0: far[p[i]]=max(far[p[i]],far[i]+el[i])
    keep=np.zeros(n,np.bool_)
    for q in range(m):                         # a twig shorter than PRUNE goes, unless it is the longest way on
        i=order[q]
        if p[i]<0: keep[i]=True;continue
        if not keep[p[i]]: continue
        keep[i]= (far[i]+el[i])>=PRUNE or (el[i]+far[i])>=far[p[i]]-1e-3
    for i in range(n):
        if keep[i] and p[i]>=0: kids[p[i]]+=1
    a=np.empty((n,2),np.int32);k=0;last=np.full(n,-1,np.int32)
    for q in range(m):
        i=order[q]
        if not keep[i]: continue
        if p[i]<0: last[i]=i;continue
        l=last[p[i]]
        if kids[i]!=1 or d[i]-d[l]>=STEP: a[k,0]=l;a[k,1]=i;k+=1;last[i]=i
        else: last[i]=l
    return a[:k],d
def one(b):
    for t in range(4):
        try:
            s=urllib.request.urlopen(U%b,timeout=40).read().decode();break
        except Exception as e:
            if t==3: return b,None
            time.sleep(1)
    s='\n'.join(l for l in s.split('\n') if l and l[0]!='#');A=np.array(s.split(),np.float32).reshape(-1,7)
    I=A[:,0].astype(np.int64);P=A[:,6].astype(np.int64);mp=np.full(max(I.max(),P.max())+2,-1);mp[I]=np.arange(len(I));p=np.where(P>=0,mp[P],-1).astype(np.int32)
    x=A[:,2:5].copy();sg,d=thin(p,x,STEP,PRUNE)
    return b,(x[sg].reshape(-1,3).astype(np.uint32),d[sg].reshape(-1).astype(np.float32),A[:,5][sg[:,1]].astype(np.float32),float(sum(np.linalg.norm(x[p>=0]-x[p[p>=0]],axis=1))))
t0=time.time();V=[];D=[];R=[];N=[];Id=[];Len=[];bad=0
with ThreadPoolExecutor(24) as ex:
    for k,(b,r) in enumerate(ex.map(one,ids)):
        if r is None: bad+=1;continue
        V.append(r[0]);D.append(r[1]);R.append(r[2]);N.append(len(r[2]));Id.append(int(b));Len.append(r[3])
        if k%500==0: print(k,round(time.time()-t0),sum(N),flush=True)
np.savez(sys.argv[2],v=np.concatenate(V),d=np.concatenate(D),r=np.concatenate(R),n=np.array(N),id=np.array(Id),len=np.array(Len));print('bad',bad,'segments',sum(N),'cable m',sum(Len)*8e-9,round(time.time()-t0))
