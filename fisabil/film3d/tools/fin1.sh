# fin1.sh SCENE.py CODE : tween + end with the recorder paused
J=/home/user/beyond-obvious/fisabil/film3d/jobs; V=$(pgrep -f vcpu.py); [ -n "$V" ] && kill -STOP $V; trap "[ -n \"$V\" ] && kill -CONT $V" EXIT
python3 /tmp/tween.py /tmp/film/$2/fr 2>&1 | tail -2; [ -f $J/$2/cut.json ] && python3 $J/../tools/cutscene.py $2 frames /tmp/film/$2/fr; python3 /tmp/tools/recolor.py $2 /tmp/film/$2/fr; bash /tmp/tools/end.sh $1 $2
