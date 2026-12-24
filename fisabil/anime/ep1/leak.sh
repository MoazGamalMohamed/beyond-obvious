# leak.sh EP TAG files(raw_NNN.wav)... : two processes
PY=/home/user/voice/v/bin/python; EP=$1; TAG=$2; shift 2; cd /home/user/anim/ep1; A=(); for f in "$@"; do i=$(basename $f .wav); i=${i#raw_}; A+=("$f:$((10#$i))"); done; n=${#A[@]}; h=$(((n+1)/2))
LINES=${LN:-../$EP/full.json} TH=2 $PY leak.py /tmp/lk_${TAG}a.json "${A[@]:0:$h}" > /tmp/lk_${TAG}a.txt 2>/tmp/lk_${TAG}a.err & LINES=${LN:-../$EP/full.json} TH=2 $PY leak.py /tmp/lk_${TAG}b.json "${A[@]:$h}" > /tmp/lk_${TAG}b.txt 2>/tmp/lk_${TAG}b.err & wait
