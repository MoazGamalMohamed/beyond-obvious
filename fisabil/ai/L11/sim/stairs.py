"""stairs.py OUT.json : the lamp of the stairs (exclusive or). By hand, one neuron, layers without a bend, and networks that learn it from random starts."""
import json, sys, time
import numpy as np
from net import learn, total, loss
X = np.array([[0., 0], [0, 1], [1, 0], [1, 1]]); y = np.array([0., 1, 1, 0]); R = {}; r = lambda s: np.maximum(s, 0)
R['hand'] = dict(h=[[float(r(a + b)), float(r(a + b - 1))] for a, b in X], out=[float(r(a + b) - 2 * r(a + b - 1)) for a, b in X])
# one neuron: a million random neurons, how many of the four answers are right at best (and the count of each)
q = np.random.default_rng(0); W = q.normal(size=(1000000, 2)); b = q.normal(size=1000000); ok = ((W @ X.T + b[:, None] > 0) == (y > 0)).sum(1); R['one'] = np.bincount(ok, minlength=5).tolist()
# two layers of three without a bend = one layer: the product matrix gives the same answers
A, B, a, c = q.normal(size=(3, 2)), q.normal(size=(1, 3)), q.normal(size=3), q.normal(size=1); Z = q.normal(size=(1000, 2)); R['merge'] = float(np.abs((Z @ A.T + a) @ B.T + c - (Z @ (B @ A).T + B @ a + c)).max())
R['learn'] = {}; t0 = time.time()
for bend, ns in (('relu', (1, 2, 3, 4, 6, 8)), ('none', (4,))):
    for n in ns: th, _ = learn(X, y, n, 1000, 1500, .5, n, bend); good = ((total(th, X, n, bend) > 0) == (y > 0)); R['learn'][f'{bend}{n}'] = [float(good.all(1).mean()), float(good.mean())]; print(bend, n, R['learn'][f'{bend}{n}'], '%.0f s' % (time.time() - t0), flush=True)
th, P = learn(X, y, 2, 40, 1500, .5, 2, 'relu', keep=[0, 5, 10, 20, 40, 80, 150, 300, 600, 1000, 1500]); L = loss(th, X, y, 2); i = int(L.argmin()); bad = int(np.argsort(-L)[len(L) // 5]); R['path'] = {str(k): v[i].round(3).tolist() for k, v in P.items()}; R['stuck'] = {str(k): v[bad].round(3).tolist() for k, v in P.items()}; R['last'] = [float(L[i]), float(L[bad])]
json.dump(R, open(sys.argv[1], 'w')); print({k: v for k, v in R.items() if k not in ('path', 'stuck')})
