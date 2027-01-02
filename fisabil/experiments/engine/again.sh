#!/bin/sh
# again.sh X03 3,201,503 7,8,9,10 : lines whose WORDS changed in script.txt: puts their old takes away, records new ones (use new take numbers), listens, chooses, makes the clock again
X=$1; L=$2; K=$3; R=$(cd "$(dirname "$0")/.." && pwd); export WORK=${WORK:-/home/user/work/eng}; export X T=$WORK/tmp$X E=$WORK/fisabil/papers/engine P=${PY:-/home/user/work/vv/bin/python}; export V=$E/voice HALF=1 N=14 VREF=$WORK/vref HOWPUZZLE=$E/voice PYTHONPATH=$E/voice
cp $R/$X/script.txt $WORK/fisabil/papers/$X/; cd $T; mkdir -p old; $P $E/script.py $R/$X/script.txt full.json > /dev/null; python3 $E/tl.py full.json tl0.json > /dev/null
for i in $(echo $L | tr , ' '); do n=$(printf %03d $i); mv takes/${n}_*.wav m/${n}_*.flac old/ 2>/dev/null; rm -f t0/${n}_*.wav; done
$P $V/say.py full.json takes $K $L >> rec.log 2>&1 && sh $R/engine/mark.sh Z > markZ.log 2>&1; F=; for i in $(echo $L | tr , ' '); do F="$F $(ls $T/m/$(printf %03d $i)_*.flac)"; done; $P $V/taa.py taaZ.json $X $F > taaZ.log 2>&1; sh $R/engine/clock.sh > clock.log 2>&1; for i in $(echo $L | tr , ' '); do grep "^$i " markZ.log; done; cat clock.log | tail -5
