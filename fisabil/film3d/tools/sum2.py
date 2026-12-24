import re,glob,json,os
W=os.environ.get('W','/tmp/film/F2W/');L=json.load(open(W+'lines.json'));ok={};bad={}
try: MT=json.load(open(W+'mintake.json'))
except Exception: MT={}
for p in sorted(glob.glob(W+'ear_*.log')):
    k=re.search(r"ear_(\d+)",p)[1]
    for m in re.finditer(r'^line (\d+) (OK|XX)\s+both-ears (\d+)\s+one-ear (\d+)(.*?)(?=^line|\Z)',open(p).read(),re.M|re.S):
        i=int(m[1])
        if int(k)<MT.get(str(i),0): continue
        BB=re.findall(r'BOTH\s+(\S+): (.*)',m[5])
        if m[2]!='OK' and BB and all(w.endswith('هْ') and re.fullmatch(r'ear1 \[h\]->\[(?:-|t i|t u)\]\s+ear2 \[h\]->\[-\]\s*',r) for w,r in BB): ok.setdefault(i,[]).append((int(m[4])+len(BB),k));continue
        if m[2]!='OK' and BB and all('مْب' in w and re.fullmatch(r'ear1 \[m\]->\[n\]\s+ear2 \[m\]->\[n\]\s*',r) for w,r in BB): ok.setdefault(i,[]).append((int(m[4])+len(BB),k));continue   # m before b: the listeners write n
        if m[2]=='OK': ok.setdefault(i,[]).append((int(m[4]),k))
        else: bad.setdefault(i,[]).append(k+': '+' ; '.join(re.sub(r'\s+',' ',x) for x in re.findall(r'BOTH\s+(.*)',m[5])))
try: AC=json.load(open(W+'accept.json'))                       # {line: take} heard by me as right although the listeners complain
except Exception: AC={}
for i,k in AC.items(): ok[int(i)]=[(0,str(k))]
json.dump({i:sorted(v)[0][1] for i,v in ok.items()},open(W+'best.json','w'))
print('clean',len(ok),'not yet',len(set(bad)-set(ok)))
for i in sorted(set(bad)-set(ok)): print(i,L[i][0],L[i][1]);[print('     ',b[:200]) for b in bad[i]]
