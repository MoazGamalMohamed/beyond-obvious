# choose.py epN TAKES [old:LINES=TAKES] [bar:LINE,LINE] : the take of every line for mkpicks.py, from the listeners' files /tmp/xN_K.txt, the cuts in /tmp/lfoN_K.log and the speed
#   TAKES like 0,1,2,4  ; old:18,32=0,1,2 : these takes still have an old wording of these lines, never choose them
# cost of a take = sum of its wrong sounds; + 1.5 if something was cut off its end; + 3 a syllable/s above 7; + .7 a syllable/s below 3.6. Prints the dict and every line whose best take costs more than 2
import sys,re,json,os,subprocess
import numpy as np,soundfile as sf
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from rate import syl
ep=sys.argv[1];n=ep[2:];K=[int(k) for k in sys.argv[2].split(',')];ban=set()
for a in sys.argv[3:]:
    L,t=a.split(':')[1].split('=');ban|={(int(i),int(k)) for i in L.split(',') for k in t.split(',')}
J={l[0]:l for l in json.load(open(f'{ep}/full.json'))['lines']};S={}
OK=re.compile(os.environ.get('OK','^$'))
for k in K:
    cut={int(m) for m in re.findall(r'^(\d+) cut at',open(f'/tmp/lfo{n}_{k}.log',errors='ignore').read(),re.M)}
    bad={}
    for ln in subprocess.run([sys.executable,os.path.dirname(os.path.abspath(__file__))+'/pick.py',ep,f'/tmp/x{n}_{k}.txt'],capture_output=True,text=True).stdout.splitlines():
        m=re.match(r'(\d+) t\d: (.*)',ln)
        if m: bad[int(m[1])]=m[2]
    for i in J:
        f=f'voice/{ep}b/w{k}/raw_{i:02d}.wav'
        if (i,k) in ban or not os.path.exists(f): continue
        x,s=sf.read(f);x=x if x.ndim==1 else x.mean(1);h=s//100;m=len(x)//h;e=np.sqrt((x[:m*h].reshape(m,h)**2).mean(1));on=(e>np.percentile(e,95)*.06).sum()/100;v=sum(syl(w) for w in J[i][2].split())/max(on,.05)
        b=[(float(q),w) for q,w in re.findall(r'(-[\d.]+) (\S+ \S+)',bad.get(i,'')) if not OK.search(w)]
        c=-sum(q for q,_ in b)+(1.5 if i in cut else 0)+max(0,v-7)*3+max(0,3.6-v)*.7
        S.setdefault(i,[]).append((round(c,1),k,round(v,1),i in cut,', '.join(f'{q} {w}' for q,w in b)))
T={}
for i in sorted(S):
    S[i].sort();T.setdefault(S[i][0][1],[]).append(i)
    if S[i][0][0]>2: print(i,J[i][1],J[i][3],'\n    ',' || '.join(f't{k} {c} {v}/s {"CUT " if q else ""}{b[:110]}' for c,k,v,q,b in S[i][:3]))
print('missing',[i for i in J if i not in S]);print('{'+', '.join(f'{k}: {v}' for k,v in sorted(T.items()))+'}')
