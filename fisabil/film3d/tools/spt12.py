import json,sys,glob,re
sys.argv=['x'];src=open('/tmp/film/K1/fin.py').read().split('def font')[0]
import os,math
__file__='/tmp/film/K1/fin.py';exec(src)
new=set();keep=set();bad=0
for p in sorted(glob.glob('/tmp/film/ZZ/final/timeline.json')):
    for l in json.load(open(p))['lines']:
        if 'tts' not in l: continue
        t=[w['w'] for w in l['words']]; bad+=len(t)!=len(l['words'])
        if len(t)!=len(l['words']): print(p[10:13],[w['show'] for w in l['words']])
        for k,w in enumerate(l['words']):
            if k<len(t):
                r=spell(t[k],w['show'],t[k-1] if k else '')
                if r!=w['show']: new.add(r)
                elif r.endswith('ه'): keep.add(r)
D='/home/user/beyond-obvious/fisabil/film3d/jobs/'
for F in ('F12','F6'):
    for a in json.load(open(D+F+'/voice_job.json'))['lines']:
        t=a[2].split()
        for k,x in enumerate(t):
            p=re.sub('[^\u0621-\u063a\u0641-\u064a]','',x);r=spell(x,p,t[k-1] if k else '')
            (new if r!=p else keep if p.endswith('ه') else set()).add(r)
print(bad);print(' '.join(sorted(new)));print();print(' '.join(sorted(keep)))
