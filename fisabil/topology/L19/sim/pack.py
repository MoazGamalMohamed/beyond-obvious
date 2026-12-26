"""pack.py RESULTS OUT.json : the numbers of the five simulations of Lecture 19 in the short form that the board pages read. Films are kept as bytes."""
import json, sys
import numpy as np

R, O = sys.argv[1:3]; J = lambda n: json.load(open(f'{R}/{n}.json')); r = lambda x, n=4: np.asarray(x, float).round(n).tolist()
P, C, S, W, Q = (J(n) for n in ('pairs', 'copies', 'strip', 'walk', 'road')); i = P['island']; none = lambda L, n=3: [[[None if v is None else round(v, n) for v in q] for q in l] for l in L]

out = dict(island=dict(x=i['x'], y=i['y'], hills=i['hills'], J=r(i['J'], 4)[::2], levels=r(i['levels'])[::2], arrow=i['arrow'], state=i['state']), ladder={k: r(v) for k, v in P['ladder'].items()}, many={k: [round(v['single']), v.get('all', 0)] for k, v in P['many'].items()})
m = C['map']; out['map'] = dict(m=r(m['m'], 3), up=r(m['up'], 3), down=r(m['down'], 3)); out['push'] = [dict(m=round(p['m'], 2), s=p['s'], rows=r(p['rows'], 2), film=r(p['film'], 3), count=r(p['count'], 4)) for p in C['push']]
s = S['slow']; out['slow'] = dict(k=r(s['k'], 4), **{n: [dict(at=o['at'], inside=r(o['inside'], 3), lines=none(o['lines'])) for o in s[n]] for n in ('turning', 'magnet', 'ordinary')})
out['walk'] = {n: dict(up=r(w['up'], 3), down=r(w['down'], 3), right=r(w['right'], 3), left=r(w['left'], 3), film=w['film']) for n, w in W.items()}
h = Q['hills']; three = lambda x: [r(np.median(x, 1)), r(np.min(x, 1)), r(np.max(x, 1))]; out['hills'] = dict(U=r(h['U'], 2), **{n: three(np.array(h[n])) for n in ('plain', 'turning', 'wire')})
out['magnet'] = {k: r(v) for k, v in Q['magnet'].items()}; out['angle'] = {k: r(v) for k, v in Q['angle'].items()}; g = Q['sheets']; out['sheets'] = dict(L=r(g['L'], 0), T={n: three(np.array(v)) for n, v in g['T'].items()})
json.dump(out, open(O, 'w'), separators=(',', ':')); print('packed', round(len(json.dumps(out)) / 1000), 'kB', {k: len(json.dumps(v)) // 1000 for k, v in out.items()})
