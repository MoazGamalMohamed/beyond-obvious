"""hand.py OUT.json : the lamp of the stairs with one wrong weight (-1 instead of -2). All nine slopes by hand, by back.py and by the definition; then one step. Also the chain of three gears and the count of paths."""
import json, sys
import numpy as np
from back import slopes, loss, walk
W = [np.array([[1., 1], [1, 1]]), np.array([[1., -1]])]; b = [np.array([0., -1]), np.array([0.])]; X = np.array([[1.], [1.]]); y = np.array([[0.]]); K = dict(kind='square')
gW, gb, D = slopes(W, b, X, y, full=True, **K); R = dict(h=walk(W, b, X)[1][1].ravel().tolist(), s=float(walk(W, b, X)[1][-1][0, 0]), L=loss(W, b, X, y, **K), gW=[g.tolist() for g in gW], gb=[g.tolist() for g in gb], delta=[d.ravel().tolist() for d in D])
e, num = 1e-6, []
for A, G in zip(W + b, gW + gb):
    for i in np.ndindex(A.shape): t = A[i]; A[i] = t + e; u = loss(W, b, X, y, **K); A[i] = t - e; v = loss(W, b, X, y, **K); A[i] = t; num.append(abs((u - v) / (2 * e) - G[i]))
R['check'] = max(num); R['steps'] = {}
for eta in (.02, .05, .1): V = [w - eta * g for w, g in zip(W, gW)]; c = [w - eta * g for w, g in zip(b, gb)]; R['steps'][eta] = [float(walk(V, c, X)[1][-1][0, 0]), loss(V, c, X, y, **K)]
R['size'] = float(sum((g ** 2).sum() for g in gW + gb)); R['paths'] = [[k, 100 ** (k)] for k in (1, 2, 10)]; json.dump(R, open(sys.argv[1], 'w')); print(json.dumps(R))
