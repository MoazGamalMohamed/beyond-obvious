# rs.sh N "from to" TAG [fractions] [TL] : stills of lines from..to of case N on its own timeline
N=$1; set -- "$1" "$(seq -s' ' $2)" "$3" "${4:-.6}" "${5:-tl.json}"
cd /home/user/anim; timeout 230 bash stl2.sh main$((N+1)) ep$N $5 /tmp/s${N}_$3 "$2" "$4" .25 2>&1 | grep -iE "fail|err" > /tmp/s${N}_$3.log
