# gs.sh SCENE.py CODE t1,t2.. : stills at these times -> /tmp/gs_CODE.jpg
cd /home/user/film3d; O=$(mktemp -d /tmp/gs.XXXX)
GRIPLOG=1 timeout 170 /opt/blender/blender -b --disable-autoexec -noaudio --python-exit-code 1 -P render.py -- $1 /tmp/film/$2/final/timeline.json $O --at $3 --res ${4:-800x450} --spp 8 > $O/log 2>&1
grep -hE "^\w*Error|^\[grip|line [0-9]+, in" $O/log | cut -c1-200 | tail -20
montage $O/c_*.png -tile ${5:-2}x -geometry +3+3 /tmp/gs_$2.jpg
