# leak.sh EP TAG files(raw_NNN.wav)... : one process, all threads (what was heard is kept in /tmp/emc, so the later checks do not listen again)
PY=/home/user/voice/v/bin/python; EP=$1; TAG=$2; shift 2; cd /home/user/anim/ep1; A=(); for f in "$@"; do i=$(basename $f .wav); i=${i#raw_}; A+=("$f:$((10#$i))"); done
LINES=${LN:-../$EP/full.json} TH=${TH:-4} $PY pear.py leak.py /tmp/lk_${TAG}a.json "${A[@]}" > /tmp/lk_${TAG}a.txt 2>/tmp/lk_${TAG}a.err
