"""redo.py RN : compares the clock with timeline.keep and prints the scenes that must be drawn again (their times or the captions over them changed)"""
import json,sys
R=f'/tmp/w/r{sys.argv[1]}';a,b=[json.load(open(f'{R}/timeline.{x}')) for x in ('json','keep')];S=set()
assert abs(a['E']-b['E'])<1e-6 and len(a['shots'])==len(b['shots'])
for p,q in zip(a['shots'],b['shots']):
    if any(abs(p.get(k,0)-q.get(k,0))>1e-3 for k in set(p)|set(q) if k!='shot' and isinstance(p.get(k,0),(int,float))): S.add(p['shot'])
for p,q in zip(a['lines'],b['lines']):
    if p!=q:
        t0,t1=min(p['t0'],q['t0'])-.4,max(p['t1'],q['t1'])+.9
        S|={s['shot'] for s in a['shots'] if s['a']<t1 and s['e']>t0}
print(' '.join(s['shot'] for s in a['shots'] if s['shot'] in S))
