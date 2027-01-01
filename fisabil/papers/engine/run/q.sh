# voice queue: any tmpEN with a file READY gets recorded, listened to and put on the clock, one after another
cd /home/user/work/eng
while :; do for d in tmpE0[5-9] tmpE1[0-7]; do [ -f $d/READY ] && [ ! -f $d/VOICED ] || continue; echo "$(date +%T) $d start" >> q.log; (cd $d; HALF=1 N=14 sh rec.sh 0 1 2 > rec.log 2>&1; sh chain.sh > chain.log 2>&1; touch VOICED); echo "$(date +%T) $d done" >> q.log; done; sleep 5; done
