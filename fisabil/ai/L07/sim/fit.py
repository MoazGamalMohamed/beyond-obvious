"""fit.py OUT.json : every fit of the lecture. The line is found three independent ways: the formula w = cov / var, the normal equations, and rolling downhill with the machine of Lecture 6 (tape.py), which knows neither formula."""
import json, os, sys; sys.path[:0] = [os.path.join(os.path.dirname(os.path.abspath(__file__)), p) for p in ('.', '..')]
import numpy as np; from data import *; from tape import T
def line(x, y): dx, dy = x - x.mean(), y - y.mean(); w = (dx @ dy) / (dx @ dx); return w, y.mean() - w * x.mean()
def solve(X, y): w = np.linalg.solve(X.T @ X, X.T @ y); e = X @ w - y; s2 = e @ e / (len(y) - X.shape[1]); return w, e, np.sqrt(s2 * np.diag(np.linalg.inv(X.T @ X)))
OUT = {}; n = len(r); one = np.ones(n)
# 1. three points by hand
w, b = line(np.array([1., 2, 3]), np.array([1., 3, 2])); assert abs(w - .5) < 1e-12 and abs(b - 1) < 1e-12
# 2. Hubble's 24, one line
w, b = line(r, v); e = w * r + b - v; w2, e2, sd = solve(np.c_[r, one], v); assert np.allclose([w, b], w2)
W, B = T(0.), T(0.); hist = []
for k in range(4001):
    P = W * T(r) + B - T(v); L = (P * P).sum() * (1 / n); W.g = B.g = 0.; L.backward(); hist.append(float(L.v)); gw, gb = float(np.sum(W.g)), float(np.sum(B.g))
    if k < 4000: W, B = T(float(W.v) - .3 * gw), T(float(B.v) - .3 * gb)
OUT['line'] = dict(w=w, b=b, L=float((e ** 2).mean()), typical=float((e ** 2).mean() ** .5), forces=float(e.sum()), torques=float((e * r).sum()), sd=sd.tolist(), r_mean=r.mean(), v_mean=v.mean(), Lmean=float(v.var()), rolled=[float(W.v), float(B.v)], g=[gw, gb], corr2=float(np.corrcoef(r, v)[0, 1] ** 2))
W, B = T(w), T(b); P = W * T(r) + B - T(v); L = (P * P).sum() * (1 / n); L.backward(); OUT['line']['g_at_formula'] = [float(np.sum(W.g)), float(np.sum(B.g))]
# 3. Hubble's own solution: the Sun's motion as three more parameters
def sky(a, d): return np.c_[r, np.cos(a) * np.cos(d), np.sin(a) * np.cos(d), np.sin(d)]
def precess(a, d, years):                                              # rotate the axes back from J2000 (Lieske 1977, first order terms are enough for a century)
    t = years / 100; z0, z, th = [np.radians(c * t / 3600) for c in (2306.2181, 2306.2181, 2004.3109)]; p = np.c_[np.cos(d) * np.cos(a), np.cos(d) * np.sin(a), np.sin(d)]
    Rz = lambda u: np.array([[np.cos(u), np.sin(u), 0], [-np.sin(u), np.cos(u), 0], [0, 0, 1]]); Ry = lambda u: np.array([[np.cos(u), 0, -np.sin(u)], [0, 1, 0], [np.sin(u), 0, np.cos(u)]]); q = p @ (Rz(-z) @ Ry(th) @ Rz(-z0)).T; return np.arctan2(q[:, 1], q[:, 0]), np.arcsin(q[:, 2])
for name, (a, d) in dict(J2000=(alpha, delta), y1900=precess(alpha, delta, -100)).items():
    c, e, sd = solve(sky(a, d), v); OUT['hubble_' + name] = dict(K=c[0], X=c[1], Y=c[2], Z=c[3], sd=sd.tolist(), mean_abs=float(abs(e).mean()), speed=float(np.linalg.norm(c[1:])), perp=(sky(a, d).T @ e).tolist())
c, e, sd = solve(np.c_[sky(alpha, delta), one], v); OUT['hubble_const'] = dict(K=c[0], const=c[4], sd=sd.tolist())
# 4. the other question, the 2001 table, Anscombe, ages
OUT['swapped'] = float(1 / line(v, r)[0]); OUT['sn'] = dict(origin=float(D @ V / (D @ D)), line=list(map(float, line(D, V))), mean_ratio=float((V / D).mean()), n=len(D), Dmax=D.max())
OUT['anscombe'] = [dict(w=float(p[0]), b=float(p[1]), L=float(np.mean((p[0] * np.array(x) + p[1] - np.array(y)) ** 2))) for x, y in ANSCOMBE for p in [line(np.array(x, float), np.array(y, float))]]
AGE = 3.0856776e19 / (3.15576e7 * 1e9); OUT['age_Gyr'] = {str(k): AGE / k for k in (465, 500, 72, 73.5, 67.24)}
c = 7.; w7, b7 = line(c * r, v); OUT['ruler'] = dict(c=c, w=w7, w_times_c=w7 * c, L=float(((w7 * c * r + b7 - v) ** 2).mean()))
json.dump(OUT, open(sys.argv[1], 'w'), indent=1); print(json.dumps(OUT, indent=1))
