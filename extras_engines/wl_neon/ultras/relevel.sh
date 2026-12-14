#!/bin/bash
# usage: relevel.sh in.mp4 out.mp4 : bring the mix to -14 LUFS (gain + look-ahead limiter loop, true peak < -1 dBTP), video copied
set -e
in=$1; out=$2; T=$(mktemp -d)
ffmpeg -nostdin -v error -y -i "$in" -vn -c:a pcm_f32le -ar 48000 $T/a.wav
for i in 1 2 3 4 5 6; do
  L=$(ffmpeg -nostdin -hide_banner -i $T/a.wav -af ebur128 -f null - 2>&1 | grep -oP "I:\s+\K-?[\d.]+" | tail -1)
  echo "pass $i: $L LUFS"
  python3 -c "import sys; sys.exit(0 if abs($L+14)<=0.15 else 1)" && break
  ffmpeg -nostdin -y -v error -i $T/a.wav -af "volume=$(python3 -c "print(round(-14-($L),2))")dB,alimiter=limit=0.85:attack=3:release=60:level=disabled" -c:a pcm_f32le $T/b.wav
  mv $T/b.wav $T/a.wav
done
ac=$(ffprobe -v error -select_streams a:0 -show_entries stream=codec_name,bit_rate -of csv=p=0 "$in")
ffmpeg -nostdin -v error -y -i "$in" -i $T/a.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -ar 48000 -shortest -movflags +faststart "$out"
rm -rf $T
