# build.py : script.txt -> full.json, with the checks (same number of words, shown text = spoken text, no damma on ة, no tanween)
import json,re
L=[];SC=[];s=0;bare=lambda x:re.sub('[^\u0621-\u064a]','',x)
for r in open('script.txt'):
    r=r.rstrip('\n')
    if r.startswith('# ') or not r.strip(): continue
    m=re.match(r'#(\d+)',r)
    if m: s=int(m[1]);print('scene',s,'starts at line',len(L));continue
    w,t,sh,st=r.split('|');a,b=t.split(),sh.split();n=len(L)
    if len(a)!=len(b): print('COUNT',n,len(a),len(b),sh)
    for p,q in zip(a,b):
        P,Q=bare(p),bare(q)
        if P!=Q and not (Q.endswith('ة') and P in (Q[:-1],Q[:-1]+'ه')): print('DIFF',n,p,q)
    if re.search('ةُ|ةٌ|ةٍ|ةً',t): print('TA',n,t)
    if re.search('[ًٌٍ]',t): print('TANWIN',n,t)
    L.append([n,w,t,sh,st]);SC.append(s)
json.dump(dict(lines=L,scene=SC,order=list(range(len(L)))),open('full.json','w'),ensure_ascii=False,indent=0);print(len(L),'lines',sum(len(l[3].split()) for l in L),'words')
