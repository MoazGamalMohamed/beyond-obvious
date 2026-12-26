#!/bin/bash
# ck.sh N K [K2..]: gate, leak cut, listening for film N, takes K (small takes: three takes at the same time)
N=$1; shift; cd /home/user/anim/ep1; export LINES=../ep$N/full.json; P=/home/user/voice/v/bin/python; T=$1; rm -f /tmp/ck${N}_$T.done
for K in "$@"; do VD=../voice/ep${N}b/v WP=../voice/ep${N}b/w $P gate.py $K > /tmp/g${N}_$K.txt 2>&1 & [ $(jobs -rp | wc -l) -ge 4 ] && wait -n; done; wait
one() { ./leakfix.sh ep$N voice/ep${N}b $1 > /tmp/lfo${N}_$1.log 2>&1; bash hear.sh ep$N $1 ../voice/ep${N}b/w$1/raw_*.wav > /tmp/x${N}_$1.txt 2>/dev/null; }
M=0; for K in "$@"; do c=$(ls ../voice/ep${N}b/w$K/raw_*.wav 2>/dev/null | wc -l); [ $c -gt $M ] && M=$c; done
if [ $M -lt 24 ]; then for K in "$@"; do (export NP=1 TH=1; one $K) & [ $(jobs -rp | wc -l) -ge 3 ] && wait -n; done; wait; else for K in "$@"; do one $K; done; fi
echo done > /tmp/ck${N}_$T.done
