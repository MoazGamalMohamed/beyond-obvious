#!/bin/bash
# one heavy listening/recording job at a time: runs /tmp/tq/NNN_*.sh in order; while films are being drawn (2+ renderers) recordings wait (they carry the word wait4draw) and jobs from /tmp/tqf run instead
while pgrep -f "[s]ayb.py|[l]eak.py|[g]op2.py" > /dev/null; do sleep 2; done
while [ ! -f /tmp/tq/stop ]; do f=$(ls /tmp/tq/*.sh 2>/dev/null | head -1)
if [ -z "$f" ] || { grep -q wait4draw $f && [ $(pgrep -fc "[r]ender3.js") -gt 1 ]; }; then f=$(ls /tmp/tqf/*.sh 2>/dev/null | head -1); fi
if [ -z "$f" ]; then sleep 3; continue; fi; b=$(basename $f .sh); while [ $(df --output=avail -m / | tail -1) -lt 900 ]; do echo "disk full, waiting $(date +%H:%M)"; sleep 20; done; bash $f > /tmp/tq/done/$b.log 2>&1; mv $f /tmp/tq/done/$b.sh; touch /tmp/tq/done/$b.ok; done
