# q4.sh : the page of the paper (line 90) goes into films 1 to 13, which are rendered again; then films 14 to 17: voice and film
cd /home/user/work/eng; L() { echo "$(date +%T) $*" >> q.log; }
inst() { cp tmpP/lines/90.wav tmp$1/lines/; python3 -c "
import json; p='tmp$1/lines/lines.json'; a=json.load(open(p)); a['90']=json.load(open('tmpP/lines/lines.json'))['90']; json.dump(a,open(p,'w'),ensure_ascii=False)"; sh clk.sh $1 > tmp$1/clk.log 2>&1; }
for e in E01 E02 E03 E04 E05 E06 E07 E08 E09 E10 E11 E12 E13; do [ -f tmp$e/DONE4 ] && continue; L $e film again; inst $e; sh film.sh $e > tmp$e/filmsh.log 2>&1; touch tmp$e/DONE4; L $e DONE4; done
for e in E14 E15 E16 E17; do [ -f tmp$e/DONE4 ] && continue
[ -f tmp$e/VOICED ] || { L $e voice; (cd tmp$e; HALF=1 N=14 sh rec.sh 0 1 > rec.log 2>&1; sh chain.sh > chain.log 2>&1); sh better.sh $e >> q.log 2>&1; touch tmp$e/VOICED; }; L $e film; inst $e; sh film.sh $e > tmp$e/filmsh.log 2>&1; touch tmp$e/DONE4; L $e DONE4; done
