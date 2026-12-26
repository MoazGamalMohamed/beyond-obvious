"""flights.py OUT.json : the 23 shuttle flights before January 28, 1986 whose motors were recovered (joint temperature in Fahrenheit, number of damaged rings of 6; Rogers Commission
report vol. 1, figures 6 and 7; Dalal, Fowlkes, Hoadley 1989; UCI machine learning repository). y = 1 if at least one ring was damaged.
A straight line, then the logistic curve by gradient descent and by Newton's method, then the range that the data allow at the temperature of the launch."""
import json, sys
import numpy as np
F = [53, 57, 58, 63, 66, 67, 67, 67, 68, 69, 70, 70, 70, 70, 72, 73, 75, 75, 76, 76, 78, 79, 81]; D = [2, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 2, 0, 0, 0, 0, 0]
F, D = np.array(F, float), np.array(D); T = (F - 32) / 1.8; y = (D > 0).astype(float); N = len(y); R = dict(N=N, yes=int(y.sum()), T=np.round(T, 2).tolist(), y=y.tolist()); T0 = (31 - 32) / 1.8
sig = lambda s: 1 / (1 + np.exp(-np.clip(s, -700, 700))); A = lambda t: np.c_[t, np.ones(len(np.atleast_1d(t)))]
def J(w, X, y): s = X @ w; return float(np.mean(np.logaddexp(0, s) - y * s))
def newton(X, y, off=0., it=60):
    w = np.zeros(X.shape[1])
    for _ in range(it): p = sig(X @ w + off); g = X.T @ (p - y); H = X.T @ (X * (p * (1 - p))[:, None]); w = w - np.linalg.solve(H, g)
    return w
line = np.linalg.lstsq(A(T), y, rcond=None)[0]; R['line'] = dict(w=line[0], b=line[1], at0=float(line @ [T0, 1]), at27=float(line @ [T.max(), 1]))
wF = newton(A(F), y); R['fahrenheit'] = wF.tolist(); assert abs(wF[1] - 15.0429) < 1e-3 and abs(wF[0] + .2322) < 1e-3, 'published values'
w = newton(A(T), y); R['newton'] = dict(w=w[0], b=w[1], half=-w[1] / w[0], odds_per_degree=float(np.exp(-w[0])), J=J(w, A(T), y), J0=float(-(np.mean(y) * np.log(np.mean(y)) + (1 - np.mean(y)) * np.log(1 - np.mean(y)))))
R['at'] = {str(t): float(sig(w @ [t, 1])) for t in (round(T0, 4), 0, 12, 15, 18, 21, 24, 27)}
m, s = T.mean(), T.std(); X = A((T - m) / s); lam = np.linalg.eigvalsh(X.T @ X / N / 4)[-1]; v = np.zeros(2); eta = 1.; P = [v.tolist()]; JJ = [J(v, X, y)]
for k in range(400): v = v - eta * X.T @ (sig(X @ v) - y) / N; P.append(v.tolist()); JJ.append(J(v, X, y))
R['descent'] = dict(mean=m, sd=s, eta=eta, wall=2 / lam, path=P[:201], J=JJ[:201], w=v[0] / s, b=v[1] - v[0] * m / s, steps=int(np.argmax(np.array(JJ) - R['newton']['J'] < 1e-6))); assert abs(v[0] / s - w[0]) < 1e-5
# the seven flights with damage alone: every answer is yes
z = np.zeros(2); X7, y7 = X[y == 1], y[y == 1]; Q = []
for k in range(100001):
    if k in (0, 10, 100, 1000, 10000, 100000): Q.append([k, float(sig(X7 @ z).min()), float(sig(z @ [(T0 - m) / s, 1])), float(sig(z @ [(27 - m) / s, 1]))])
    z = z - eta * X7.T @ (sig(X7 @ z) - y7) / len(y7)
R['only_damaged'] = Q
# range by the likelihood ratio: all s(T) for which the best curve through it loses at most 1.92 in the log of the likelihood (95 %)
def span(t):
    B = N * J(w, A(T), y); lo, hi = None, None
    def slope(c):                                   # the best slope for a curve that is held at s(t) = c: the derivative only grows, so halving finds its zero
        a, b = -60., 60.
        for _ in range(80): q = (a + b) / 2; a, b = (q, b) if np.sum((sig((T - t) * q + c) - y) * (T - t)) < 0 else (a, q)
        return a
    f = lambda c: (lambda a: N * float(np.mean(np.logaddexp(0, (T - t) * a + c) - y * ((T - t) * a + c))) - B)(slope(c))
    c0 = w @ [t, 1]; out = []
    for d in (-1, 1):
        a, b = 0., .5
        while f(c0 + d * b) < 1.9207: b *= 1.6
        for _ in range(50): q = (a + b) / 2; a, b = (q, b) if f(c0 + d * q) < 1.9207 else (a, q)
        out.append(float(sig(c0 + d * a)))
    return out
R['range'] = {str(t): span(t) for t in (round(T0, 4), 5, 10, 15, 18, 21, 24, 27)}
R['band'] = [[t] + [round(z, 4) for z in span(float(t))] for t in range(-3, 30)]
# independent check of the range: flights drawn again by lot
rng = np.random.default_rng(1); q = []; bad = 0
for _ in range(4000):
    i = rng.integers(0, N, N)
    if y[i].min() == y[i].max(): bad += 1; continue
    yes, no = T[i][y[i] == 1], T[i][y[i] == 0]
    if yes.max() <= no.min() or no.max() <= yes.min(): bad += 1; continue
    u = np.zeros(2); X_ = X[i]
    for _ in range(25): p = sig(X_ @ u); u = u - np.linalg.solve(X_.T @ (X_ * (p * (1 - p))[:, None]) + 1e-9 * np.eye(2), X_.T @ (p - y[i]))
    q.append([float(sig(u @ [(t - m) / s, 1])) for t in (T0, 15, 21, 27)])
R['again'] = dict(used=len(q), separated=bad, q={str(t): np.quantile(np.array(q)[:, k], [.025, .5, .975]).tolist() for k, t in enumerate((round(T0, 4), 15, 21, 27))})
json.dump(R, open(sys.argv[1], 'w')); print(json.dumps({k: (x if k not in ('T', 'y', 'descent', 'band') else '') for k, x in R.items()}, indent=1)); print({k: x for k, x in R['descent'].items() if k not in ('path', 'J')})
