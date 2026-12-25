import numpy as np;from PIL import Image;import os
z=np.load('sk/stack.npz');E=z['E'];S=z['S'];u=z['u'];print(E.shape)
n=S.shape[2];os.makedirs('../r20/em',exist_ok=True)
# bodies which live through all slices
cnt=np.zeros((len(u),n),int)
for k in range(n): cnt[:,k]=np.bincount(S[:,:,k].ravel(),minlength=len(u))
al=(cnt>250).all(1);al[u==0]=False;c=np.where(al)[0];R=[]
for i in c:
    P=[]
    for k in range(0,n,8):
        x,y=np.nonzero(S[:,:,k]==i);P.append((x.mean(),y.mean()))
    P=np.array(P);d=np.linalg.norm(P[-1]-P[0]);mx=cnt[i].max()
    if P[:,0].min()>200 and P[:,0].max()<1080 and P[:,1].min()>130 and P[:,1].max()<590 and mx<9000: R.append((d,i,int(u[i]),cnt[i].min(),mx,P[0].round(),P[-1].round()))
R.sort(key=lambda r:-r[0]);[print(r) for r in R[:12]]
rng=np.random.default_rng(5);col=rng.integers(1,250,len(u));col[u==0]=0
if R: col[R[0][1]]=255
if len(R)>1: col[R[1][1]]=254
if len(R)>2: col[R[2][1]]=253
for k in range(n):
    Image.fromarray(E[:,:,k].T).save(f'../r20/em/e{k:03d}.jpg',quality=88);Image.fromarray(col[S[:,:,k]].T.astype(np.uint8)).save(f'../r20/em/s{k:03d}.png',compress_level=6)
