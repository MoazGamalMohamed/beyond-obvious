# go.sh FILM LETTERPREFIX FROM TO  -> /tmp/hh/nearFILM.txt
cd /home/user/film3d; for n in $(seq $3 $4); do m=$(printf %02d $n); f=$(basename $(ls f$1${m}_*.py)); timeout 900 nice -n 3 /opt/blender/blender -b --disable-autoexec -noaudio -P /tmp/near/near.py -- $f $2$m 2>&1 | grep -E "^\[near\]|Error"; done > /tmp/hh/near$1.txt 2>&1; echo done >> /tmp/hh/near$1.txt
