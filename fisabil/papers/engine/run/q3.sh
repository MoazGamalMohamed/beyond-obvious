# the whole line after film 5's voice: films 5, 2, 3, then 6 to 17, each one from voice to finished files
cd /home/user/work/eng; L() { echo "$(date +%T) $*" >> q.log; }
while [ ! -f tmpE03x/VOICED ]; do sleep 3; done; sleep 2
for e in E05 E02 E03; do [ -f tmp$e/DONE ] && continue; L $e film; [ -d tmp${e}x ] && { sh better.sh ${e}x; python3 merge.py $e >> q.log 2>&1; } || { sh better.sh $e >> q.log 2>&1; }; sh film.sh $e > tmp$e/filmsh.log 2>&1; L $e DONE; done
for d in tmpE0[6-9] tmpE1[0-7]; do e=${d#tmp}; [ -f $d/READY3 ] && [ ! -f $d/DONE ] || continue; while [ -f HOLD ]; do sleep 2; done
[ -f $d/VOICED ] || { L $e voice; (cd $d; HALF=1 N=14 sh rec.sh 0 1 > rec.log 2>&1; sh chain.sh > chain.log 2>&1); sh better.sh $e >> q.log 2>&1; touch $d/VOICED; }; L $e film; sh film.sh $e > $d/filmsh.log 2>&1; L $e DONE; done
