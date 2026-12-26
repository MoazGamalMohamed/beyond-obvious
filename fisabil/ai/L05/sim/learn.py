"""learn.py DATADIR [OUT.json]: Lorenz's accident in the training of the neuron of Lecture 4 (2 against 3, 12000 pictures): the weights are typed again with few decimals in the middle
of the way. In weather the difference grows; here it dies away. Then the whole training with 16-bit numbers."""
import json, sys
import numpy as np


def pick(z): k = (z['y'] == 2) | (z['y'] == 3); X = z['X'][k].reshape(-1, 784) / 255; return np.hstack([X, np.ones((len(X), 1))]), np.where(z['y'][k] == 3, 1., -1.)


D = sys.argv[1]; (X, y), (T, t) = pick(np.load(D + '/train.npz')), pick(np.load(D + '/test.npz')); N = len(X); C, c = X.T @ X / N, X.T @ y / N; grad = lambda w: 2 * (C @ w - c); E = lambda w: ((X @ w - y) ** 2).mean(); right = lambda w: 100 * (np.sign(T @ w) == t).mean()
assert np.allclose(grad(np.ones(785)), 2 * (X @ np.ones(785) - y) @ X / N); eta = .04; lam = 2 * np.linalg.eigvalsh(C); print('one step multiplies a difference, in every direction, by a number between %.3f and %.6f' % (1 - eta * lam[-1], 1 - eta * max(lam[0], 0)))
w = np.zeros(785)
for k in range(10): w -= eta * grad(w)
out = {}; i = np.argsort(-abs(w[:784]))[[0, 40]]; out['typed'] = [[float(w[k]), float(np.round(w[k], 1))] for k in i]; print('two weights after 10 steps and typed with one decimal:', out['typed'])
for g in (3, 2, 1):
    a, b = w.copy(), np.round(w, g); d = [np.linalg.norm(a - b)]; e = [E(b) - E(a)]
    for k in range(300): a -= eta * grad(a); b -= eta * grad(b); d.append(np.linalg.norm(a - b)); e.append(E(b) - E(a))
    print(g, 'decimals: distance of the weights at the start %.4f, after 50 steps %.4f, after 300 %.4f; largest later/earlier ratio %.4f ; difference of the error at the start %.2e, after 50 %.2e, after 300 %.2e ; right %.2f and %.2f' % (d[0], d[50], d[300], max(np.array(d[1:]) / d[:-1]), e[0], e[50], e[300], right(a), right(b))); out[g] = dict(d=d, e=e)
U = {}
for ty in (np.float64, np.float32, np.float16):                # every number that is kept (picture, answer, weight, gradient) has this many bits; the sums run over 200 pictures at a time
    A, q = X.astype(ty), y.astype(ty); v = np.zeros(785, ty); s = ty(eta)
    for k in range(50):
        g = np.zeros(785, np.float32 if ty == np.float16 else ty)
        for i in range(0, N, 2000): z = (A[i:i + 2000].astype(g.dtype) @ v.astype(g.dtype)).astype(ty); g += (2 * (z - q[i:i + 2000]).astype(g.dtype) @ A[i:i + 2000].astype(g.dtype)) / N
        v = (v - s * g.astype(ty)).astype(ty)
    v = v.astype(float); U[ty.__name__] = [E(v), right(v)]; print(ty.__name__, 'error %.6f, right %.2f %%' % tuple(U[ty.__name__]))
out['types'] = U
if len(sys.argv) > 2: json.dump(out, open(sys.argv[2], 'w'))
