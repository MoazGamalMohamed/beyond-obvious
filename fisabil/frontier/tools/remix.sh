# remix.sh K DIR [RN] : same clock, cleaned voices -> new final.wav (stops if the clock would move)
K=$1;D=$2;R=${3:-$1};cd /tmp/w/tools; export PYTHONPATH=/tmp/w/tools; cp ../r$R/timeline.json ../r$R/timeline.keep; cp ../$D/final.wav ../$D/final_old.wav
../v/bin/python tl$K.py > /tmp/w/$D/tl.log 2>&1
python3 - $R <<'P' || { echo "$D CLOCK MOVED"; exit 1; }
import json,sys
a,b=[json.load(open(f'/tmp/w/r{sys.argv[1]}/timeline.{x}')) for x in ('json','keep')]
def f(x):
    if isinstance(x,dict): return [v for k in sorted(x) for v in f(x[k])]
    if isinstance(x,list): return [v for y in x for v in f(y)]
    return [x]
p,q=f(a),f(b);m=max([abs(u-v) for u,v in zip(p,q) if isinstance(u,(int,float)) and isinstance(v,(int,float))]+[0]) if len(p)==len(q) else 99
print('clock differs by',m);sys.exit(m>.03)
P
cp ../r$R/timeline.keep ../r$R/timeline.json; RR=/tmp/w/r$R FF=/tmp/w/$D ../v/bin/python mix$K.py > ../$D/mix.log 2>&1; ffmpeg -nostats -i ../$D/final.wav -af ebur128=peak=true -f null - 2>&1 | tail -12 | grep "I:\|Peak:" | tr -d '\n'; echo " $D mixed"
