# redo.sh EN IDS : (IDS = film: only the film again) four more takes of weak lines, the choice and the clock again, then the film again
if [ "$2" = film ]; then cd /home/user/work/eng; sh film.sh $1 > tmp$1/filmsh.log 2>&1; exit; fi
cd /home/user/work/eng/tmp$1; export IDS=$2; HALF=1 N=14 sh rec.sh 4 5 6 7 > rec3.log 2>&1; mkdir -p t0 m; sh mark.sh C > mark3.log 2>&1
V=$PWD/../fisabil/papers/engine/voice; P=/home/user/work/vv/bin/python; export HOWPUZZLE=$V PYTHONPATH=$V
$P $V/taa.py taa.json $1 $(ls $PWD/m/*_[4567].flac) >> taa.log 2>&1; cp clock.log clock2.log; sh clock.sh > clock.log 2>&1; cd ..
cp tmpP/lines/90.wav tmp$1/lines/; python3 -c "
import json; p='tmp$1/lines/lines.json'; a=json.load(open(p)); a['90']=json.load(open('tmpP/lines/lines.json'))['90']; json.dump(a,open(p,'w'),ensure_ascii=False)"; sh clk.sh $1 > tmp$1/clk.log 2>&1
sh film.sh $1 > tmp$1/filmsh.log 2>&1
