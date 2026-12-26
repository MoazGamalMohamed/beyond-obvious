import sys;sys.path.insert(0,'/home/user/anim/ep1')
import design4 as d
d.D={'30L':(d.m,'a funny vain man of thirty five','lively, warm, bright and crisp'),'31S':(d.m,'an engineer of fifty','warm, practical, bright and crisp'),'33S':(d.m,'an astronomer of sixty','warm, wise, bright and crisp'),'37A':(d.t,'a thin man of forty','sharp, hurried, bright and crisp'),'37W':(d.m,'a doctor of forty five','quiet, gentle, exact, bright and crisp')}
sys.argv=['x','/tmp/des5','21,22,23,24']
import os,soundfile as sf
if 1:
 o=sys.argv[1];os.makedirs(o,exist_ok=True);seeds=[int(x) for x in sys.argv[2].split(',')];names=sys.argv[3].split(',') if len(sys.argv)>3 else list(d.D)
 Q=[dict(id=(n,k),text=f"({d.D[n][0].format(*d.D[n][1:])}, clear studio recording, standard Arabic){d.TX[(sum(map(ord,n))+k)%5]}",ref=None,max=240) for k in seeds for n in names if not os.path.exists(f'{o}/{n}_{k}.wav')]
 import bvox
 bvox.run(Q,lambda j,w,sr,t:(sf.write(f"{o}/{j['id'][0]}_{j['id'][1]}.wav",w,sr),print(j['id'],round(len(w)/sr,1),flush=True)),seeds[0]*7)
 print('done')
