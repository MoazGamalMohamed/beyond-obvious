# the queue from here on: two takes of film 5, the new lines of films 2 and 3, then films 6 to 17 with two takes each
cd /home/user/work/eng; L() { echo "$(date +%T) $*" >> q.log; }
n=$(python3 -c "import json;print(len(json.load(open('tmpE05/full.json'))['lines']))")
while [ $(ls tmpE05/takes/*_1.wav 2>/dev/null | wc -l) -lt $n ]; do sleep 3; done; sleep 2
kill $1 $2; pkill -f "rec.sh 0 1 2"; pkill -f voice/say.py; sleep 1; L tmpE05 two takes done; (cd tmpE05; echo RECDONE >> rec.log; sh chain.sh > chain.log 2>&1; touch VOICED); L tmpE05 done
for d in tmpE02x tmpE03x; do L $d start; (cd $d; HALF=1 N=14 sh rec.sh 0 1 2 > rec.log 2>&1; sh chain.sh > chain.log 2>&1; touch VOICED); L $d done; done
for d in tmpE0[6-9] tmpE1[0-7]; do [ -f $d/READY ] && [ ! -f $d/VOICED ] || continue; while [ -f HOLD ]; do sleep 2; done; L $d start; (cd $d; HALF=1 N=14 sh rec.sh 0 1 > rec.log 2>&1; sh chain.sh > chain.log 2>&1; touch VOICED); L $d done; done
