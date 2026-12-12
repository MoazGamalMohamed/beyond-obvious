#!/bin/bash
# usage: master.sh <take.wav> <IZ90N>   -> micro_tests/motivational/IZ90N/song.m4a at -14 LUFS (gain + look-ahead limiter loop)
set -e
D=/mnt/project-files/studio/micro_tests/motivational/$2; T=/home/user/mot/feb/$2; mkdir -p $D $T
cp "$1" $T/m.wav
for i in 1 2 3 4 5; do
  L=$(ffmpeg -nostdin -hide_banner -i $T/m.wav -af ebur128 -f null - 2>&1 | grep -oP "I:\s+\K-?[\d.]+" | tail -1)
  echo "pass $i: $L LUFS"
  python3 -c "import sys; sys.exit(0 if abs($L+14)<=0.2 else 1)" && break
  ffmpeg -nostdin -y -v error -i $T/m.wav -af "volume=$(python3 -c "print(round(-14-($L),2))")dB,alimiter=limit=0.8:attack=4:release=80:level=disabled" -c:a pcm_f32le $T/m2.wav
  mv $T/m2.wav $T/m.wav
done
ffmpeg -nostdin -y -v error -i $T/m.wav -c:a aac -b:a 192k -ar 44100 $D/song.m4a
ffmpeg -nostdin -hide_banner -i $D/song.m4a -af ebur128 -f null - 2>&1 | grep -oP "I:\s+\K-?[\d.]+ LUFS" | tail -1
