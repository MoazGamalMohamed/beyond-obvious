# q5.sh : films 18 to 33: voice, then the film. starts when q4.sh has finished
cd /home/user/work/eng; L() { echo "$(date +%T) $*" >> q.log; }
inst() { cp tmpP/lines/90.wav tmp$1/lines/; python3 -c "
import json; p='tmp$1/lines/lines.json'; a=json.load(open(p)); a['90']=json.load(open('tmpP/lines/lines.json'))['90']; json.dump(a,open(p,'w'),ensure_ascii=False)"; sh clk.sh $1 > tmp$1/clk.log 2>&1; }
while [ ! -f tmpE17/DONE4 ]; do sleep 20; done
rm -f tmpE10/DONE4; L E10 film again; sh film.sh E10 > tmpE10/filmsh.log 2>&1; touch tmpE10/DONE4; L E10 DONE4
for n in 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33; do e=E$n; [ -f tmp$e/DONE4 ] && continue
[ -f tmp$e/VOICED ] || { L $e voice; (cd tmp$e; HALF=1 N=14 sh rec.sh 0 1 > rec.log 2>&1; sh chain.sh > chain.log 2>&1); sh better.sh $e >> q.log 2>&1; touch tmp$e/VOICED; }; L $e film; inst $e; sh film.sh $e > tmp$e/filmsh.log 2>&1; touch tmp$e/DONE4; L $e DONE4; done
