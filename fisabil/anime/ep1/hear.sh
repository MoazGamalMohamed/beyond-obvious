# chk4.sh EPDIR TAG files... : both listeners on raw files (raw_NN.wav), one process, ~1.3 s a line (same numbers as chk3.sh)
PY=/home/user/voice/v/bin/python; EP=$1; TAG=$2; shift 2; cd /home/user/anim/ep1; A=(); for f in "$@"; do i=$(basename $f .wav); i=${i#raw_}; A+=("$f:$((10#$i))"); done
echo "== gop"; LINES=../$EP/full.json TH=${TH:-4} $PY pear.py gop2.py ../$EP/gop${TAG}.json "${A[@]}" 2>&1 | grep -v -i -E "warn|Loading weights"
