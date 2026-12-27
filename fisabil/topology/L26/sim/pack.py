"""pack.py RESULTS OUT.json : the numbers of the simulations of Lecture 26 in the short form that the board pages read

Pictures (how strongly a room is filled) are strings with one digit 0 ... z (0 ... 35) for every room."""
import json, os, sys
import numpy as np
from dance import t, turns

R, O = sys.argv[1:3]; H = os.path.dirname(os.path.abspath(__file__)); J = lambda n: json.load(open(f'{R}/{n}.json')); r = lambda x, n=3: np.asarray(x, float).round(n).tolist()
Z = '0123456789abcdefghijklmnopqrstuvwxyz'; enc = lambda a, m: ''.join(Z[int(round(min(1, max(0, v / m)) * 35))] for v in np.ravel(a))
G, V, L, P, D, Q = (J(n) for n in ('gates', 'vortex', 'ladder', 'group', 'dance', 'readings')); out = dict(kong=json.load(open(H + '/measured.json'))['kong'])
out['vortex'] = {k: dict(levels=r(V[k]['levels'], 4)) | ({'map': [enc(m, 99) for m in V[k]['map']]} if 'map' in V[k] else {}) for k in ('none', 'one', 'two')} | dict(W=36, apart=[[a, float('%.3g' % b)] for a, b, _ in V['apart']], decay=round(V['decay'], 3), **{k: V[k]['M'] for k in ('half', 'other', 'full')})
F = V['film']; out['round'] = dict(W=F['W'], R=F['R'], p=[[enc(q, 99) for q in p] for p in F['p']])
out['ladder'] = dict(half=r([v[0] if isinstance(v, list) else v for v in L['s']['levels']], 4), whole=r([v[0] if isinstance(v, list) else v for v in L['p1']['levels']], 4), rows=dict(half=r(L['s']['levels'], 4), whole=r(L['p1']['levels'], 4)), step=round(L['step'], 4), zero={k: r(L['exact']['1'][k], 4) for k in ('r', 'numeric', 'formula')})
one, two, first = G['film_one'], G['film2'], G['film1']
out['one'] = dict(L=one['L'], U=one['U'], M=G['one']['M'], back=G['one']['back'], open=[enc(v, 100) for v in one['open']], p=[[enc(np.sqrt(np.array(q) / 100), 1) for q in p] for p in zip(one['p1'], one['p2'])])
for n, f in (('two', two), ('first', first)): out[n] = dict(a=f['a'], L=f['L'], U=f['U'], open=[enc(v, 100) for v in f['open'][::2]], p=[[enc(np.sqrt(np.array(q) / 100), 1) for q in p] for p in f['p'][::2]])
out['braid'] = {k: r(v['xyz'], 3) for k, v in G['braid'].items()}; out['places'] = G['places']['words']
out['speed'] = {k: [[v[0], float('%.3g' % max(v[1:3]))] for v in s['data']] for k, s in G['speed'].items()}
A = np.array([v[:3] for v in G['hand']['data']]); A /= np.linalg.norm(A, axis=1)[:, None]; out['hand'] = dict(braid=r(np.degrees(np.arccos(np.clip(A[:, 1], -1, 1))), 3), arrow=r([v[3] for v in G['hand']['data']], 1))
out['group'] = dict(order=P['order'], lengths=P['words']['by_length'], eighth=[[int(v[0]), int(v[1]), round(v[2], 1)] for v in P['eighth']], seconds=P['long']['seconds']); out['readings'] = dict(states=Q['random']['states'], right=Q['random']['right'], tries=round(Q['random']['mean_tries'], 2))
rng = np.random.default_rng(2); E = []
for _ in range(60):
    z = np.exp(1j * np.pi * t); c = (rng.normal(size=5) + 1j * rng.normal(size=5)) * .8 / np.arange(1, 6); z = z + sum(c[k] * np.sin((k + 1) * np.pi * t) for k in range(5)); E.append((int(round(turns(z))), z[::100]))
pick = [e for e in E if e[0] == -1][:4] + [e for e in E if e[0] == 1][:8]; out['dance'] = dict(random=D['random'], ways=[dict(n=n, x=r(z.real, 2), y=r(z.imag, 2)) for n, z in pick], s=r(D['bend']['s'][::4], 4), n=[int(round(v)) for v in D['bend']['n'][::4]], d=r(D['bend']['d'][::4], 3), d3=r(D['bend']['d3'][::4], 3), jumps=r(D['bend']['jumps'], 4))
json.dump(out, open(O, 'w'), separators=(',', ':')); print('packed', round(len(json.dumps(out)) / 1000), 'kB', {k: len(json.dumps(v)) // 1000 for k, v in out.items()})
print('farthest braid arrow', max(out['hand']['braid']), 'ordinary arrows', min(out['hand']['arrow']), 'to', max(out['hand']['arrow'])); print('ladders', out['ladder']['rows']); print('dances shown', [e[0] for e in pick])
