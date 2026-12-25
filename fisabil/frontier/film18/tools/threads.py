import numpy as np,json
from skimage.measure import marching_cubes
from scipy.ndimage import gaussian_filter
z=np.load('sk/stack.npz');E=z['E'];S=z['S'];u=z['u'];n=S.shape[2]
E.transpose(2,1,0).tofile('../r20/em.bin')
rng=np.random.default_rng(5);col=rng.integers(1,241,len(u));col[u==0]=0
cnt=np.zeros((len(u),n),np.int32)
for k in range(n): cnt[:,k]=np.bincount(S[:,:,k].ravel(),minlength=len(u))
al=(cnt>200).all(1)&(u!=0);c=np.where(al)[0];tot=cnt[c].sum(1);print(len(c))
want=[419]+[int(i) for i in c[np.argsort(-tot)] if i!=419 and cnt[i].max()<26000][:13]
G=[];P=[];N=[];I=[];b=0
for q,i in enumerate(want):
    col[i]=254-q;m=gaussian_filter((S[::2,::2,:]==i).astype(np.float32),(1.0,1.0,.8));m=np.pad(m,1);v,f,nn,_=marching_cubes(m,.45,step_size=1 if q==0 else 2);v-=1
    p=np.stack([(v[:,0]*2-640)/100,(360-v[:,1]*2)/100,-v[:,2]*2/100],1);k=np.stack([nn[:,0],-nn[:,1],-nn[:,2]],1)   # 100 px = 1; slice k lies at z = -.02 k
    P.append(p);N.append(k);I.append(f+b);b+=len(v);G.append([254-q,int(u[i]),sum(len(x)*3 for x in I)]);print(q,int(u[i]),len(v))
np.concatenate(P).astype(np.float32).tofile('../r20/th_p.bin');np.concatenate(N).astype(np.float32).tofile('../r20/th_n.bin');np.concatenate(I).astype(np.uint32).tofile('../r20/th_i.bin');json.dump(G,open('../r20/th.json','w'))
col[S].astype(np.uint8).transpose(2,1,0).tofile('../r20/seg.bin')
ctr=[]
for k in range(n):
    x,y=np.nonzero(S[:,:,k]==419);ctr.append([round((x.mean()-640)/100,3),round((360-y.mean())/100,3)])
json.dump(ctr,open('../r20/ctr.json','w'))
