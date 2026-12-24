#!/bin/bash
# pear.sh wDIR lines... : listening check of these lines in two processes; prints only the failures
cd /home/user/f3/fisabil/howpuzzle; D=/home/user/anim/ep1; W=$1; shift; a=($@); n=${#a[@]}; h=$(((n+1)/2)); j() { local IFS=,; echo "$*"; }
OMP_NUM_THREADS=2 /home/user/voice/v/bin/python ear.py $D/$W --lines $(j ${a[@]:0:$h}) > $D/ear_$W.a.log 2>&1 & [ $n -gt 1 ] && OMP_NUM_THREADS=2 /home/user/voice/v/bin/python ear.py $D/$W --lines $(j ${a[@]:$h}) > $D/ear_$W.b.log 2>&1; wait
