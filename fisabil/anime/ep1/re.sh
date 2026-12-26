# re.sh N : after ck of take 0, reads the weak lines of film N twice more (takes 1,2) and checks them. Extra lines: EXTRA="5 6"
N=$1; cd /home/user/anim
/home/user/voice/v/bin/python ep1/choose.py ep$N 0 2>&1 | grep -v missing > /tmp/ch${N}_0.txt; python3 /tmp/strict.py $N 0 > /tmp/st${N}_0.txt
L=$(python3 - $N "$EXTRA" <<'P'
import re,sys
n,x=sys.argv[1:3]; s={int(a) for a in x.split()}
t=open(f'/tmp/ch{n}_0.txt').read().split('\n')
for i,l in enumerate(t[:-1]):
    m=re.match(r'(\d+) [A-Z] ',l); q=re.match(r'\s+t0 ([\d.]+)',t[i+1])
    if m and q and float(q[1])>=4: s.add(int(m[1]))
for l in open(f'/tmp/st{n}_0.txt'):
    m=re.match(r'(-[\d.]+) \| (\d+) ',l)
    if m and float(m[1])<=-1: s.add(int(m[2]))
print(','.join(map(str,sorted(s))))
P
)
echo "$N lines $L" > /tmp/re$N.log
[ -n "$L" ] || exit 0
cd ep1; R=../voice/ep${N}b/; N=12 VREF=$R /home/user/voice/v/bin/python sayb.py ../ep$N/full.json ../voice/ep${N}b/v 1,2 $L
/tmp/ck.sh $N 1 2
