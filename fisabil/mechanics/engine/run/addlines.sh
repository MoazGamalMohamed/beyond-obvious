# addlines.sh BLD Q TAG : cut only lines of the pick not cut yet (or cut from another take), into lines_TAG (TAG = one digit 3..9, higher than the ones before); the takes cut are kept in work/cut_BLD.json
. /home/user/work/bld$1.sh; P=/home/user/work/voice3/pick$1
python3 - $P $TMPD $3 /home/user/work/cut_$1.json <<'P'
import json,sys,glob,os
p,T,t,c=sys.argv[1:]; d=json.load(open(p+'.json')); old={}
for f in glob.glob(T+'/lines_[0-9]/lines.json'): old.update({str(int(k)):1 for k in json.load(open(f))})
cut=json.load(open(c)) if os.path.exists(c) else {k:v for k,v in d.items() if str(int(k)) in old}
n={k:v for k,v in d.items() if str(int(k)) not in old or cut.get(k)!=v}; print('new',len(n)); json.dump(n,open(f'{p}_{t}.json','w')); cut.update(n); json.dump(cut,open(c,'w'))
P
HOWPUZZLE=$PWD/engine/voice HF_HUB_OFFLINE=1 TH=4 python3 engine/lines.py $TMPD/full.json ${P}_$3.json $TMPD/lines_$3 > /tmp/ln$1_$3.log 2>&1; tail -1 /tmp/ln$1_$3.log
