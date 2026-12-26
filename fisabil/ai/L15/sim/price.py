"""price.py DATADIR NET.npz OUT.json : what the walkers lost and what they must not be given: a digit cut into two halves that are pulled apart, and a seven turned upside down"""
import json, sys
import numpy as np
from data import load
from walk import Walker, page
XT, yT, XV, yV, X, y = load(sys.argv[1]); N = Walker(0); Z = np.load(sys.argv[2]); N.P = [Z[k] for k in 'WbVc']; n = 2000; U, u = X[:, :n], y[:n]; R = {}
def says(P, side=64): return np.concatenate([N.forward(P[:, i:i + 200], side).argmax(1) for i in range(0, P.shape[1], 200)])
def halves(gap):
    A = U.T.reshape(n, 28, 28); Q = np.zeros((n, 64, 64), np.float32); top = 18 - gap // 2; Q[:, top:top + 14, 18:46] = A[:, :14]; Q[:, top + 14 + gap:top + 28 + gap, 18:46] = A[:, 14:]; return Q.reshape(n, -1).T
R['halves'] = [[g, float((says(halves(g)) != u).mean())] for g in (0, 2, 4, 8, 12, 16)]
R['turned'] = {}
for d in (7, 8): V = X[:, y == d].T.reshape(-1, 28, 28)[:, ::-1]; R['turned'][d] = np.bincount(says(page(V.reshape(len(V), -1).T, 48), 48), minlength=10).tolist()
q = np.random.default_rng(6); a = says(page(U, 64, [(18, 18)] * n)); R['same'] = int(sum((says(page(U, 64, [tuple(v) for v in q.integers(10, 27, (n, 2))])) != a).sum() for _ in range(3))); print(R); json.dump(R, open(sys.argv[3], 'w'))
