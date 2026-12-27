"""digits.py DATADIR OUT.json : 784-32-10. (1) all 25450 slopes by the walk back against the definition, one parameter after another (64-bit, 60 pictures); (2) the time of one run forward and of all slopes on 60000 pictures; (3) 1000 steps of descent with all pictures."""
import json, sys, time
import numpy as np
from back import start, slopes, loss, walk
tr, te = [np.load(f'{sys.argv[1]}/{n}.npz') for n in ('train', 'test')]; f = lambda d: (d['X'].reshape(-1, 784).T.astype(np.float32) / 255, d['y'].astype(int)); X, y = f(tr); Z, t = f(te); m = X.mean(1, keepdims=True); X -= m; Z -= m; R = {}; size = [784, 32, 10]
i = np.random.default_rng(0).permutation(len(y))[:60]; W, b = start(size, 1, np.float64); x, yy = X[:, i].astype(np.float64), y[i]; gW, gb = slopes(W, b, x, yy); e = 1e-5; bad, big, T0, N, pairs = 0., 0., time.time(), 0, []
for A, G in zip(W + b, gW + gb):
    for k in np.ndindex(A.shape): v = A[k]; A[k] = v + e; u = loss(W, b, x, yy); A[k] = v - e; d = (u - loss(W, b, x, yy)) / (2 * e); A[k] = v; bad = max(bad, abs(d - G[k])); big = max(big, abs(G[k])); N += 1; pairs.append((d, G[k]))
R['check'] = dict(parameters=N, worst=bad, largest=big, seconds=time.time() - T0); print(R['check'], flush=True); j = np.random.default_rng(3).permutation(N)[:260]; R['pairs'] = [[round(float(v), 6) for v in pairs[k]] for k in j]; R['pmax'] = 1.1 * max(abs(v) for p in R['pairs'] for v in p)
W, b = start(size, 1); q = lambda g: sorted((lambda t0: (g(), time.perf_counter() - t0)[1])(time.perf_counter()) for _ in range(9))[4]; R['time'] = dict(run=q(lambda: loss(W, b, X, y)), all=q(lambda: slopes(W, b, X, y))); print(R['time'], flush=True)
err = lambda V, r: float((walk(W, b, V)[1][-1].argmax(0) != r).mean()); R['path'], R['run'] = [], []; T0 = time.time()
for s in range(1001):
    if s in (0, 1, 3, 10, 30, 100, 300, 1000): R['path'].append([s, loss(W, b, X, y), err(X, y), err(Z, t), time.time() - T0]); print(R['path'][-1], flush=True)
    if s % 10 == 0 or s < 20: R['run'].append([s, err(Z, t)])
    if s < 1000:
        gW, gb = slopes(W, b, X, y)
        for A, G in zip(W + b, gW + gb): A -= np.float32(.3) * G
json.dump(R, open(sys.argv[2], 'w'))
