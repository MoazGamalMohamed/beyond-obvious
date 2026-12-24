cd /home/user/anim/ep1; k=$1; a=(); n=0; for f in $(ls finalF/*.wav | sort); do i=$(basename $f .wav); [ $((n%2)) = $k ] && a+=("$f:$((10#$i))"); n=$((n+1)); done
TH=2 /home/user/voice/v/bin/python gop.py /tmp/gf$k.json ${a[@]} > /tmp/gf$k.log 2>&1
