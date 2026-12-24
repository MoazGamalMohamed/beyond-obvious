# design3.py OUT NAMES SEEDS : design2.py with bvox.py: SEEDS (e.g. 1,2,3) of every new voice at the same time; prints the pitch of each one and marks the best (nearest to the middle of the range of its role)
import sys,os,numpy as np,soundfile as sf
s=open('design2.py').read();ns={'sys':sys,'os':os};a=s.index("src=open('design.py')");b=s.index("o=sys.argv[1]");import re
exec("import numpy as np,soundfile as sf,re\n"+s[a:b],ns);D,R,T,f0=ns['D'],ns['R'],ns['T'],ns['f0']
o=sys.argv[1];os.makedirs(o,exist_ok=True);names=sys.argv[2].split(',');seeds=[int(x) for x in sys.argv[3].split(',')]
for n in names: assert n in D,n
Q=[dict(id=(n,k),text=f"({D[n][0]}){D[n][1]}",ref=None,max=260) for k in seeds for n in names if not os.path.exists(f'{o}/{n}_{k}.wav')]
if Q:
    import bvox
    bvox.run(Q,lambda j,w,sr,t:(sf.write(f"{o}/{j['id'][0]}_{j['id'][1]}.wav",w,sr),print(j['id'],round(len(w)/sr,1),flush=True)),sum(map(ord,names[0]))+seeds[0])
B={}
for n in names:
    lo,hi=R[T.get(n,'m')];c=[]
    for k in range(1,13):
        p=f'{o}/{n}_{k}.wav'
        if not os.path.exists(p): continue
        x,sr=sf.read(p);x=x if x.ndim==1 else x.mean(1);f=f0(x,sr);d=len(x)/sr;ok=lo<=f<=hi and 3<=d<=11;n_=int(.03*sr);e=np.sort([20*np.log10(np.sqrt(np.mean(x[i:i+n_]**2))+1e-6) for i in range(0,len(x)-n_,n_)]);snr=e[int(.95*len(e))]-e[int(.06*len(e))];lv=20*np.log10(np.sqrt(np.mean(x**2))+1e-6);c.append((0 if ok else 1,abs(np.log(max(f,40)/np.sqrt(lo*hi)))+max(0,-24-lv)*.04+max(0,32-snr)*.03+max(0,d-8)*.1,k,f,d))
    c.sort();print(n,T.get(n,'m'),lo,hi,' | '.join(f'{k}: {f:.0f} Hz {d:.1f} s'+('' if bad else ' ok') for bad,_,k,f,d in c),flush=True);B[n]=c[0][2] if c and not c[0][0] else None
print('BEST',B);print('MISSING',[n for n in B if B[n] is None])
