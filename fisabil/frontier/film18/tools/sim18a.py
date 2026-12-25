# the wiring between the traced cells: rows of the full table -> sparse arrays (i,j,w)
import pyarrow as pa,pyarrow.feather as pf,numpy as np,pandas as pd,time
t=time.time();a=pd.read_feather('data/ann.feather',columns=['bodyId','type','superclass','status','somaLocation']);t0=a[(a.status=='Traced')&a.superclass.notna()].reset_index(drop=True)
ids=np.sort(t0.bodyId.values.astype(np.int64));print(len(ids))
mm=pa.memory_map('data/w.feather');r=pa.ipc.open_file(mm);print(r.schema,r.num_record_batches)
I=[];J=[];W=[]
for b in range(r.num_record_batches):
    x=r.get_batch(b);c=x.schema.names;p=x.column(0).to_numpy(zero_copy_only=False).astype(np.int64);q=x.column(1).to_numpy(zero_copy_only=False).astype(np.int64);w=x.column(2).to_numpy(zero_copy_only=False)
    i=np.searchsorted(ids,p).clip(0,len(ids)-1);j=np.searchsorted(ids,q).clip(0,len(ids)-1);k=(ids[i]==p)&(ids[j]==q)
    I.append(i[k].astype(np.int32));J.append(j[k].astype(np.int32));W.append(w[k].astype(np.int32))
I,J,W=map(np.concatenate,(I,J,W));print(len(I),'pairs',W.sum(),'synapses',round(time.time()-t))
np.savez('data/adj.npz',ids=ids,I=I,J=J,W=W)
