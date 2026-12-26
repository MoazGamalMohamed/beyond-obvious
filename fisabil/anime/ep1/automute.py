# automute.py epN BURSTS.txt : a sound that comes back .3 s or more after the speech has ended (burst.py) belongs to no word: silent in the mix (mute.json), mouth shut. Look at the closer ones by eye
import sys,json,re
E,F=sys.argv[1:3];T=json.load(open(E+'/tl.json'));L={l['i']:l for l in T['lines']};M={}
for m in re.finditer(r'raw_(\d+)\.wav speech ends ([\d.]+), comes back ([\d.]+)-([\d.]+)',open(F).read()):
    i=int(m[1]);a,b,c=map(float,m.groups()[1:])
    if b-a<.3: continue
    M[str(i)]=round(min(a+.12,b-.06),2);l=L[i]
    for f in range(int((l['t0']+b-.03)*24),int((l['t0']+c+.06)*24)+1):
        for e in ('env','vis'):
            if f<len(T[e][l['who']]): T[e][l['who']][f]=0
json.dump(M,open(E+'/mute.json','w'));json.dump(T,open(E+'/tl.json','w'),ensure_ascii=False);print('silent after',M)
