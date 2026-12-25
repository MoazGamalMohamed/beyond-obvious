import json,subprocess,sys
N=sys.argv[1];tl=json.load(open(f'/home/user/anim/ep{N}/tl.json'));L={l['i']:l for l in tl['lines']};a=[]
for i in map(int,sys.argv[3].split()):
    l=L[i]
    for f in map(float,(sys.argv[4] if len(sys.argv)>4 else '.35 .8').split()): a.append(f"{sys.argv[2]}:{l['t0']+f*(l['t1']-l['t0']):.2f}")
subprocess.run(['/home/user/voice/v/bin/python','/tmp/grab.py',f'/tmp/fr/zl{N}.jpg','340','5']+a)
