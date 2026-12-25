# pv.sh OUT PREFIX LETTER SHOTS [times] : background stills
cd /home/user/film3d; exec python3 /tmp/near/gsh.py $2 $3 $4 "${5:-[0.3,0.8]}" /tmp/hh/$1.jpg > /tmp/hh/$1.log 2>&1
