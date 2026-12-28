"""pack.py RESULTS OUT.json : the numbers of the simulations of Lecture 27 in the short form that the board pages read"""
import json, os, sys
import numpy as np

R, O = sys.argv[1:3]; H = os.path.dirname(os.path.abspath(__file__)); J = lambda n: json.load(open(f'{R}/{n}.json')); r = lambda x, n=3: np.asarray(x, float).round(n).tolist()
L, Z, G, T, C, K, E = (J(n) for n in ('levels', 'zero', 'rooms', 'table', 'chains', 'clock', 'helium')); U = json.load(open(H + '/resonances.json'))['energies']; M = json.load(open(H + '/measured.json'))['helium']; out = {}
u = np.array(U['U238'][:28]); rng = np.random.default_rng(12); rain = np.sort(rng.uniform(u[0] - 11, u[-1] + 11, 28)); out['lines'] = dict(U=r(u, 2), rain=r(rain, 2))
out['nuclei'] = dict(count=L['nuclei']['count'], number=len(U), bins=L['bins'], p=r(L['nuclei']['p']), err=r(L['nuclei']['err']), below=[r(L['nuclei']['below'][k], 4) if not isinstance(L['nuclei']['below'][k], list) else r(L['nuclei']['below'][k][0], 4) for k in L['nuclei']['below']])
out['three'] = {str(n): dict(e=L[b]['share'][0], s=[float('%.3g' % v) for v in L[b]['share'][1]], n=round(L[b]['power'] + 1, 2)) for n, b in ((2, 'beta1'), (3, 'beta2'), (5, 'beta4'))}
dice = []                                                                    # six throws: a real symmetric matrix of 14 rows filled with random numbers (lower half) and its levels, for the page of the computer
for _ in range(6): m = rng.uniform(-1, 1, (14, 14)); m = np.tril(m) + np.tril(m, -1).T; dice.append([r(m[np.tril_indices(14)], 2), r(np.linalg.eigvalsh(m), 2)])
out['dice'] = dice
out['zero'] = {k: dict(n=round(v['n'], 2), s=[float('%.3g' % x) for x in v['share']], levels=r(v['levels'], 2)) for k, v in Z.items()}; out['e'] = Z['A']['e']
out['rooms'] = {k: dict(E=r(np.array(G[k]['E'])[::3], 3), mark=[int(v) for v in np.array(G[k]['mark'])[::3]], touch=r(G[k]['touch'] if G[k]['touch'] else [], 3), low=round(G[k]['low'], 3)) for k in ('A', 'D', 'DIII')}; out['t'] = r(np.array(G['t'])[::3], 3)
out['table'] = T['table']; out['masses'] = T['masses']; out['size'] = T['size']
out['chains'] = {k: dict(left=v['left'], low=[[float('%.2g' % x) for x in q[:8]] for q in v['low']]) for k, v in C['rows'].items()}
out['clock'] = [[int(n), int(v['ground'][0]), round(v['r'], 4) if v['r'] else 0, round(v['err'], 4) if v['err'] else 0] for n, v in K.items()]
out['helium'] = dict(A=[M['A']['T'], M['A']['C']], B=[M['B']['T'], M['B']['C']], a=[E['aA'], E['aB']], gap=E['gap'])
json.dump(out, open(O, 'w'), separators=(',', ':')); print('packed', round(len(json.dumps(out)) / 1000), 'kB', {k: len(json.dumps(v)) // 1000 for k, v in out.items()})
print('below a tenth, two tenths, three tenths', out['nuclei']['below']); d = np.diff(rain); print('rain: smallest distances', np.sort(d)[:5].round(2), 'mean', d.mean().round(1), '; uranium', np.sort(np.diff(u))[:5].round(2), np.diff(u).mean().round(1))
