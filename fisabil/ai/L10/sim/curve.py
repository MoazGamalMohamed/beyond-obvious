"""curve.py OUT.json : a hidden curve, twelve noisy points, and polynomials with d = 1 .. 12 parameters.
One table for the drawings; then 20000 tables with the same x and new noise: error on the table, error on new values, bias, variance, against the formulas s^2 (1 -+ d/n).
Then the same twelve parameters held by a spring (weight decay), by an early stop, and by more points."""
import json, sys
import numpy as np
from numpy.polynomial import legendre
n, S, D = 12, .3, 12; f = lambda x: np.sin(np.pi * x); x = np.linspace(-1, 1, n); g = np.linspace(-1, 1, 401); R = dict(n=n, noise=S, x=x.tolist())
P = lambda t, d: legendre.legvander(t, d - 1) * np.sqrt(2 * np.arange(d) + 1)            # d parameters = degree d - 1; only a better written x^0 .. x^(d-1)
rng = np.random.default_rng(4); v = f(x) + S * rng.normal(size=n); R['v'] = v.tolist(); new = f(x) + S * rng.normal(size=n); R['v_new'] = new.tolist(); R['g'] = g[::4].tolist()
fits = {}
for d in range(1, D + 1):
    a = np.linalg.lstsq(P(x, d), v, rcond=None)[0]; fits[d] = dict(train=float(np.mean((P(x, d) @ a - v) ** 2)), new=float(np.mean((P(x, d) @ a - new) ** 2)), true=float(np.mean((P(g, d) @ a - f(g)) ** 2) + S ** 2), curve=np.round(P(g, d) @ a, 4)[::4].tolist(), top=float(np.abs(P(g, d) @ a).max()))
R['one'] = fits; R['powers'] = {d: np.linalg.lstsq(np.vander(x, d, increasing=True), v, rcond=None)[0].tolist() for d in (4, 12)}          # the same curves written in the powers of x: w0, w1, w2 ...
N = 20000; V = f(x) + S * rng.normal(size=(N, n)); W = f(x) + S * rng.normal(size=(N, n)); U = []
for d in range(1, D + 1):
    H = P(x, d) @ np.linalg.pinv(P(x, d)); F = V @ H; G = V @ (P(g, d) @ np.linalg.pinv(P(x, d))).T; m = F.mean(0)
    U.append(dict(d=d, train=float(((F - V) ** 2).mean()), new=float(((F - W) ** 2).mean()), bias=float(((m - f(x)) ** 2).mean()), var=float(F.var(0).mean()), bias_exact=float(((H @ f(x) - f(x)) ** 2).mean()), var_exact=S * S * d / n, anywhere=float(((G - f(g)) ** 2).mean() + S * S)))
R['many'] = U
for u in U: assert abs(u['train'] - (u['bias_exact'] + S * S * (1 - u['d'] / n))) < 2e-3 and abs(u['new'] - (u['bias_exact'] + S * S * (1 + u['d'] / n))) < 2e-3
# the spring: J = (1/n) |Phi a - v|^2 + lam |a|^2 for all twelve parameters
X = P(x, D); C = X.T @ X / n; h, Q = np.linalg.eigh(C); sp = []
def ridge(lam): return np.linalg.solve(C + lam * np.eye(D), X.T / n)
for lam in [0] + np.logspace(-6, 1, 57).tolist():
    A = ridge(lam) if lam else np.linalg.pinv(X); F, G = V[:4000] @ (X @ A).T, V[:4000] @ (P(g, D) @ A).T
    sp.append(dict(lam=lam, train=float(((F - V[:4000]) ** 2).mean()), new=float(((F - W[:4000]) ** 2).mean()), anywhere=float(((G - f(g)) ** 2).mean() + S * S), parameters=float(np.sum(h / (h + lam)))))
R['spring'] = sp; best = min(sp[1:], key=lambda s: s['anywhere']); R['best'] = best
R['spring_one'] = {str(l): dict(curve=np.round(P(g, D) @ (ridge(l) @ v if l else np.linalg.pinv(X) @ v), 4)[::4].tolist(), size=float(np.linalg.norm(ridge(l) @ v if l else np.linalg.pinv(X) @ v))) for l in (0, best['lam'], 3.)}
# early stop: k steps of descent from zero keep the part 1 - (1 - 2 eta h)^k of every direction
eta = .9 / (2 * h[-1]); es = []
for k in np.unique(np.logspace(0, 5, 40).astype(int)): A = Q @ np.diag((1 - (1 - 2 * eta * h) ** k) / h) @ Q.T @ X.T / n; G = V[:4000] @ (P(g, D) @ A).T; es.append([int(k), float(((G - f(g)) ** 2).mean() + S * S)])
R['stop'] = es; a = np.zeros(D)
for k in range(300): a -= eta * 2 * X.T @ (X @ a - v) / n
assert np.allclose(a, Q @ np.diag((1 - (1 - 2 * eta * h) ** 300) / h) @ Q.T @ X.T @ v / n, atol=1e-9); R['h'] = h.tolist()
# more points, twelve parameters
R['more'] = []
for m in (12, 15, 20, 30, 50, 100, 200, 500):
    z = np.linspace(-1, 1, m); A = np.linalg.pinv(P(z, D)); T = f(z) + S * rng.normal(size=(3000, m)); F, G = T @ (P(z, D) @ A).T, T @ (P(g, D) @ A).T; R['more'].append([m, float(((F - T) ** 2).mean()), float(((G - f(g)) ** 2).mean() + S * S)])
json.dump(R, open(sys.argv[1], 'w'))
for u in U: print(u['d'], *(round(u[k], 4) for k in ('train', 'new', 'bias', 'var', 'anywhere')), ' one:', round(fits[u['d']]['train'], 4), round(fits[u['d']]['new'], 3), round(fits[u['d']]['true'], 3), 'top', round(fits[u['d']]['top'], 1))
print('best spring', best, 'none', sp[0]['anywhere'], 'sizes', {k: round(q['size'], 2) for k, q in R['spring_one'].items()}); print('stop', min(es, key=lambda e: e[1]), es[-1]); print('more', R['more'])
