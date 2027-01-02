# choose.sh BLD Q NAME
cd /home/user/work/voice3; python3 - $3 $1 <<'P'
import json,glob,sys
n,b=sys.argv[1:]
for k in('ta','en'):
    r={}
    for f in sorted(glob.glob(f'{k}_{n}-*.json')):
        d=json.load(open(f)); r.update(d) if isinstance(d,dict) else None
        if not isinstance(d,dict): r=(r or [])+d
    json.dump(r,open(f'{k}{b}.json','w')); print(k,len(r))
P
cd /home/user/beyond-obvious/fisabil/mechanics; cp /home/user/work/voice3/pick$1.json /tmp/pick$1.old 2>/dev/null
python3 engine/voice/choose.py $2 /home/user/work/voice3/pick$1.json $(ls -d /home/user/work/voice3/dl/$3-*/$2) ta=/home/user/work/voice3/ta$1.json en=/home/user/work/voice3/en$1.json ${@:4}
python3 -c "
import json;a=json.load(open('/tmp/pick$1.old'));b=json.load(open('/home/user/work/voice3/pick$1.json'));print('changed',[k for k in a if a[k]!=b.get(k)])"
