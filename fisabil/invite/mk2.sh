cd /home/user/inv; python3 - <<'P'
import json,os,re,glob
d=json.load(open('full.json'));json.dump({'lines':[l for l in d['lines'] if l[0]>200]},open('full2.json','w'),ensure_ascii=False)
tk={}
for k,f in json.load(open('p2.json')).items():
    n=re.search(r'_(\d)\.wav',f)[1];os.makedirs(f'w{n}',exist_ok=True);q=f'w{n}/raw_{k}.wav'
    os.path.lexists(q) and os.remove(q); os.makedirs('tr',exist_ok=True); import subprocess; print(subprocess.run(['/tmp/w/vv/bin/python','trim.py','tr',os.path.realpath(f)],capture_output=True,text=True).stdout.strip()); os.symlink(os.path.realpath('tr/'+os.path.basename(f)),q)
    tk[k]=int(n)
json.dump(dict(take=tk,lead=-.08,g=.18,gap={'203':.25,'206':.35,'210':.28,'213':.4},tail=.6),open('pk2.json','w'))
P
LINES=full2.json WP=w OUT=fin2 TL=tl2r.json TLTH=2 /tmp/w/vv/bin/python tlx.py pk2.json
