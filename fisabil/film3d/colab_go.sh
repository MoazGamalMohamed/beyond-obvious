#!/bin/bash
# Start everything on a Colab notebook: bash bo/fisabil/film3d/colab_go.sh WORKER [OUT]   (re-running resumes)
# One notebook only (Colab rules: no second account, no spread-out workers); WORKER is always A. OUT = folder for the results; without Google Drive use /content/film and take the tars from OUT/pack.
cd "$(dirname "$0")"
W=${1:-A}; O=${2:-/content/drive/MyDrive/fs_film_frames}
[ -n "$2" ] || [ -d /content/drive/MyDrive ] || { echo "Drive is not connected"; exit 1; }
mkdir -p "$O"
for p in colab_queue.py colab_render.py colab_voice.py colab_pack.py; do pkill -f "python3* $p"; done
pkill -x blender; sleep 2
nohup python colab_pack.py "$O" > /content/p.log 2>&1 &
nohup python colab_queue.py $W render "$O" > /content/r.log 2>&1 &
nohup sh -c "sleep 60; python colab_queue.py $W voice '$O'" > /content/v.log 2>&1 &
sleep 1
tail -F /content/r.log /content/v.log /content/p.log 2>/dev/null | grep --line-buffered -E '^\[(r|v|p)\]|rror|memory'
