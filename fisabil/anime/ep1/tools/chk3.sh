# chk3.sh EPDIR VOICEDIR TAG files... : both listeners on the given raw files (raw_NN.wav), two processes each
PY=/home/user/voice/v/bin/python; EP=$1; TAG=$2; shift 2; cd /home/user/anim/ep1; F=("$@"); n=${#F[@]}; h=$(((n+1)/2)); A=(); for f in "${F[@]}"; do i=$(basename $f .wav); i=${i#raw_}; A+=("$f:$((10#$i))"); done
LINES=../$EP/full.json TH=2 $PY gop.py ../$EP/gop${TAG}a.json "${A[@]:0:$h}" > /tmp/g${TAG}a.log 2>&1 & LINES=../$EP/full.json TH=2 $PY gop.py ../$EP/gop${TAG}b.json "${A[@]:$h}" > /tmp/g${TAG}b.log 2>&1 & wait
TH=2 $PY /tmp/dec.py "${F[@]:0:$h}" > /tmp/d${TAG}a.txt 2>&1 & TH=2 $PY /tmp/dec.py "${F[@]:$h}" > /tmp/d${TAG}b.txt 2>&1 & wait
echo "== gop"; cat /tmp/g${TAG}a.log /tmp/g${TAG}b.log | grep -v -i warn; echo "== dec"; cat /tmp/d${TAG}a.txt /tmp/d${TAG}b.txt | grep -v -i warn
