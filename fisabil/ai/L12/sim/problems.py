"""problems.py OUT.json : problems 1, 3, 5, 7 and 8 of the notes. Problem 8: a walk back that forgets the doors g' : what the check says, and whether the loss falls all the same."""
import json, sys
import numpy as np
from back import start, slopes, loss, walk
R = {}; f = lambda w: np.sin(np.exp(w * w)); R['one'] = [float(2 * .5 * np.exp(.25) * np.cos(np.exp(.25))), float((f(.5 + 1e-5) - f(.5 - 1e-5)) / 2e-5)]
W = [np.array([[1., 1], [1, 1]]), np.array([[1., -1]])]; b = [np.array([0., -1]), np.array([0.])]; g = slopes(W, b, np.array([[1.], [0.]]), np.array([[1.]]), kind='square'); R['three'] = float(max(np.abs(v).max() for G in g for v in G)); R['five'] = [1000 * 1000 + 1000 * 5, 1000 * 1000 * 5 + 1000 * 5]; R['seven'] = [1, .5, 1.5, 3.]


def forgets(W, b, X, y):
    S, H = walk(W, b, X); D = (H[-1] - y) / X.shape[1]; gW, gb = [None] * len(W), [None] * len(W)
    for l in range(len(W) - 1, -1, -1): gW[l] = D @ H[l].T; gb[l] = D.sum(1); D = W[l].T @ D
    return gW, gb


def definition(W, b, X, y, e=1e-6):
    out = []
    for A in W + b:
        G = np.empty_like(A)
        for k in np.ndindex(A.shape): v = A[k]; A[k] = v + e; u = loss(W, b, X, y, kind='square'); A[k] = v - e; G[k] = (u - loss(W, b, X, y, kind='square')) / (2 * e); A[k] = v
        out.append(G)
    return out


good, bad, size, fell, ratio = 0., [], [], 0, []
for s in range(200):
    q = np.random.default_rng(s); W, b = start([2, 3, 1], s, np.float64); X = q.normal(size=(2, 40)); y = np.abs(X[:1]) - X[1:] ** 2 / 2; T = definition(W, b, X, y); a = slopes(W, b, X, y, kind='square'); c = forgets(W, b, X, y)
    good = max(good, max(np.abs(u - v).max() for u, v in zip(T, a[0] + a[1]))); bad.append(max(np.abs(u - v).max() for u, v in zip(T, c[0] + c[1]))); size.append(max(np.abs(u).max() for u in T)); L = []
    for way in (lambda *z: slopes(*z, kind='square'), forgets):
        V, d = [w.copy() for w in W], [w.copy() for w in b]; L0 = loss(V, d, X, y, kind='square')
        for _ in range(2000):
            gW, gb = way(V, d, X, y)
            for A, G in zip(V + d, gW + gb): A -= .03 * G
        L.append(loss(V, d, X, y, kind='square'))
    fell += L[1] < L0; ratio.append([L0, *L])
r = np.array(ratio); R['eight'] = dict(check_good=good, check_forgets=float(np.median(bad)), slope=float(np.median(size)), fell=int(fell), of=200, median=np.median(r, 0).tolist()); json.dump(R, open(sys.argv[1], 'w')); print(json.dumps(R))
