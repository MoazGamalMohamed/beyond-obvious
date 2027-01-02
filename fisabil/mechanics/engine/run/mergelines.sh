# mergelines.sh BLD Q : lines_0..2 -> lines, clock with the real voice, list of short pauses
. /home/user/work/bld$1.sh; mkdir -p $TMPD/lines
python3 - $TMPD $2 <<'E'
import json,sys,shutil,glob
T,Q=sys.argv[1:]; r={}
for j in range(10):
    d=f'{T}/lines_{j}'
    if not glob.glob(d+'/lines.json'): continue
    r.update({str(int(k)):v for k,v in json.load(open(d+'/lines.json')).items()})
    for f in glob.glob(d+'/*.wav'): shutil.copy(f,T+'/lines/')
ids=[int(l.split('|')[0]) for l in open(Q+'/script.txt',encoding='utf8') if l.split('|')[0].isdigit()]
print(len(r),len(ids),'missing',[i for i in ids if str(i) not in r]); json.dump({str(i):r[str(i)] for i in ids},open(T+'/lines/lines.json','w'),ensure_ascii=False)
E
python3 engine/tl.py $TMPD/full.json $TMPD/tl.json $TMPD/lines/lines.json | tail -1
sed "s#M01/script.txt#$2/script.txt#" engine/voice/pauses.py > /tmp/pauses_$2.py; python3 /tmp/pauses_$2.py $TMPD/lines | tail -20
