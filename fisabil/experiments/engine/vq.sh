#!/bin/sh
# vq.sh : records the films one after another: every XNN with script.txt and a file XNN/ready whose voice is not done. Ends after 40 quiet minutes
R=$(cd "$(dirname "$0")/.." && pwd); W=${WORK:-/home/user/work/eng}; q=0; while [ $q -lt 80 ]; do n=; for d in $R/X??; do x=$(basename $d); [ -f $d/ready ] && [ ! -f $W/tmp$x/voice.done ] && { n=$x; break; }; done; if [ -n "$n" ]; then echo "$(date -u +%H:%M) $n starts"; sh $R/engine/voice.sh $n; touch $W/tmp$n/voice.done; echo "$(date -u +%H:%M) $n ends"; q=0; else sleep 30; q=$((q+1)); fi; done
