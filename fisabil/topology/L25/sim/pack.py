"""pack.py RESULTS OUT.json : the numbers of the simulations of Lecture 25 in the short form that the board pages read (energies in units of the bridge t, or in the units named in the programs)"""
import json, os, sys
import numpy as np

R, O = sys.argv[1:3]; H = os.path.dirname(os.path.abspath(__file__)); J = lambda n: json.load(open(f'{R}/{n}.json')); r = lambda x, n=3: np.asarray(x, float).round(n).tolist()
G, D, C, W, K, P, Q = (J(n) for n in ('grain', 'dots', 'chain', 'wire', 'cooper', 'peak', 'problems')); M = json.load(open(H + '/measured.json'))['lead']
out = dict(paris={k: M[k] for k in ('T', 'odd1', 'even', 'odd2', 'Tc')})
out['grain'] = {k: dict(g=v['g'], N=v['N'], price=r(v['extra'], 4), add=r(v['add'], 4)) for k, v in G.items()}
out['rooms'] = dict(mu=r(D['map']['mu'], 3), **{k: r(D['map'][k], 2) for k in ('bridge', 'equal', 'bank')}, touch={k: r(D['touch'][k], 4) for k in ('mu', 'one', 'both', 'formula')})
out['chain'] = {n: {k: r(C[m][k], 4) for k in ('rooms', 'even', 'odd', 'A', 'B')} | dict(mu=C[m]['mu'], price=C[m]['difference']) for n, m in (('in', 'two halves'), ('out', 'no halves'), ('push', 'push'))}
out['gap'] = {k: r(C['gap'][k], 8) for k in ('mu', 'many', 'long')}
out['peak'] = dict(V=P['V'], mu=P['mu'], lines={k: dict(left=r(v['left'], 3), right=r(v['right'], 3)) for k, v in P['lines'].items()}, maps={k: r(np.array(v['left'])[:, ::2], 2) for k, v in P['maps'].items()})
out['wire'] = dict(B=r(W['map']['B'], 4), V=r(W['map']['V'], 4), left=r(W['map']['left'], 2), right=r(W['map']['right'], 2), Bc=W['numbers']['Bc'], halves={k: {a: r(np.add.reduceat(v[a], range(0, 400, 4)), 5) for a in ('one', 'two')} | dict(Z=v['Z']) for k, v in W['halves'].items()})
out['bind'] = K['bind']; out['free'] = r(K['free'], 5); out['melt'] = r(K['curve'], 4); out['size'] = Q['p2']['rows']; out['star'] = round(Q['p2']['star'], 3)
S = J('josephson'); T2 = S['two']; out['jos'] = dict(tw=T2['tw'], r=T2['mu'] / 2, phi=r(T2['phi'][::4], 4), even=r(T2['even'][::4], 5), odd=r(T2['odd'][::4], 5), jump=[[v[0], v[1], round(v[2], 4), round(v[5], 4)] for v in S['jump']])
json.dump(out, open(O, 'w'), separators=(',', ':')); print('packed', round(len(json.dumps(out)) / 1000), 'kB', {k: len(json.dumps(v)) // 1000 for k, v in out.items()})
B, V = np.array(W['map']['B']), np.array(W['map']['V']); i0 = int(np.argmin(abs(V))); print('conductance at zero voltage, field in tesla: left, right'); print([(round(b, 2), round(a[i0], 2), round(c[i0], 2)) for b, a, c in zip(B, W['map']['left'], W['map']['right'])][14:46])
