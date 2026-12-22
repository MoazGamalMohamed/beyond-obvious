# fix.sh SCENE CODE f,f,f : draw these frames of a film 1 scene for real into /tmp/fx/CODE (film 1's own code)
cd /tmp/f1code/fisabil/film3d; AT=$(python3 -c "print(','.join(str((int(f)+.5)/24) for f in '$3'.split(',')))")
/opt/blender/blender -b --disable-autoexec -noaudio --python-exit-code 1 -P render.py -- $1 /tmp/film/$2/final/timeline.json /tmp/fx/$2 --at $AT --res 1920x1080 --spp 24 2>&1 | grep -E '^\[r\]|rror|line '
