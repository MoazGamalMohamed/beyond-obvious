import os;os.environ['WS']='.14'
from fire18 import *
src=np.where(np.char.startswith(ty.astype('U20'),'LB3'))[0].astype(np.int64);i,q=run(ptr,J,W,n,src,150.,400.,0.,1)
u,f=np.unique(i,return_index=True);cnt=np.bincount(i,minlength=n)[u];ft=q[f];o=np.argsort(ft)
sc=A.superclass.astype(str).values
for t in (1,5,10,20,40,80,160,400): print(t,(ft<=t).sum(),'MN9' if any(ty[u[ft<=t]]=='MN9') else '')
print(pd.Series(sc[u]).value_counts().to_dict());m=u[ty[u]=='MN9'];print(m,ft[ty[u]=='MN9'],cnt[ty[u]=='MN9'])
np.savez('data/fire.npz',i=ids[i],q=q);open('data/idf.txt','w').write('\n'.join(map(str,ids[u])))
