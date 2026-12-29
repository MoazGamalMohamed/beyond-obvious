# lines4.sh BLD N SCRIPT PICK : cut the chosen takes into lines (3 parts), low priority
. /home/user/work/bld$1.sh; Q=$2; P=/home/user/work/voice3/pick$1
python3 engine/script.py $Q/script.txt $TMPD/full.json >/dev/null
python3 - $P <<'E2'
import json,sys
p=sys.argv[1]; d=json.load(open(p+'.json')); k=list(d); 
for j in range(3): json.dump({i:d[i] for i in k[j::3]},open(f'{p}_{j}.json','w'),ensure_ascii=False)
E2
for j in 0 1 2; do HOWPUZZLE=$PWD/engine/voice HF_HUB_OFFLINE=1 TH=1 nice -n 10 python3 engine/lines.py $TMPD/full.json ${P}_$j.json $TMPD/lines_$j > /tmp/ln$1_$j.log 2>&1 & done; wait; echo done > /tmp/ln$1_done
