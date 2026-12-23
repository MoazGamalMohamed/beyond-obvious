"""apply_rew.py N REWFILE MINTAKE : put rewordings {0-based line: text} into film N's script, voice job and gate files; prints LINES_ ids"""
import json,re,sys,subprocess,os
n,rf,mt=sys.argv[1:4];exec(open(rf).read());D=f'/home/user/beyond-obvious/fisabil/film3d/jobs/F{n}'
p=f'{D}/film{n}_movie_script.txt';o=[];k=-1
for l in open(p).read().split('\n'):
    if l[:3] in('B |','Z |'):
        k+=1
        if k in R: f=l.split('|');f[1]=' '+R[k]+(' ' if len(f)>2 else '');l='|'.join(f)
    o.append(l)
open(p,'w').write('\n'.join(o))
subprocess.run(['python3','/home/user/beyond-obvious/fisabil/film3d/tools/voicejob.py',D,n],check=True)
V=json.load(open(D+'/voice_job.json'))['lines'];W=f'/tmp/film/F{n}W/';os.makedirs(W,exist_ok=True)
json.dump([l[1:] for l in V],open(W+'lines.json','w'),ensure_ascii=False)
if int(mt):
    try: M=json.load(open(W+'mintake.json'))
    except Exception: M={}
    M.update({str(i):int(mt) for i in R});json.dump(M,open(W+'mintake.json','w'))
print(','.join(str(1001+i) for i in sorted(R)))
