# The map of the fly brain put to work: every traced cell of the male fly (Berg et al. 2026, male-cns.janelia.org, CC BY) is a leaky integrate-and-fire cell,
# joined by its real connections; same recipe as Shiu et al., Nature 2024: rest -52 mV, threshold -45 mV, 20 ms, synapse 5 ms, delay 1.8 ms, refractory 2.2 ms,
# .275 mV a synapse, pairs with 5 synapses or more, sign from the predicted messenger (GABA and glutamate: minus).
import numpy as np,pandas as pd,sys,time,json
from numba import njit
z=np.load('data/adj.npz');ids=z['ids'];k=z['W']>=5;I,J,W=z['I'][k],z['J'][k],z['W'][k].astype(np.float32);n=len(ids)
nt=pd.read_feather('data/nt.feather',columns=['body','consensus_nt','predicted_nt']);nt=nt[nt.body.isin(ids)].set_index('body');s=np.ones(n,np.float32)
c=nt.consensus_nt.astype(str).reindex(ids).fillna('unclear').values;p=nt.predicted_nt.astype(str).reindex(ids).fillna('unclear').values
c=np.where(np.isin(c,['unclear','nan','None']),p,c);s[np.isin(c,['gaba','glutamate','histamine'])]=-1
print(pd.Series(c).value_counts().to_dict(),len(I))
o=np.argsort(I,kind='stable');I,J,W=I[o],J[o],W[o]*s[I[o]]*float(__import__('os').environ.get('WS','.14'));ptr=np.searchsorted(I,np.arange(n+1)).astype(np.int64)
@njit(cache=True)
def run(ptr,J,W,n,src,rate,T,on,seed,dt=.1):
    np.random.seed(seed);v=np.zeros(n,np.float32);g=np.zeros(n,np.float32);ref=np.zeros(n,np.int32);D=18;buf=[[0][:0] for _ in range(D)]
    S=int(T/dt);si=[];st=[];a=np.exp(-dt/5.);b=dt/20.
    for q in range(S):
        for i in buf[q%D]:
            for e in range(ptr[i],ptr[i+1]): g[J[e]]+=W[e]
        f=[0][:0]
        for i in range(n):
            if ref[i]>0: ref[i]-=1;g[i]*=a;continue
            v[i]+=(g[i]-v[i])*b;g[i]*=a
            if v[i]>7.: f.append(i);v[i]=0;g[i]=0;ref[i]=22
        if q*dt>=on:
            for i in src:
                if np.random.random()<rate*dt/1000: f.append(i)
        buf[q%D]=f
        for i in f: si.append(i);st.append(q*dt)
    return np.array(si),np.array(st)
A=pd.read_feather('data/ann.feather',columns=['bodyId','type','superclass','somaLocation']).drop_duplicates('bodyId').set_index('bodyId').reindex(ids);ty=A.type.astype(str).values
if __name__=='__main__':
    mn=np.where(ty=='MN9')[0]
    for g in sys.argv[1:]:
        src=np.where(np.char.startswith(ty.astype('U20'),g))[0].astype(np.int64);t=time.time();i,q=run(ptr,J,W,n,src,150.,400.,0.,1)
        print(g,len(src),'cells that fired',len(np.unique(i)),'MN9 Hz',[round((i==m).sum()/.4,1) for m in mn],round(time.time()-t,1),flush=True)
