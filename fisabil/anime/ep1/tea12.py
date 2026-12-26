# tea12.py N CHOOSEFILE : for the teaser lines 0-11, prints LINE=TAKE where the chosen take has a finding of the strict check (also WEAK) and another take has none or a clearly milder one
import ast,re,subprocess,sys,json
n,f=sys.argv[1:3];d=ast.literal_eval(open(f).read().strip().splitlines()[-1]);old=re.search(r'old:([\d,]+)=([\d,]+)',' '.join(sys.argv[3:]));ban={(int(a),int(b)) for a in old[1].split(',') for b in old[2].split(',')} if old else set()
ch={l:k for k,v in d.items() for l in v if l<12};import glob
K=sorted({int(re.search(r'_(\d+)\.txt',p)[1]) for p in glob.glob(f'/tmp/x{n}_[0-9]*.txt')});F={}
from concurrent.futures import ThreadPoolExecutor as E
def one(k): return k,subprocess.run(['python3','/tmp/strict.py',n,str(k)],capture_output=True,text=True).stdout
for k,o in E(4).map(one,K):
    for x in o.split('\n'):
        m=re.match(r'(-?[\d.]+) \| (\d+) ',x)
        if m: F.setdefault((int(m[2]),k),(float(m[1]),x[:120]))
import os
for l,k in sorted(ch.items()):
    c=F.get((l,k))
    if not c: continue
    b=max((F.get((l,q),(9,''))[0],-q) for q in K if (l,q) not in ban and os.path.exists(f'/home/user/anim/voice/ep{n}b/w{q}/raw_{l:02d}.wav'))
    print('#',l,'take',k,c,'best',b,file=sys.stderr)
    if -b[1]!=k and b[0]>c[0]+1: print(f'{l}={-b[1]}',end=' ')
