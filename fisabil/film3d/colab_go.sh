#!/bin/bash
# Start everything on Colab: bash bo/fisabil/film3d/colab_go.sh CODE SCENE A B [TAKES]   (render + voices + packing; re-running resumes)
cd "$(dirname "$0")"
O=/content/drive/MyDrive/fs_film_frames
[ -d /content/drive/MyDrive ] || { echo "Drive is not connected"; exit 1; }
for p in colab_render.py colab_voice.py colab_pack.py; do pkill -f "python $p"; done
pkill -x blender; sleep 2
nohup python colab_pack.py $O > /content/p.log 2>&1 &
nohup python colab_render.py "$1" "$2" "$3" "$4" $O > /content/r.log 2>&1 &
[ -n "$5" ] && { nohup sh -c "sleep 60; python colab_voice.py jobs/M001K/voice_job.json $O/voice $5" > /content/v.log 2>&1 & }
sleep 1
tail -F /content/r.log /content/v.log /content/p.log 2>/dev/null | grep --line-buffered -E '^\[(r|v|p)\]|rror'
