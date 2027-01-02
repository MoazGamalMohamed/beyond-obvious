#!/bin/sh
# try.sh X05 [N] : builds the scenes (real clock if there is one, otherwise the invented one) and lays N pictures, spread over every shot, on sheets try_1.jpg ... (18 a sheet)
X=$1; R=$(cd "$(dirname "$0")/.." && pwd); W=${WORK:-/home/user/work/eng}; T=$W/tmp$X; D=/home/user/work/d_$X; E=$W/fisabil/papers/engine; mkdir -p $T $W/fisabil/papers/$X; export NODE_PATH=$(npm root -g); python3 $E/script.py $R/$X/script.txt $T/full_.json > /dev/null; [ -f $T/full.json ] || cp $T/full_.json $T/full.json; [ -f $T/tl0.json ] || python3 $E/tl.py $T/full.json $T/tl0.json > /dev/null; C=$T/tl.json; [ -f $C ] || C=$T/tl0.json
TL=$C sh $R/engine/build.sh $X $T $D || exit 1; shift; if [ -n "$1" ]; then TS=$1; node $R/engine/shot.js $D /home/user/work/${P:-try}_1.jpg $TS 3 640 | grep -v ' ms$'; exit; fi
node $R/engine/shot.js $D x list > /tmp/$X.list; python3 - /tmp/$X.list > /tmp/$X.ts <<'P'
import json,sys
d,s=json.loads(open(sys.argv[1]).read().strip().splitlines()[-1]); t=[]
for i,(a,n) in enumerate(s):
    e=s[i+1][0] if i+1<len(s) else d
    t+=[round(a+(e-a)*k,2) for k in ((.3,.62,.93) if e-a>9 else (.4,.9))]
for i in range(0,len(t),18): print(','.join(map(str,t[i:i+18])))
P
i=0; for l in $(cat /tmp/$X.ts); do i=$((i+1)); node $R/engine/shot.js $D /home/user/work/${P:-try}_$i.jpg $l 3 640 | grep -v ' ms$'; done; echo "$i sheets"
