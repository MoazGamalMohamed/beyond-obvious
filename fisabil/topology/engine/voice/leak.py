"""leak.py: does the voice say anything that is NOT in the line? (once there was nonsense after a line in case 5: the recorder went on talking.)
Both listeners write down every sound they hear; it is laid over the written line, and runs of extra sounds before, inside and after it are reported.
   LINES=full.json python leak.py OUT.json file.wav:LINE ...      a run of 3+ extra sounds heard by both = leak
"""
import json,os,sys,numpy as np,soundfile as sf,librosa
from gop import Ear,ear
def base(p): return ear.base(p)[0]
def heard(e,E):
    a=E.argmax(-1).tolist();o=[];p=0;inv={v:t for t,v in e.ix.items()}
    for k,x in enumerate(a):
        if x!=p and x: o.append((inv[x],k/len(a)))
        p=x
    return o
def runs(exp,got):
    """edit alignment; returns the longest runs of extra sounds: before the first word, between, after the last, each with the time it starts"""
    a=[base(p) for p in exp];b=[base(p) for p,_ in got];n,m=len(a),len(b);V=set('a i u aa ii uu'.split());D=np.zeros((n+1,m+1));D[:,0]=np.arange(n+1);D[0]=np.arange(m+1)
    c=lambda x,y:0 if x==y else .6 if (x in V)==(y in V) else 1.4
    for i in range(1,n+1):
        for j in range(1,m+1): D[i,j]=min(D[i-1,j-1]+c(a[i-1],b[j-1]),D[i-1,j]+1,D[i,j-1]+1)
    i,j=n,m;ins=[]
    while i or j:
        if j and D[i,j]==D[i,j-1]+1 : ins.append((i,j-1));j-=1
        elif i and j and D[i,j]==D[i-1,j-1]+c(a[i-1],b[j-1]): i-=1;j-=1
        elif i: i-=1
        else: ins.append((i,j-1));j-=1
    R={}
    for i,j in ins: R.setdefault(i,[]).append(j)
    f=lambda ks:max(((len(R[k]),' '.join(got[j][0] for j in sorted(R[k])),round(got[min(R[k])][1],3)) for k in ks if k in R),default=(0,'',0))
    return f([0]),f(range(1,n)),f([n]),float(D[n,m])/max(1,n)
if __name__=='__main__':
    J={l[0]:l for l in json.load(open(os.environ.get('LINES','full.json')))['lines']};out=sys.argv[1];R={};K=(0,1);ears=[Ear(0),Ear(1)]
    for q in sys.argv[2:]:
        w,i=q.rsplit(':',1);i=int(i);y,sr=sf.read(w,dtype='float32');y=y if y.ndim==1 else y.mean(1);y=librosa.resample(y,orig_sr=sr,target_sr=16000) if sr!=16000 else y
        exp=[p for _,ph in ear.g2p_line(J[i][2]) if ph for p in ph];r=[runs(exp,heard(e,e.emit(y))) for e in ears];R[w]=dict(line=i,dur=len(y)/16000,r=r);z=[min(r[0][k][0],r[1][k][0]) for k in range(3)]
        if max(z)>=2 or max(max(r[0][k][0],r[1][k][0]) for k in range(3))>=6 or min(r[0][3],r[1][3])>.3: print('LEAK' if max(z)>=3 or max(max(r[0][k][0],r[1][k][0]) for k in range(3))>=6 or (z[2]>=2 and (1-max(r[0][2][2],r[1][2][2]))*len(y)/16000>.55) else 'look',i,J[i][1],'before %d inside %d after %d'%tuple(z),'| far %.2f %.2f |'%(r[0][3],r[1][3]),' / '.join(r[k][z.index(max(z))][1] for k in (0,1)),'| at %.2f of %.2fs'%(min(r[0][z.index(max(z))][2],r[1][z.index(max(z))][2])*len(y)/16000,len(y)/16000),'|',J[i][3],flush=True)
    json.dump(R,open(out,'w'),ensure_ascii=False)
