#!/bin/sh
# vq.sh : one heavy job at a time. First the film (fin.sh) of every XNN whose pictures were checked with the real clock (tmpXNN/go), then the voice of the next XNN with script.txt and XNN/ready. Ends after 40 quiet minutes
R=$(cd "$(dirname "$0")/.." && pwd); W=${WORK:-/home/user/work/eng}; q=0; while [ $q -lt 80 ]; do n=; f=; for d in $R/X??; do x=$(basename $d); [ -f $W/tmp$x/go ] && [ ! -f $W/tmp$x/film.done ] && { f=$x; break; }; done
[ -z "$f" ] && for d in $R/X??; do x=$(basename $d); [ -f $d/ready ] && [ ! -f $W/tmp$x/voice.done ] && { n=$x; break; }; done
if [ -n "$f" ]; then echo "$(date -u +%H:%M) $f film starts"; DIST=/home/user/work/f_$f sh $R/engine/fin.sh $f > $W/tmp$f/fin.log 2>&1; touch $W/tmp$f/film.done; echo "$(date -u +%H:%M) $f film ends"; q=0
elif [ -n "$n" ]; then echo "$(date -u +%H:%M) $n voice starts"; sh $R/engine/voice.sh $n; touch $W/tmp$n/voice.done; echo "$(date -u +%H:%M) $n voice ends"; q=0; else sleep 30; q=$((q+1)); fi; done
