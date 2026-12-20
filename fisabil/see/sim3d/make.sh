#!/bin/bash
# Full episode: picture (3D) + sound + mux.   ./make.sh ep_honey.js OUT.mp4
set -e
cd "$(dirname "$0")"
EP=$1; OUT=$(realpath -m "$2"); TMP=$(mktemp -d)
node render.js "$EP" "$TMP/pic.mp4"
python3 audio.py "$TMP/pic.mp4.json" "$TMP/a.wav"
ffmpeg -v error -y -i "$TMP/pic.mp4" -i "$TMP/a.wav" -c:v copy -c:a aac -b:a 192k -af loudnorm=I=-14:TP=-1.5 -shortest "$OUT"
cp "$TMP/pic.mp4.json" "$OUT.json"
rm -rf "$TMP"
