#!/bin/bash
# ear.sh wDIR lines -> log
cd /home/user/f3/fisabil/howpuzzle; exec /home/user/voice/v/bin/python ear.py /home/user/anim/ep1/$1 ${2:+--lines $2} > /home/user/anim/ep1/ear_$1.log 2>&1
