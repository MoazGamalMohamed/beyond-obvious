# rec.sh SET TAKES [IDS] : records (SET.say.json) and listens (SET.json); takes go to L/SET/t, marks to L/SET/best_TAKES/pick.txt
cd /home/user/inv; export VREF=$PWD/vref N=8 TH=4 PY=/tmp/w/vv/bin/python HALF=1; V=/home/user/src_ugoeus/fisabil/topology/engine/voice; S=$1;K=$(echo $2|tr , _);D=L/$S;T=$D/t$K; mkdir -p $T
N=14 $PY /home/user/src_0bsr3w/fisabil/papers/engine/voice/say.py L/$S.say.json $T $2 $3 > $D/say_$K.log 2>&1; sh $V/listen.sh L/$S.json $T $D/best_$K > $D/listen_$K.log 2>&1; echo DONE >> $D/listen_$K.log
