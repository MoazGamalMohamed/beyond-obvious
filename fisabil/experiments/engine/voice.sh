#!/bin/sh
# voice.sh X04 : the whole voice of a film, in rounds: 2 takes of every line, 2 more of the weak ones, 3 more of the ones that are still weak; then the best takes, the clock (tl.json) and a list of what is still weak (weak.txt: reword these)
X=$1; R=$(cd "$(dirname "$0")/.." && pwd); export WORK=${WORK:-/home/user/work/eng}; export X T=$WORK/tmp$X E=$WORK/fisabil/papers/engine P=${PY:-/home/user/work/vv/bin/python}; export V=$E/voice HALF=1 N=14 VREF=$WORK/vref HOWPUZZLE=$E/voice PYTHONPATH=$E/voice
mkdir -p $T/t0 $T/l0 $T/takes $WORK/fisabil/papers/$X; cp $R/$X/script.txt $WORK/fisabil/papers/$X/; cd $T; $P $E/script.py $R/$X/script.txt full.json > /dev/null; python3 $E/tl.py full.json tl0.json > /dev/null
weak() { $P - "$1" <<'Y'
import json,sys,os
sys.path.insert(0,os.environ['HOWPUZZLE']); from choose import rank
M=json.load(open('m/marks.json')); J={l[0]:l[2] for l in json.load(open('full.json'))['lines']}; lim=float(sys.argv[1])
try: lost={k.split('/')[-1][:-5] for k,v in json.load(open('taa.json')).items() if any(w[2]<0 for w in v['in'])}
except Exception: lost=set()
# a take with a lost ending of ة does not count
out=[]
for i,r in M.items():
    b=min([rank(x)+(3 if f"{int(i):03d}_{x['take']}" in lost else 0) for x in r]); 
    if b>lim: out.append((i,round(b,1),r[0]['why'][:3],J[int(i)]))
if len(sys.argv)>1 and os.environ.get('SAY'): [print(*o) for o in out]
else: print(','.join(o[0] for o in out))
Y
}
round() { $P $V/say.py full.json takes $2 $3 >> rec.log 2>&1 && sh $R/engine/mark.sh $1 > mark$1.log 2>&1; F=$(for k in $(echo $2 | tr , ' '); do ls $T/m/*_$k.flac 2>/dev/null; done); $P $V/taa.py taa$1.json $X $F > taa$1.log 2>&1; sh $R/engine/clock.sh > clock.log 2>&1; }
round A 0,1; W=$(weak 2); echo "$X second round: $W"; [ -n "$W" ] && round B 2,3 $W; W=$(weak 3); echo "$X third round: $W"; [ -n "$W" ] && round C 4,5,6 $W
SAY=1 weak 3 > weak.txt; cat weak.txt clock.log; echo "$X VOICE"; touch voice.done
