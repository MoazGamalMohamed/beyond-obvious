"""pack.py RESULTS OUT.json : the numbers of the simulations of Lecture 24 in the short form that the board pages read (energies in units of the strong bridge t2, k_z in radians, fields in the units named in the programs)."""
import json, os, sys
import numpy as np

R, O = sys.argv[1:3]; H = os.path.dirname(os.path.abspath(__file__)); J = lambda n: json.load(open(f'{R}/{n}.json')); r = lambda x, n=3: np.asarray(x, float).round(n).tolist()
L, P, S, B, W, V, G = (J(n) for n in ('ladder', 'pump', 'sphere', 'balance', 'wire', 'jet', 'glass')); M = json.load(open(H + '/measured.json'))
out = dict(K=round(L['K'], 5), vz=round(L['vz'], 5), t1=.5, t2=1., t3=1.3)
out['ladder'] = dict(q=L['q'], kz=r(L['kz'], 4), E=r(L['E'], 3), zero=r(L['zero'], 4), filled=L['filled'], C=L['C'])
f = P['film']; k0 = np.array(f['k0']); E = np.array(f['E']); T = np.arange(len(E)) * f['dt']; k = (k0[None] - f['F'] * T[:, None] + np.pi) % (2 * np.pi) - np.pi      # E[time, start, level]
tap = ((E > 0) & (k < 0)[..., None]).sum((1, 2)); one = abs(k0) < L['K']; right = (one[None] & (k > 0)).sum(1); drain = right[0] - right      # electrons above the energy of the points near the tap; electrons of the chiral level that have left the half ring of the drain
out['pump'] = dict(q=f['q'], F=f['F'], dk=f['dk'], dt=f['dt'], k0=r(k0, 4), E=[[[round(1000 * v) for v in e] for e in t] for t in E.tolist()], tap=tap.tolist(), drain=drain.tolist(), table=[[a[0], a[1], a[2]] + r(a[3:], 4) for a in P['table']])
out['sphere'] = S['rows']; out['balance'] = B['rows']; mean = {k: r(np.mean(v, 1), 3) for k, v in W['G'].items()}; err = {k: r(np.std(v, 1) / max(1, np.shape(v)[1]) ** .5, 3) for k, v in W['G'].items()}
out['wire'] = dict(L=W['L'], Nz=W['Nz'], N=W['N'], G=mean, err=err, golden=r(W['golden'], 3)); out['jet'] = dict(shape=V['shape'], rows=r(V['rows'], 4), x=r(V['x'], 4), turn=V['turn'], lines=r(V['lines'], 3), found={k: {a: r(b, 3) for a, b in v.items()} for k, v in V['found'].items()})
out['measured'] = {k: {a: M[k][a] for a in ('B', 'spine', 'edge')} for k in ('Bi', 'Na3Bi', 'GdPtBi')}; out['glass'] = dict(rows=r([[a[0], a[1], a[3]] for a in G['rows']], 4), weak=r(G['weak'], 4), strong=r(G['strong'], 4), BQ=round(G['BQ'], 4))
json.dump(out, open(O, 'w'), separators=(',', ':')); print('packed', round(len(json.dumps(out)) / 1000), 'kB', {k: len(json.dumps(v)) // 1000 for k, v in out.items()}); print('electrons above the points near the tap, frame by frame:', tap.tolist()); print('electrons of the chiral level that have left the half ring of the drain:', drain.tolist())
