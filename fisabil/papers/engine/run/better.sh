# better.sh EN : two more takes for the lines whose best take is weak (narrator < .84, weakest window < .6, words mark >= 8), then the choice and the clock once more
cd /home/user/work/eng/tmp$1; export IDS=$(python3 - <<'X'
import re
print(','.join(m[1] for m in re.finditer(r'look at (\d+): take \S+ words ([\d.]+) line ([\d.]+) low ([\d.]+)',open('clock.log').read()) if float(m[3])<.84 or float(m[4])<.6 or float(m[2])>=8))
X
); echo "more takes: $IDS"; [ -n "$IDS" ] || exit 0
HALF=1 N=14 sh rec.sh 2 3 > rec2.log 2>&1; sh mark.sh B > mark2.log 2>&1; V=$PWD/../fisabil/papers/engine/voice; P=/home/user/work/vv/bin/python; export HOWPUZZLE=$V PYTHONPATH=$V
$P $V/taa.py taa.json ${1%x} $(ls $PWD/m/*_[23].flac | grep -v '/9[1-9]..[0-9]*_') >> taa.log 2>&1; cp clock.log clock1.log; sh clock.sh > clock.log 2>&1
