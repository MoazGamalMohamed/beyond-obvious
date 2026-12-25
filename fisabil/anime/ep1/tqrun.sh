#!/bin/bash
# one heavy listening/recording job at a time: runs /tmp/tq/NNN_*.sh in order
while pgrep -f "[s]ayb.py|[l]eak.py|[g]op2.py" > /dev/null; do sleep 2; done
while [ ! -f /tmp/tq/stop ]; do f=$(ls /tmp/tq/*.sh 2>/dev/null | head -1); if [ -z "$f" ]; then sleep 3; continue; fi; b=$(basename $f .sh); bash $f > /tmp/tq/done/$b.log 2>&1; mv $f /tmp/tq/done/$b.sh; touch /tmp/tq/done/$b.ok; done
