"""saddle.py OUT.json : a pass between two mountains. L = x^2/2 - y^2/2 + y^4/4: flat at (0, 0), two bottoms at y = +-1.
1. how long descent waits near the pass, against ln(1 / y0) / ln(1 + eta); 2. how often a random symmetric table of curvatures points up in every direction."""
import json, sys, numpy as np
R = {}; g = lambda p: np.array([p[0], -p[1] + p[1] ** 3]); eta = .1; W = []
for y0 in (1e-2, 1e-4, 1e-8, 0.):
    p = np.array([1.5, y0]); P = [p.tolist()]; k = 0
    while abs(p[1]) < .5 and k < 2000: p = p - eta * g(p); k += 1; P.append(p.tolist())
    W.append(dict(y0=y0, steps=k, theory=float(np.log(.5 / y0) / np.log(1 + eta)) if y0 else None)); R['path_' + str(y0)] = P[:400]
R['wait'] = W; rng = np.random.default_rng(2); R['all_up'] = []
M = 1000000
for n in (1, 2, 3, 4, 5, 6):
    up = 0
    for _ in range(1 if n < 5 else 20): A = rng.standard_normal((M, n, n)); A = (A + A.transpose(0, 2, 1)) / 2; up += int((np.linalg.eigvalsh(A)[:, 0] > 0).sum())
    R['all_up'].append([n, up / (M if n < 5 else 20 * M)])
R['two_exact'] = (2 - 2 ** .5) / 4; json.dump(R, open(sys.argv[1], 'w')); print({k: x for k, x in R.items() if 'path' not in k})
