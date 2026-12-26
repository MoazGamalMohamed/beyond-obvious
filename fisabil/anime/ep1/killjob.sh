#!/bin/bash
# killjob.sh NAME : stops a running queue job of mine with everything it started
ch() { local c; for c in $(pgrep -P $1); do ch $c; echo $c; done; }
for p in $(pgrep -f "bash /tmp/tq/$1"); do kill -STOP $p; K=$(ch $p); for k in $K; do kill -STOP $k 2>/dev/null; done; K="$K $(ch $p)"; kill -9 $p $K 2>/dev/null; done; sleep .5
