# the real cells, packed for the pictures: every end point = x,y,z,way from the root (4 x uint16) + number of the cell (uint16) + thickness (uint16)
import numpy as np,pandas as pd,json
a=pd.read_feather('data/ann.feather',columns=['bodyId','type','superclass','somaLocation','somaSide']).drop_duplicates('bodyId').set_index('bodyId')
S=2.06;meta={}
CL=['ol_intrinsic','cb_intrinsic','vnc_intrinsic','visual_projection','vnc_sensory','ol_sensory','cb_sensory','ascending_neuron','descending_neuron','vnc_motor','visual_centrifugal','cb_motor']
def pack(name,shuf=False,keep=None):
    z=np.load(f'sk/{name}.npz');n=z['n'];e=np.concatenate([[0],np.cumsum(n)]);v=z['v'].reshape(-1,2,3);d=z['d'].reshape(-1,2);r=z['r'];o=np.arange(len(n))
    if shuf: o=np.random.default_rng(1).permutation(o)
    P=[];M=[];k=0
    for q,i in enumerate(o):
        s=slice(e[i],e[i+1]);D=max(1,d[s].max()) if n[i] else 1;b=np.zeros((n[i],2,6),np.uint16);b[...,:3]=np.round(v[s]/S);b[...,3]=d[s]/D*65535;b[...,4]=q;t_=a.loc[int(z['id'][i])].superclass;b[...,5]=(np.clip(r[s],8,4000)[:,None]*10).astype(int)//16*16+(CL.index(t_) if t_ in CL else 15)
        P.append(b);id=int(z['id'][i]);t=a.loc[id];k+=int(n[i]);M.append([id,str(t.type),CL.index(t.superclass) if t.superclass in CL else -1,k,round(float(D)),str(t.somaSide)])
    P=np.concatenate(P);P.tofile(f'../r20/{name}.bin');json.dump(M,open(f'../r20/{name}.json','w'));print(name,len(o),len(P),P.nbytes>>20,'MB');return M
pack('all',True);H=pack('hero')
F=pack('fire');f=np.load('data/fire.npz');K={m[0]:i for i,m in enumerate(F)};nb=200
A=np.zeros((len(F),nb),np.float32)                       # 2 ms bins, smoothed over 8 ms
i=np.array([K.get(int(x),-1) for x in f['i']]);q=(f['q']/2).astype(int);np.add.at(A,(i[i>=0],q[i>=0]),1)
w=np.exp(-np.arange(12)/4.);A=np.stack([np.convolve(x,w)[:nb] for x in A]);A=np.clip(A/1.6,0,1);(A*255).astype(np.uint8).tofile('../r20/act.bin')
t=a.loc[a.somaLocation.notna()];an=pd.read_feather('data/ann.feather',columns=['bodyId','status','superclass']).drop_duplicates('bodyId').set_index('bodyId');t=t[(an.loc[t.index].status=='Traced')&t.superclass.notna()]
s=np.array([list(x) for x in t.somaLocation]);c=np.array([CL.index(x) if x in CL else 12 for x in t.superclass]);o=np.random.default_rng(2).permutation(len(s));B=np.zeros((len(s),4),np.uint16);B[:,:3]=np.round(s[o]/S);B[:,3]=c[o];B.tofile('../r20/soma.bin');print('somas',len(B))
