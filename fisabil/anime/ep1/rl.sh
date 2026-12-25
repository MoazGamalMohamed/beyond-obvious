# rl.sh N "line line ..." TAG [fraction] [TL] : stills of single lines of case N
cd /home/user/anim; timeout 230 bash stl2.sh main$(($1+1)) ep$1 ${5:-tl.json} /tmp/s$1_$3 "$2" "${4:-.6}" .25 2>&1 | grep -iE "fail|err" > /tmp/s$1_$3.log
