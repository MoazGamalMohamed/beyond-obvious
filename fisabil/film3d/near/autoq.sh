# autoq.sh FILMPREFIX LETTER scenes... -> /tmp/hh/a_<CODE>.json + /tmp/hh/auto<F>.txt
cd /home/user/film3d; F=$1; L=$2; shift 2
for m in $*; do f=$(basename $(ls f$F${m}_*.py)); timeout 1200 nice -n 3 /opt/blender/blender -b --disable-autoexec -noaudio -P /tmp/near/auto.py -- $f $L$m /tmp/hh/a_$L$m.json 2>&1 | grep -E "^\[auto\]|Error" >> /tmp/hh/auto$F.txt; done; echo done >> /tmp/hh/auto$F.txt
