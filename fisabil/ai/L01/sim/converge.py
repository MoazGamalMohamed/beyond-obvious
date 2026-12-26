"""converge.py OUT.json : tests the theorem of the lecture. x = (x1, x2, 1), answers y = +1 / -1, answer +1 if w.x > 0, else -1; rule: after a wrong answer w <- w + y x.
If one line separates all points with gap g (unit arrow u, y u.x >= g) and no arrow is longer than R, the number of corrections M satisfies M <= (R/g)^2.
The best u (largest g) is computed independently of the learning rule, by a quadratic programme (scipy SLSQP: shortest v with y v.x >= 1; g = 1/|v|)."""
import json, sys, numpy as np
from scipy.optimize import minimize


def cloud(n, gap, r):
    a = r.uniform(0, 2 * np.pi); u = np.array([np.cos(a), np.sin(a)]); c = r.uniform(-.4, .4); P = r.uniform(-1, 1, (40 * n, 2)); d = P @ u - c; k = np.abs(d) > gap; P, d = P[k][:n], d[k][:n]
    return np.c_[P, np.ones(len(P))], np.sign(d)


def best(X, y):
    Z = X * y[:, None]; w = np.zeros(3)
    for _ in range(100000):                                                # any separating start, scaled so that y v.x >= 1
        i = np.argmin(Z @ w)
        if Z[i] @ w > 0: break
        w = w + Z[i]
    v = w / (Z @ w).min(); s = minimize(lambda v: .5 * v @ v, v, jac=lambda v: v, constraints=[dict(type='ineq', fun=lambda v: Z @ v - 1, jac=lambda v: Z)], method='SLSQP', options=dict(maxiter=500, ftol=1e-12))
    v = s.x / (Z @ s.x).min(); return v / np.linalg.norm(v), 1 / np.linalg.norm(v)


def wrong(w, X, y): return np.where(X @ w > 0, 1, -1) != y


def learn(X, y, r, u=None):
    w = np.zeros(3); M = 0; H = []; sweeps = 0
    while True:
        bad = 0; sweeps += 1
        for i in r.permutation(len(y)):
            if (1 if w @ X[i] > 0 else -1) != y[i]: w = w + y[i] * X[i]; M += 1; bad += 1; H.append((M, float(w @ u) if u is not None else 0, float(np.linalg.norm(w)), int(wrong(w, X, y).sum()), *w.tolist(), int(i)))
        if not bad: return w, M, H, sweeps


if __name__ == '__main__':
    r = np.random.default_rng(7); S = []
    for gap in np.geomspace(.01, .5, 12):
        for _ in range(4 if 'quick' in sys.argv else 40):
            X, y = cloud(100, gap, r)
            if len(set(y)) < 2: continue
            u, g = best(X, y); R = np.linalg.norm(X, axis=1).max(); w, M, H, k = learn(X, y, r, u); H = np.array(H); S.append((float(g), float(R), M, (R / g) ** 2)); m = H[:, 0]
            assert not wrong(w, X, y).any() and M <= (R / g) ** 2 + 1e-6 and (H[:, 1] >= m * g - 1e-6).all() and (H[:, 2] <= np.sqrt(m) * R + 1e-6).all(), (g, M)
    S = np.array(S); q = S[:, 2] / S[:, 3]; print(len(S), 'sets of 100 points: all learned; the bound holds in all; corrections/bound: median', np.median(q).round(3), 'largest', q.max().round(3), '; corrections from', int(S[:, 2].min()), 'to', int(S[:, 2].max()))
    up = 0
    for seed in range(100 if 'quick' in sys.argv else 400):                                                # one set for the pictures: narrow gap, moderate number of corrections
        r = np.random.default_rng(seed); X, y = cloud(60, .07, r); u, g = best(X, y); w, M, H, k = learn(X, y, r, u); e = [h[3] for h in H]; up += any(b > a for a, b in zip(e, e[1:]))
        if seed == 0: first = None
        if first is None and 22 <= M <= 32 and .35 < (y > 0).mean() < .65 and max(b - a for a, b in zip(e, e[1:])) >= 8: first = (seed, X, y, u, g, w, M, H, k)
    print('sets in which a correction made MORE points wrong at least once:', up, 'of', 100 if 'quick' in sys.argv else 400); seed, X, y, u, g, w, M, H, k = first; R = np.linalg.norm(X, axis=1).max()
    print('picture set: seed', seed, 'gap', round(g, 4), 'R', round(R, 3), 'corrections', M, 'bound', round((R / g) ** 2, 1), 'sweeps', k, 'wrong points after each correction', [h[3] for h in H])
    json.dump(dict(all=S.round(5).tolist(), up=up, X=X.round(4).tolist(), y=y.tolist(), u=u.tolist(), g=g, R=R, M=M, H=H), open(sys.argv[1], 'w'))
