# picks the cells drawn in film 18 and lists their skeleton files
import pandas as pd,numpy as np
a=pd.read_feather('ann.feather');t=a[(a.status=='Traced')&a.superclass.notna()].copy()
print(len(t), t.somaLocation.notna().sum())
rng=np.random.default_rng(18)
take=dict(ol_intrinsic=1300,cb_intrinsic=1500,vnc_intrinsic=500,visual_projection=500,vnc_sensory=150,ol_sensory=150,cb_sensory=250,ascending_neuron=200,descending_neuron=250,vnc_motor=120,visual_centrifugal=120,cb_motor=60)
ids=[]
for k,n in take.items():
    s=t[t.superclass==k];ids+=list(s.bodyId.iloc[rng.choice(len(s),min(n,len(s)),replace=False)])
sp=t[t.type.isin(['DNp01','MN9','CT1','LB3a','LB3b','LB3c','LB3d','LB1a','LB1b','LB1c','LB1d','LB1e','LB2a','LB2b','LB2c','LB2d'])]
ids=list(dict.fromkeys(list(sp.bodyId)+ids));print(len(ids),sp.type.value_counts().to_dict())
open('ids.txt','w').write('\n'.join(map(str,ids)))
s=t[t.somaLocation.notna()];xyz=np.array([list(v) for v in s.somaLocation],dtype=np.float32);print(xyz.min(0),xyz.max(0),xyz.shape)
