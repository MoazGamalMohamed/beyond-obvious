cd /home/user/inv; python3 - <<'P'
import json,os,re,glob
d=json.load(open('fullb.json'));json.dump({'lines':[l for l in d['lines'] if l[0]>500]},open('fullb5.json','w'),ensure_ascii=False)
tk={}
for k,f in json.load(open('pb5.json')).items():
    n=re.search(r'_(\d)\.wav',f)[1];os.makedirs(f'wb{n}',exist_ok=True);q=f'wb{n}/raw_{k}.wav'
    os.path.lexists(q) and os.remove(q); os.makedirs('tr',exist_ok=True); import subprocess; print(subprocess.run(['/tmp/w/vv/bin/python','trim.py','tr',os.path.realpath(f)],capture_output=True,text=True).stdout.strip()); os.symlink(os.path.realpath('tr/'+os.path.basename(f)),q)
    tk[k]=int(n)
json.dump(dict(take=tk,lead=-.08,g=.18,gap={'504':.25,'506':.2,'511':.3,'513':.35},tail=.6),open('pk5.json','w'))
P
LINES=fullb5.json WP=wb OUT=fin5 TL=tl5r.json TLTH=2 /tmp/w/vv/bin/python tlx.py pk5.json
