# gop.sh OUT.json file:line ...   (both listeners, two processes)
cd /tmp/w/f2; export LINES=/tmp/w/f2/full.json TH=2 HOWPUZZLE=/tmp/w/src/fisabil/howpuzzle PYTHONPATH=/tmp/w/tools:/tmp/w/src/fisabil/howpuzzle
o=$1; shift; n=$(( ($#+1)/2 )); (/tmp/w/v/bin/python ../tools/gop2.py ${o}A.json "${@:1:$n}" > ${o}A.log 2>&1 &); [ $# -gt 1 ] && (/tmp/w/v/bin/python ../tools/gop2.py ${o}B.json "${@:$((n+1))}" > ${o}B.log 2>&1 &); true
