"""fake.py FILMDIR SCENE CODE : guessed timeline (before the voices exist), to look at stills."""
import json,sys,os
D,s,c=sys.argv[1:4];G=json.load(open(D+'/gaps.json')) if os.path.exists(D+'/gaps.json') else {};I=json.load(open(D+'/index.json'));L=json.load(open(D+'/voice_job.json'))['lines'];t=G.get(s,{}).get('-1',1.);o=[];E={'Z':[],'B':[]}
for x,l in zip(I,L):
    if x[1]!=s: continue
    W=[];t0=t
    for w in l[2].split():
        d=.16+.045*len([q for q in w if not 0x64b<=ord(q)<=0x652]);W.append(dict(w=w,t0=round(t,3),t1=round(t+d,3)));t+=d
    o.append(dict(i=l[0]-1001,who=l[1],text=l[2],t0=t0,t1=t,words=W));t+=G.get(s,{}).get(str(len(o)-1),.5)
end=t+1
for q in E: E[q]=[.5 if any(l['who']==q and l['t0']<=f/24<=l['t1'] for l in o) else 0. for f in range(int(end*24)+2)]
os.makedirs(f'/tmp/film/{c}/final',exist_ok=True);json.dump(dict(lines=o,knocks=[],env=E,end=end),open(f'/tmp/film/{c}/final/timeline.json','w'),ensure_ascii=False);print(c,len(o),round(end,1))
