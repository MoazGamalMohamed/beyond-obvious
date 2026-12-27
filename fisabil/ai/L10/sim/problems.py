"""problems.py OUT.json : numbers of the solved problems of Lecture 10 (three points, coin with 20 tosses, noise read from the loss, best spring, one example and two parameters, choosing d with a validation set)."""
import json, sys
import numpy as np
from numpy.polynomial import legendre
R = {}; a = np.linalg.solve(np.vander([0., 1, 2], 3), [1., 3, 2]); R['three'] = a.tolist(); R['at3'] = float(np.polyval(a, 3)); R['coin20'] = 1 - (1 - 2. ** -20) ** 1000
S, n = .3, 12; f = lambda x: np.sin(np.pi * x); x = np.linspace(-1, 1, n); g = np.linspace(-1, 1, 401); P = lambda t, d: legendre.legvander(t, d - 1) * np.sqrt(2 * np.arange(d) + 1); rng = np.random.default_rng(10); N = 20000
V = f(x) + S * rng.normal(size=(N, n)); F = V @ P(x, 4) @ np.linalg.pinv(P(x, 4)) ; R['noise4'] = float((((F - V) ** 2).mean(1) * n / (n - 4)).mean())      # noise read from the training loss of four parameters
h, w, s2 = .5, 1.2, .09; W = w + np.sqrt(s2 / (n * h)) * rng.normal(size=400000); lam = np.linspace(0, .05, 501); e = [(((h / (h + l)) * W - w) ** 2).mean() for l in lam]; R['spring1'] = dict(theory=s2 / (n * w * w), found=float(lam[int(np.argmin(e))]))
A = np.array([3., 4]); out = []
for q in ([0., 0], [1., 0]):
    q = np.array(q)
    for _ in range(2000): q = q - .01 * 2 * (A @ q - 10) * A
    out.append(q.tolist() + [float(np.linalg.norm(q))])
R['two_parameters'] = out
xv = rng.uniform(-1, 1, (N, n)); Vv = f(xv) + S * rng.normal(size=(N, n)); L = []; T = []; E = []
for d in range(1, 13):
    a = V @ np.linalg.pinv(P(x, d)).T; T.append(((a @ P(x, d).T - V) ** 2).mean(1)); L.append(((np.einsum('ijk,ik->ij', P(xv, d), a) - Vv) ** 2).mean(1)); E.append(((a @ P(g, d).T - f(g)) ** 2).mean(1) + S * S)
L, T, E = map(np.array, (L, T, E)); k = L.argmin(0); R['chosen'] = np.bincount(k + 1, minlength=13)[1:].tolist(); i = np.arange(N); R['error_validation'] = float(E[k, i].mean()); R['error_training'] = float(E[T.argmin(0), i].mean()); R['error_always4'] = float(E[3].mean()); R['best_possible'] = float(E.min(0).mean()); R['flattered'] = float(L.min(0).mean())
print(json.dumps(R, indent=1)); json.dump(R, open(sys.argv[1], 'w'))
