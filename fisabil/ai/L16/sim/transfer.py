"""transfer.py DATADIR OUT.json : what was learned on some digits serves for others. A network of the lecture learns the digits 0 to 4 from all their pictures (1500 steps). Then it must recognize the digits 5 to 9, of which only n = 5 or 10 pictures each are given.
Three ways, always the same pictures and the same number of steps:
   new    everything starts again from random weights and all three layers learn
   moved  the two convolution layers are kept as the digits 0 to 4 left them; only the last layer learns
   lot    the two convolution layers keep their random weights, untrained; only the last layer learns (is it the learning that helps, or any two layers?)
Errors in the pictures of the digits 5 to 9 of the test set (5000 pictures, other writers). Two networks of the lessons, five draws of the few pictures each."""
import json, sys, time
import numpy as np
from cnn import two_layers, train
from data import load
from main import pictures

XT, yT, XV, yV, X, y = load(sys.argv[1]); XT, X = pictures(XT), pictures(X); low, high = np.where(yT < 5)[0], np.where(y >= 5)[0]; E, e = X[high], y[high]; R = {}; t0 = time.time()


def last(N, x, t, steps=400):
    """only the last layer learns: the answers of the layers below are computed once"""
    B = 500; f = lambda x: np.concatenate([N.forward(x[i:i + B], -1).reshape(len(x[i:i + B]), -1) for i in range(0, len(x), B)]); h, g = f(x), f(E); F = N.L[-1]; q = np.random.default_rng(1); P = [q.normal(size=F.P[0].shape).astype(np.float32) / np.sqrt(h.shape[1]), np.zeros(10, np.float32)]; m = [0 * p for p in P]; v = [0 * p for p in P]
    for k in range(1, steps + 1):
        s = h @ P[0].T + P[1]; p = np.exp(s - s.max(1, keepdims=True)); p /= p.sum(1, keepdims=True); p[np.arange(len(t)), t] -= 1; d = p / len(t); G = [d.T @ h, d.sum(0)]
        for i in range(2): m[i] = .9 * m[i] + .1 * G[i]; v[i] = .999 * v[i] + .001 * G[i] ** 2; P[i] = P[i] - .002 * (1 - k / steps) * (m[i] / (1 - .9 ** k)) / (np.sqrt(v[i] / (1 - .999 ** k)) + 1e-8)
    return float(((g @ P[0].T + P[1]).argmax(1) != e).mean())


for s in range(2):
    q = np.random.default_rng(s); A = two_layers(q)
    def batch(t): j = low[q.integers(0, len(low), 64)]; return XT[j], yT[j]
    train(A, batch, 1500); low_ex = np.where(y < 5)[0]; print('learned 0 to 4, error %.4f, %.0f s' % (A.error(X[low_ex], y[low_ex]), time.time() - t0), flush=True); Z = two_layers(np.random.default_rng(100 + s), small=1.)
    for d in range(5):
        g = np.random.default_rng(10 * s + d)
        for n in (5, 10):
            j = np.concatenate([g.choice(np.where(yT == c)[0], n, replace=False) for c in range(5, 10)]); x, t = XT[j], yT[j]; r = dict(moved=last(A, x, t), lot=last(Z, x, t))
            N = two_layers(np.random.default_rng(200 + 10 * s + d), small=1.); train(N, lambda _: (x, t), 400); r['new'] = N.error(E, e)
            for k, a in r.items(): R.setdefault(f'{k} {n}', []).append(a)
            print(s, d, n, {k: round(a, 4) for k, a in r.items()}, '%.0f s' % (time.time() - t0), flush=True)
json.dump(R, open(sys.argv[2], 'w')); print({k: round(float(np.mean(a)), 4) for k, a in R.items()})
