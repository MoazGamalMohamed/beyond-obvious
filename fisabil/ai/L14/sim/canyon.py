"""canyon.py OUT.json : the quadratic loss L = (h1 w1^2 + h2 w2^2) / 2 with condition number h2 / h1 = kappa: steps needed without and with momentum, against the theory; the two paths; two inputs in different units before and after batch normalization"""
import json, sys
import numpy as np
R = {}


def walk(h, eta, beta, w, tol=1e-3, most=200000):
    v = np.zeros(2); P = [w.copy()]; s = np.linalg.norm(w)
    while np.linalg.norm(P[-1]) > tol * s and len(P) < most: v = beta * v - eta * h * w; w = w + v; P.append(w.copy())
    return np.array(P)


R['steps'] = []
for k in (1, 3, 10, 30, 100, 300, 1000, 3000):
    h = np.array([1., k]); w = np.array([1., 1.]); a = walk(h, 2 / (1 + k), 0, w); r = np.sqrt(k); b = walk(h, (2 / (1 + r)) ** 2, ((r - 1) / (r + 1)) ** 2, w); R['steps'].append([k, len(a) - 1, len(b) - 1, float(np.log(1e-3) / np.log((k - 1) / (k + 1))) if k > 1 else 1, float(np.log(1e-3) / np.log((r - 1) / (r + 1))) if k > 1 else 1])
print(R['steps']); h = np.array([1., 30.]); w = np.array([-9., 1.]); R['plain'] = walk(h, 1.9 / 30, 0, w)[:120].round(4).tolist(); R['ball'] = walk(h, 1.2 / 30, .8, w)[:120].round(4).tolist()
# two inputs in different units: age in years (20 to 60) and income in pounds (2000 to 20000): the mean square error and its two curvatures
q = np.random.default_rng(1); a, c = q.uniform(20, 60, 400), q.uniform(2000, 20000, 400); f = lambda x: np.linalg.eigvalsh(x @ x.T / 400); raw = f(np.stack([a, c])); z = lambda u: (u - u.mean()) / u.std(); lev = f(np.stack([z(a), z(c)])); R['units'] = dict(raw=raw.tolist(), kraw=float(raw[1] / raw[0]), klev=float(lev[1] / lev[0])); print(R['units'])
json.dump(R, open(sys.argv[1], 'w'))
