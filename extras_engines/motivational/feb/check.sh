#!/bin/bash
# usage: check.sh <wav> ... : separate vocals, then transcribe with medium.en (word times)
for w in "$@"; do
  b=$(basename "$w" .wav)
  [ -f /home/user/mot/feb/sep/htdemucs/$b/vocals.wav ] || nice -n 5 /home/user/cbx/bin/python -m demucs --two-stems=vocals -n htdemucs -j 2 -o /home/user/mot/feb/sep "$w" >/dev/null 2>&1
  v=/home/user/mot/feb/sep/htdemucs/$b/vocals.wav
  echo "##### $b"
  nice -n 5 /home/user/cbx/bin/python /home/user/mot/heardw2.py $v medium.en 0 2>/dev/null
done
echo CHECKDONE
