# fin1.sh N FEM F : after setpk: pauses, timeline, speed, extra sounds after a line, listening to all final clips, bundles, foreign letters, stills of every line
N=$1; FEM=$2; F=${3:-.95}; K=$((N+1)); P=/home/user/voice/v/bin/python; export NODE_PATH=$(npm root -g); cd /home/user/anim/ep$N
F=$F $P mkpicks.py > /tmp/mk$N.log 2>&1; export LINES=full.json FEM WP=../voice/ep${N}b/w OUT=final TL=tl.json; for k in 0 1 2; do PRE=$k/3 TLTH=1 $P ../ep1/tl.py picks.json > /tmp/tlp$N$k.log 2>&1 & done; wait; $P ../ep1/tl.py picks.json > /tmp/tl$N.log 2>&1; export -n LINES WP OUT TL
cd ..; rm -rf /tmp/dk$N ep$N/final/pre_dh; $P ep1/dehum.py ep$N tl.json final /tmp/dk$N > /tmp/dk_$N.log 2>&1; ENV=1 $P ep1/dhput.py ep$N tl.json final /tmp/dk$N >> /tmp/dk_$N.log 2>&1 # steady noise and stray syllables out
 { tail -1 /tmp/mk$N.log; python3 ep1/rate.py ep$N tl.json | tail -4
rm -rf /tmp/b$N; mkdir /tmp/b$N; for f in ep$N/final/[0-9]*.wav; do ln -s $PWD/$f /tmp/b$N/raw_$(basename $f); done
$P ep1/burst.py /tmp/b$N > /tmp/bu$N.txt 2>&1; cat /tmp/bu$N.txt | tail -30; python3 ep1/automute.py ep$N /tmp/bu$N.txt; } > /tmp/fin$N.txt 2>&1
( rm -f ep$N/gop_fin.json; (cd ep1; TH=4 bash hear.sh ep$N _fin ../ep$N/final/[0-9]*.wav > /tmp/xf$N.txt 2>/dev/null); python3 /tmp/strict.py $N _fin > /tmp/stf$N.txt 2>&1 ) & HP=$! # listening runs beside the pictures
npx esbuild src/main$K.js --bundle --outfile=/tmp/m$K.js --log-level=error && mv /tmp/m$K.js out/main$K.js; npx esbuild src/tease$N.js --bundle --outfile=/tmp/t$N.js --log-level=error && mv /tmp/t$N.js out/tease$N.js
node latscan.js main$K.js ../ep$N/tl.json > /tmp/lat$N.txt 2>&1
L=$(python3 -c "import json;print(len(json.load(open('ep$N/full.json'))['lines']))"); A=$((L/3)); B=$((2*L/3))
[ -n "$NOSTILL" ] || { bash /tmp/rs.sh $N "0 $A" fa .6 & bash /tmp/rs.sh $N "$((A+1)) $B" fb .6 & bash /tmp/rs.sh $N "$((B+1)) $((L-1))" fc .6 & wait; }
wait $HP; echo FIN1 $N >> /tmp/fin$N.txt
