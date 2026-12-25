# wd.py EP LINE:TAKE ... : word lengths of cleaned takes via tl.py
import sys,json,os,shutil,subprocess
PY='/home/user/voice/v/bin/python';ep=sys.argv[1];L={l[0]:l for l in json.load(open(f'/home/user/anim/{ep}/full.json'))['lines']}
def one(a):
    i,k=map(int,a.split(':'));w=f'/tmp/wd_{ep}_{i}_{k}';shutil.rmtree(w,ignore_errors=True);os.makedirs(w+'/w0');shutil.copy(f'/home/user/anim/voice/{ep}b/w{k}/raw_{i:02d}.wav',w+f'/w0/raw_{i:02d}.wav')
    json.dump({'lines':[L[i]],'scene':[],'order':[0]},open(w+'/full.json','w'),ensure_ascii=False);json.dump(dict(take={},lead=1,g=0,gap={},tail=1,mus0=0),open(w+'/picks.json','w'))
    r=subprocess.run([PY,'/home/user/anim/ep1/tl.py','picks.json'],cwd=w,capture_output=True,text=True,env=dict(os.environ,LINES='full.json',FEM='T',WP='w',OUT='final',TL='tl.json',OMP_NUM_THREADS='2'))
    try: l=json.load(open(w+'/tl.json'))['lines'][0]
    except Exception as e: return a+' FAIL '+r.stderr[-300:]
    return f"{a} {l['t1']-l['t0']:.2f}s  "+'  '.join(f"{x} {q[1]-q[0]:.2f}" for x,q in zip(l['show'].split(),l['words']))
for a in sys.argv[2:]: print(one(a),flush=True)
