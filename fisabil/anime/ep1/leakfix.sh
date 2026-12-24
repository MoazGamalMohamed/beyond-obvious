#!/bin/bash
# leakfix.sh EP VOICEDIR K [files]: after gate.py K: test every line for extra speech, cut it off (the uncut file is kept as wK/uncut/), test again; what is still bad must be recorded again
PY=/home/user/voice/v/bin/python; EP=$1; W=/home/user/anim/$2/w$3; TAG=${EP}_$3; cd /home/user/anim/ep1; F=(${4:-$W/raw_*.wav}); bash leak.sh $EP $TAG "${F[@]}"
python3 - $TAG > /tmp/lf_$TAG.txt <<'P'
import json,sys
for h in 'ab':
    try: R=json.load(open(f'/tmp/lk_{sys.argv[1]}{h}.json'))
    except FileNotFoundError: continue
    for w,r in R.items():
        z=[min(x[k][0] for x in r['r']) for k in range(3)];M=[max(x[k][0] for x in r['r']) for k in range(3)]
        if max(z)>=3 or max(M)>=6 or (z[2]>=2 and (1-max(x[2][2] for x in r['r']))*r['dur']>.45): print(w,r['line'])
P
[ -s /tmp/lf_$TAG.txt ] || { echo "no extra speech in ${#F[@]} lines"; exit; }
mkdir -p $W/uncut; while read f i; do cp -n $f $W/uncut/; done < /tmp/lf_$TAG.txt; LINES=../$EP/full.json $PY trimleak.py $W $(while read f i; do echo $W/uncut/$(basename $f):$i; done < /tmp/lf_$TAG.txt) 2>/dev/null | grep cut
LINES=../$EP/full.json $PY leak.py /tmp/lk_${TAG}_after.json $(while read f i; do echo $f:$i; done < /tmp/lf_$TAG.txt) 2>/dev/null; echo "cut: $(wc -l < /tmp/lf_$TAG.txt) of ${#F[@]}"
