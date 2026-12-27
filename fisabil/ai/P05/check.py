"""check.py [OUT.json] : every number of problem video 5, computed again by the computer in another way than on the board."""
import json, sys
import numpy as np
from numpy.polynomial import legendre
sig = lambda s: 1 / (1 + np.exp(-s)); R = {}; rng = np.random.default_rng(5)
# 1: the test for an illness, counted on ten million people
n = 10_000_000; ill = rng.random(n) < .01; t1, t2 = [rng.random(n) < np.where(ill, .9, .09) for _ in range(2)]; R['test'] = [float(ill[t1].mean()), float(ill[t1 & t2].mean()), 10 / 109, 100 / 199]
# 2: one parameter, two examples: x = -1 yes, x = 1 no
x, y, w, H = np.array([-1., 1]), np.array([1., 0]), 0., []
for k in range(1001):
    p = sig(w * x); H.append([w, float(-np.mean(y * np.log(p) + (1 - y) * np.log(1 - p)))]); w -= np.mean((p - y) * x)
R['steps'] = H[:3] + [H[10], H[100], H[1000]]; lam = .05; w = 0.
for k in range(5000): w -= np.mean((sig(w * x) - y) * x) + 2 * lam * w
R['spring'] = [w, float(sig(-w)), float(sig(w) + 2 * lam * w)]
# 3: softmax by hand and by small moves
s = np.array([2., 1, 0]); c = 1; q = np.exp(s - s.max()); q /= q.sum(); g = q - np.eye(3)[c]; L = lambda s: float(-np.log(np.exp(s - s.max())[c] / np.exp(s - s.max()).sum())); e = 1e-5; R['soft'] = dict(p=q.tolist(), L=L(s), g=g.tolist(), moved=[(L(s + e * v) - L(s - e * v)) / (2 * e) for v in np.eye(3)], after=(s - g).tolist(), L_after=L(s - g))
with np.errstate(all='ignore'): b = np.array([1000., 999, 998]); R['big'] = [str((np.exp(b) / np.exp(b).sum()).tolist()), (np.exp(b - 1000) / np.exp(b - 1000).sum()).tolist()]
# 4: the curve through three points
a = np.linalg.solve(np.vander([0., 1, 2], 3), [1., 3, 2]); R['three'] = a.tolist() + [float(np.polyval(a, 3)), float(np.polyval(a, 10))]; R['top'] = [float(-a[1] / 2 / a[0]), float(np.polyval(a, -a[1] / 2 / a[0]))]
# 5: five measurements of one length, and the noise read from them; then a hundred thousand sets with sigma = 1
m = np.array([4., 6, 5, 7, 3]); R['five'] = [float(m.mean()), float(((m - m.mean()) ** 2).sum()), float(m.var()), float(m.var(ddof=1))]; Z = rng.normal(size=(100000, 5)); R['n-1'] = [float(Z.var(1).mean()), float(Z.var(1, ddof=1).mean()), float((Z ** 2).mean(1).mean())]
X = np.c_[np.ones(12), np.linspace(-1, 1, 12), np.linspace(-1, 1, 12) ** 2, np.linspace(-1, 1, 12) ** 3]; E = rng.normal(size=(100000, 12)); r = E - E @ X @ np.linalg.pinv(X); R['12,4'] = [float((r ** 2).mean()), 8 / 12]
# 6: repair of a model that remembers: 20000 tables of 12 points and 12 more points set aside
S, n, N = .3, 12, 20000; f = lambda x: np.sin(np.pi * x); x = np.linspace(-1, 1, n); u = np.linspace(-1, 1, 201); P = lambda t, d: legendre.legvander(t, d - 1) * np.sqrt(2 * np.arange(d) + 1); V = f(x) + S * rng.normal(size=(N, n)); xv = rng.uniform(-1, 1, (N, n)); Vv = f(xv) + S * rng.normal(size=(N, n)); i = np.arange(N)
def score(A, d): a = V @ A.T; return ((a @ P(x, d).T - V) ** 2).mean(1), ((np.einsum('ijk,ik->ij', P(xv, d), a) - Vv) ** 2).mean(1), ((a @ P(u, d).T - f(u)) ** 2).mean(1) + S * S
D = [score(np.linalg.pinv(P(x, d)), d) for d in range(1, 13)]; T, L_, E = [np.array([q[j] for q in D]) for j in range(3)]; k = L_.argmin(0); R['parameters'] = dict(chosen=np.bincount(k + 1, minlength=13)[1:].tolist(), by_training=float(E[T.argmin(0), i].mean()), by_validation=float(E[k, i].mean()), mark=float(L_.min(0).mean()), best=[int(E.mean(1).argmin()) + 1, float(E.mean(1).min())])
B = P(x, 12); lams = np.logspace(-4, 1, 21); D = [score(np.linalg.solve(B.T @ B / n + l * np.eye(12), B.T / n), 12) for l in lams]; L_, E = [np.array([q[j] for q in D]) for j in (1, 2)]; k = L_.argmin(0); R['springs'] = dict(by_validation=float(E[k, i].mean()), mark=float(L_.min(0).mean()), best=[float(lams[E.mean(1).argmin()]), float(E.mean(1).min())])
print(json.dumps(R, indent=1)); 
# the drawings: descent of problem 2, choices of problem 6, and one table of Lecture 10 with 12 new points: every curve with its two losses
if len(sys.argv) > 1:
    c = json.load(open(__import__('os').path.abspath(__file__).replace('P05/check.py', 'L10/results/curve.json'))); X, v = np.array(c['x']), np.array(c['v']); r = np.random.default_rng(3); xn = np.sort(r.uniform(-1, 1, 12)); vn = f(xn) + S * r.normal(size=12); U = np.linspace(-1, 1, 121); fits = []
    for d in range(1, 13): a = np.linalg.lstsq(P(X, d), v, rcond=None)[0]; fits.append(dict(c=(P(U, d) @ a).round(3).tolist(), t=round(float(((P(X, d) @ a - v) ** 2).mean()), 4), n=round(float(((P(xn, d) @ a - vn) ** 2).mean()), 4), e=round(float(((P(u, d) @ a - f(u)) ** 2).mean() + S * S), 4)))
    print([(k + 1, q['t'], q['n'], q['e']) for k, q in enumerate(fits)]); json.dump(dict(x=X.tolist(), v=v.tolist(), xn=xn.round(3).tolist(), vn=vn.round(3).tolist(), fits=fits, chosen=R['parameters']['chosen'], walk=[[round(q, 4) for q in h] for h in H], held=[], second=[]), open(sys.argv[1], 'w'))
