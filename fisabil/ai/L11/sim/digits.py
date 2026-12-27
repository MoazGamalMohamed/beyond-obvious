"""digits.py DATADIR OUT.json : 60000 pictures of digits. Ten neurons alone, then ten neurons that listen to n friends whose questions were drawn by lot (one hidden layer, only the last layer learns, by least squares with a small spring).
And the price of learning the questions too, if every slope is measured by the definition: two runs over the pictures for every parameter."""
import json, sys, time
import numpy as np
tr, te = [np.load(f'{sys.argv[1]}/{n}.npz') for n in ('train', 'test')]; f = lambda d: (d['X'].reshape(-1, 784).astype(np.float32) / 255, d['y'].astype(int)); X, y = f(tr); Z, t = f(te); m = X.mean(0); X -= m; Z -= m; Y = np.eye(10, dtype=np.float32)[y] - .1; R = dict(rows=[]); T0 = time.time()
def last(P, Q):
    P, Q = [np.c_[a, np.ones(len(a), np.float32)] for a in (P, Q)]; G = (P.T @ P).astype(np.float64) / len(P); W = np.linalg.solve(G + 1e-4 * np.trace(G) / len(G) * np.eye(len(G)), (P.T @ Y).astype(np.float64) / len(P)).astype(np.float32); return float(((P @ W).argmax(1) != y).mean()), float(((Q @ W).argmax(1) != t).mean())
R['rows'].append([0, *last(X, Z)]); print(R['rows'][-1], flush=True)
for n in (30, 100, 300, 1000, 3000):
    A = np.random.default_rng(n).normal(size=(784, n)).astype(np.float32) / 28; h = lambda V: np.maximum(0, V @ A); R['rows'].append([n, *last(h(X), h(Z))]); print(R['rows'][-1], '%.0f s' % (time.time() - T0), flush=True)
n = 32; A, b, B, c = [np.random.default_rng(1).normal(size=s).astype(np.float32) / 28 for s in ((784, n), (n,), (n, 10), (10,))]; q = []
for _ in range(9): t0 = time.perf_counter(); s = np.maximum(0, X @ A + b) @ B + c; s -= s.max(1, keepdims=True); L = float((np.log(np.exp(s).sum(1)) - s[np.arange(len(y)), y]).mean()); q.append(time.perf_counter() - t0)
K = 784 * n + n + n * 10 + 10; R['cost'] = dict(parameters=K, runs=2 * K, one_run=float(np.median(q)), one_step_hours=2 * K * float(np.median(q)) / 3600); json.dump(R, open(sys.argv[2], 'w')); print(R['cost'])
