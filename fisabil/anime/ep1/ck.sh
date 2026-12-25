#!/bin/bash
# ck.sh N K [K2..]: gate, leak cut, listening for film N, takes K
N=$1; shift; cd /home/user/anim/ep1; export LINES=../ep$N/full.json; P=/home/user/voice/v/bin/python; T=$1; rm -f /tmp/ck${N}_$T.done
for K in "$@"; do VD=../voice/ep${N}b/v WP=../voice/ep${N}b/w $P gate.py $K > /tmp/g${N}_$K.txt 2>&1; done
for K in "$@"; do ./leakfix.sh ep$N voice/ep${N}b $K > /tmp/lfo${N}_$K.log 2>&1; bash hear.sh ep$N $K ../voice/ep${N}b/w$K/raw_*.wav > /tmp/x${N}_$K.txt 2>/dev/null; done
echo done > /tmp/ck${N}_$T.done
