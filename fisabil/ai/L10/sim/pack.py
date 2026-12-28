"""pack.py DATADIR RESULTS OUT.json : what the pictures of Lecture 10 need, in one small file."""
import base64, json, sys
import numpy as np
from numpy.polynomial import legendre
C, L, M, D = [json.load(open(f'{sys.argv[2]}/{n}.json')) for n in ('curve', 'luck', 'memory', 'second')]; tr = np.load(sys.argv[1] + '/train.npz'); r = lambda P, n=3: [round(float(a), n) for a in P]
pic = lambda i: base64.b64encode(tr['X'][i].astype(np.uint8).tobytes()).decode(); x, v, S = np.array(C['x']), np.array(C['v']), C['noise']; g = np.linspace(-1, 1, 201); f = lambda t: np.sin(np.pi * t)
P = lambda t, d: legendre.legvander(t, d - 1) * np.sqrt(2 * np.arange(d) + 1); rng = np.random.default_rng(3); fit = lambda d, a: r(P(g, d) @ a)
out = dict(x=r(x, 4), v=r(v), vn=r(C['v_new']), sigma=S, one={d: dict(c=fit(d, np.linalg.lstsq(P(x, d), v, rcond=None)[0]), train=C['one'][str(d)]['train'], true=C['one'][str(d)]['true']) for d in range(1, 13)})
out['many'] = [[u['d'], u['train'], u['new'], u['bias_exact']] for u in C['many']]; fam = {}
for d in (2, 10): A = np.linalg.pinv(P(x, d)); V = f(x) + S * rng.normal(size=(24, 12)); fam[d] = dict(c=[r(P(g, d) @ A @ q, 2) for q in V], mean=fit(d, A @ f(x)))
out['fam'] = fam; A = np.linalg.pinv(P(x, 12)); out['spread'] = r(S * np.sqrt(((P(g, 12) @ A) ** 2).sum(1)))                  # width of the cloud of curves at every place, exact
z = np.linspace(-1, 1, 500); w = f(z) + S * rng.normal(size=500); out['z'] = r(z); out['w'] = r(w, 2); out['big'] = fit(12, np.linalg.lstsq(P(z, 12), w, rcond=None)[0])
B = P(x, 20); a0 = np.linalg.pinv(B) @ v; N = np.linalg.svd(B)[2][12:]; out['twenty'] = [fit(20, a0 + (.32 * rng.normal(size=8) @ N if k else 0)) for k in range(9)]      # nine of the endless curves of 20 parameters through the same 12 points
assert max(np.abs(P(x, 20) @ (a0 + .32 * rng.normal(size=8) @ N) - v)) < 1e-9
X, n = P(x, 12), 12; H = X.T @ X / n; hold = lambda l: np.linalg.solve(H + l * np.eye(12), X.T @ v / n); lams = [0, 1e-4, 1e-3, 1e-2, .03, .1, C['best']['lam']]; out['held'] = [[l, fit(12, hold(l) if l else np.linalg.pinv(X) @ v)] for l in lams]; out['lam'] = C['best']['lam']; out['h'] = r(C['h'], 4)
out['spring'] = [[s['lam'], s['anywhere'], s['parameters']] for s in C['spring']]; out['stop'] = C['stop']; out['luck'] = L['one']['hist']; out['lot'] = [dict(p=pic(i), y=u, w=w) for i, u, w in zip(M['lot_index'], M['lot_true'], M['lot_labels'])]
out['learn'] = M['lot']; out['powers'] = {d: r(a, 2) for d, a in C['powers'].items()}; out['second'] = [[q[0], q[1], q[2], q[4], q[6], q[8]] for q in D['rows']]                               # questions, error seen, error new, length, error new with a spring, length
json.dump(out, open(sys.argv[3], 'w'), separators=(',', ':')); print(len(json.dumps(out)))
