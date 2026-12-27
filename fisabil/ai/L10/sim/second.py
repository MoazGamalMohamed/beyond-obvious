"""second.py DATADIR OUT.json : 1000 pictures and N questions drawn by lot, q(x) = max(0, a . x). The parameters are found by least squares; when many choices fit, the shortest one.
Error on new pictures against N: down, up to a peak at N = 1000, down again (double descent). The same with a small spring."""
import json, sys
import numpy as np
tr, te = [np.load(f'{sys.argv[1]}/{n}.npz') for n in ('train', 'test')]; f = lambda d: (d['X'].reshape(-1, 784).astype(np.float64) / 255, d['y'].astype(int)); X, y = f(tr); Z, t = f(te); m = X.mean(0); n = 1000; R = dict(n=n, rows=[])
for N in (10, 20, 50, 100, 200, 300, 400, 500, 600, 700, 800, 900, 950, 1000, 1050, 1100, 1200, 1400, 1700, 2000, 3000, 5000, 10000, 20000):
    q = []
    for s in range(3):
        rng = np.random.default_rng(100 * s + 7); i = rng.permutation(len(X))[:n]; A = rng.normal(size=(784, N)).astype(np.float64) / 28; P, T = np.maximum(0, (X[i] - m) @ A), np.maximum(0, (Z[:4000] - m) @ A); Y = np.eye(10)[y[i]] - .1; K = P @ P.T if N > n else P.T @ P
        U, sv, Vt = np.linalg.svd(P, full_matrices=False); keep = sv > 1e-10 * sv[0]; c = U.T @ Y; W0 = Vt[keep].T @ (c[keep] / sv[keep, None]); lam = 1e-3 * n * np.mean(P ** 2) * N / 30; W1 = Vt.T @ (c * (sv / (sv ** 2 + lam))[:, None])
        r = []
        for W in (W0, W1): r += [float(((P @ W).argmax(1) != y[i]).mean()), float(((T @ W).argmax(1) != t[:4000]).mean()), float(((T @ W - np.eye(10)[t[:4000]] + .1) ** 2).sum(1).mean()), float(np.linalg.norm(W))]
        q.append(r)
    a = np.mean(q, 0).tolist(); R['rows'].append([N] + a + [np.std(q, 0)[1]]); print(N, [round(b, 4) for b in a], flush=True)
json.dump(R, open(sys.argv[2], 'w'))
