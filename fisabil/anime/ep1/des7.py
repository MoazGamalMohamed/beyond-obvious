import sys;sys.path.insert(0,'/home/user/anim/ep1')
import design4 as d,os,soundfile as sf,bvox
d.D={'36H':(d.t,'a thin man of forty','breezy, playful, offended, bright and crisp')}
o='/tmp/des7';os.makedirs(o,exist_ok=True);seeds=[21,22,23,24,25,26]
Q=[dict(id=(n,k),text=f"({d.D[n][0].format(*d.D[n][1:])}, clear studio recording, standard Arabic){d.TX[(sum(map(ord,n))+k)%5]}",ref=None,max=240) for k in seeds for n in d.D if not os.path.exists(f'{o}/{n}_{k}.wav')]
bvox.run(Q,lambda j,w,sr,t:(sf.write(f"{o}/{j['id'][0]}_{j['id'][1]}.wav",w,sr),print(j['id'],round(len(w)/sr,1),flush=True)),149)
