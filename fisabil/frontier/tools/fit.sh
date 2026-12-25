# fit.sh DIR TL RN "4=1 23=2"   picks -> word times -> clock -> sound, leak check in the background
d=$1;k=$2;r=$3;cd /tmp/w/$d; python3 - "$4" $d <<'P'
import sys,json
P=dict(x.split('=') for x in sys.argv[1].split());n=len(json.load(open('full.json'))['lines'])
print(' '.join(f'{i}={P.get(str(i),0)}' for i in range(1,n+1)),file=open('picks.txt','w'))
print(' '.join(f'raw/{i:03d}_{P.get(str(i),0)}.wav:{i}' for i in range(1,n+1)),file=open('pk.txt','w'))
P
export HOWPUZZLE=/tmp/w/src/fisabil/howpuzzle PYTHONPATH=/tmp/w/tools:/tmp/w/src/fisabil/howpuzzle; rm -rf /tmp/w/$d/ln /tmp/w/$d/ln0; mkdir -p ln
(LINES=/tmp/w/$d/full.json /tmp/w/v/bin/python ../tools/leak.py leak.json $(cat pk.txt) > leak.log 2>&1 &)
FF=/tmp/w/$d OMP_NUM_THREADS=2 /tmp/w/v/bin/python ../tools/lines4.py 2>&1 | tail -1 | cut -c1-200
../v/bin/python ../tools/clean.py $d 2>&1 | grep stray; cd ../tools; ../v/bin/python tl$k.py 2>&1 | grep length; cd ..; (PYTHONPATH=/tmp/w/tools RR=/tmp/w/r$r FF=/tmp/w/$d v/bin/python tools/mix$k.py > $d/mix.log 2>&1)
tail -40 $d/mix.log | awk '{print $3}' | tr '\n' ' '; ffmpeg -nostats -i $d/final.wav -af ebur128=peak=true -f null - 2>&1 | tail -12 | grep "I:\|Peak:"
for i in 1 2 3 4 5 6 7 8; do pgrep -f leak.py >/dev/null || break; sleep 3; done; grep "LEAK\|look" $d/leak.log | cut -c1-200; pgrep -fc leak.py
