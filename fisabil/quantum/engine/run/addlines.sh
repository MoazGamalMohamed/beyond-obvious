# addlines.sh BLD Q TAG : cut only lines of the pick not cut yet, into lines_TAG (TAG = one digit 3..9)
. /home/user/work/bld$1.sh; P=/home/user/work/voice3/pick$1
python3 - $P $TMPD $3 <<'P'
import json,sys,glob
p,T,t=sys.argv[1:]; d=json.load(open(p+'.json')); old={}
for f in glob.glob(T+'/lines_[0-9]/lines.json'): old.update({str(int(k)):1 for k in json.load(open(f))})
n={k:v for k,v in d.items() if str(int(k)) not in old}; print('new',len(n)); json.dump(n,open(f'{p}_{t}.json','w'))
P
HOWPUZZLE=$PWD/engine/voice HF_HUB_OFFLINE=1 TH=4 python3 engine/lines.py $TMPD/full.json ${P}_$3.json $TMPD/lines_$3 > /tmp/ln$1_$3.log 2>&1; tail -1 /tmp/ln$1_$3.log
