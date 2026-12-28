"""problems.py OUT.json RESULTS_DIR : the numbers of the solved problems and a check of the theorems on derivatives, by finite differences, not from the formulas"""
import json, sys
import numpy as np
from math import comb, log
o = {}; soft = lambda s: (e := np.exp(s - s.max())) / e.sum(); g = np.random.default_rng(0); R = sys.argv[2]
def att(q, K, V, T): a = soft(K @ q / T); return a @ V, a
q = np.array([1., 1.]); K = np.array([[1., 1.], [1., -1.], [-1., -1.]]); V = np.array([[4., 0.], [0., 4.], [2., 2.]]); c, a = att(q, K, V, 2 ** .5); o['1'] = dict(s=(K @ q / 2 ** .5).tolist(), a=a.tolist(), c=c.tolist())
s = np.array([2., 1., 0.]); m = lambda b: float(soft(b * s) @ s); o['2'] = dict(mean=[m(b) for b in (1e-9, .5, 1, 2, 10)], slope=(m(1.001) - m(.999)) / .002, var=float(soft(s) @ s ** 2 - m(1) ** 2))
d = 6; n = 5; q, K, V = g.standard_normal(d), g.standard_normal((n, d)), g.standard_normal((n, d)); c, a = att(q, K, V, d ** .5); e = 1e-5                      # response of the answer to the question
J = np.array([(att(q + e * np.eye(d)[j], K, V, d ** .5)[0] - att(q - e * np.eye(d)[j], K, V, d ** .5)[0]) / 2 / e for j in range(d)]).T; C = ((V - c).T * a) @ (K - a @ K) / d ** .5; o['3'] = dict(moved=J[0, :3].tolist(), covariance=C[0, :3].tolist(), worst=float(np.abs(J - C).max()))
Wv, Wk, H, u = g.standard_normal((d, d)), g.standard_normal((d, d)), g.standard_normal((n, d)), g.standard_normal(d); L = lambda H: float(att(q, H @ Wk.T, H @ Wv.T, d ** .5)[0] @ u); c, a = att(q, H @ Wk.T, H @ Wv.T, d ** .5); w = 0.      # the message to one memory, loss = u.c
for t in range(n):
    f = a[t] * (Wv.T @ u + ((H[t] @ Wv.T - c) @ u) / d ** .5 * (Wk.T @ q))
    for j in range(d): X, Y = H.copy(), H.copy(); X[t, j] += e; Y[t, j] -= e; w = max(w, abs((L(X) - L(Y)) / 2 / e - f[j]))
o['road'] = dict(worst=w); x = g.uniform(-1, 1, (20000, 2, 300)); o['4'] = dict(measured=float((x[:, 0] * x[:, 1]).sum(1).std()), rule=300 ** .5 / 3)
o['5'] = {str(n): dict(mult=n * n * 64, table=n * n) for n in (1000, 10000)}; Z = json.load(open(R + '/many.json')); o['6'] = {k: [Z['half' + k][1], Z['rule' + k]] for k in ('10', '20', '30')}; o['6']['P20'] = sum(comb(20, j) for j in range(3)) / 2 ** 20
p = g.permutation(n); o['7'] = dict(change=float(np.abs(att(q, K[p], V[p], d ** .5)[0] - att(q, K, V, d ** .5)[0]).max())); P = json.load(open(R + '/pairs.json')); o['8'] = {k: {m: float(np.mean([r['right'][m] for r in P if r['kind'] == k])) for m in ('8', '9', '10', '12')} for k in ('look', 'bag')}
json.dump(o, open(sys.argv[1], 'w')); print(json.dumps(o, indent=0))
