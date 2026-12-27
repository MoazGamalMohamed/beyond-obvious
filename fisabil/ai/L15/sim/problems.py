"""problems.py OUT.json : the numbers of the solved problems, each made without the formula that the solution uses"""
import json, sys
import numpy as np
q = np.random.default_rng(0); R = {}
def slide(x, w): return [float(sum(w[d] * x[i + d] for d in range(len(w)))) for i in range(len(x) - len(w) + 1)]
x = [0, 0, 2, 5, 5, 1]; R['1'] = dict(first=slide(x, [-1, 1]), second=slide(x, [1, -2, 1]), twice=slide(slide(x, [-1, 1]), [-1, 1]))
n, F, K, p = 28, 11, 64, 6; places = (n + 2 * p - F + 1) ** 2; R['2'] = dict(places=places, parameters=K * (F * F + 1) + 10 * (K + 1), products=K * places * F * F + 10 * K, full=784 * 128 + 128 * 10, all_parameters=784 * 128 + 128 + 128 * 10 + 10)
def layer(w, n): W = np.zeros((n, n)); [W.__setitem__((i, (i + d) % n), W[i, (i + d) % n] + v) for i in range(n) for d, v in w.items()]; return W
def gain(w, n=24):   # how much a layer makes each wave taller, measured
    W, t = layer(w, n), np.arange(n); return [[2 * np.pi * k / n, float(np.sqrt(((W @ np.cos(2 * np.pi * k * t / n)) ** 2 + (W @ np.sin(2 * np.pi * k * t / n)) ** 2).mean()))] for k in range(n // 2 + 1)]
R['3'] = dict(diff=gain({0: -1, 1: 1}), blur=gain({-1: 1 / 3, 0: 1 / 3, 1: 1 / 3}))
A, B, X = q.normal(size=(3, 3)), q.normal(size=(3, 3)), q.normal(size=(12, 12))
def walk(x, w): a, b = w.shape; return np.array([[(w * x[i:i + a, j:j + b]).sum() for j in range(x.shape[1] - b + 1)] for i in range(x.shape[0] - a + 1)])
C = np.zeros((5, 5))
for i in range(3):
    for j in range(3): C[i:i + 3, j:j + 3] += A[i, j] * B
R['4'] = dict(two=float(abs(walk(walk(X, A), B) - walk(X, C)).max()), order=float(abs(walk(walk(X, A), B) - walk(walk(X, B), A)).max()), flip=float(abs(walk(X, A) - np.array([[sum(A[::-1, ::-1][u, v] * X[i + 2 - u, j + 2 - v] for u in range(3) for v in range(3)) for j in range(10)] for i in range(10)])).max()))
M4, M6 = [np.array([q.normal(size=m).max() for _ in range(300)]) for m in (10 ** 4, 10 ** 6)]; R['5'] = dict(top4=float(M4.mean()), top6=float(M6.mean()), wall4=float(np.sqrt(2 * np.log(1e4))), wall6=float(np.sqrt(2 * np.log(1e6))), above4=float((M4 > np.sqrt(2 * np.log(1e4))).mean()))
def loss(w): return .5 * (max(slide([1, 3, 2, 0], w)) - 1) ** 2
e = 1e-6; R['6'] = [float((loss([1 + e, -1]) - loss([1 - e, -1])) / 2 / e), float((loss([1, -1 + e]) - loss([1, -1 - e])) / 2 / e)]
n = 12; I = np.eye(n); T = np.roll(I, 1, 0); S = I[(-np.arange(n)) % n]; free = lambda G: int(n * n - np.linalg.matrix_rank(np.vstack([np.kron(I, g) - np.kron(g.T, I) for g in G]))); R['7'] = dict(move=free([T]), both=free([T, S]))
x = q.random((28, 28)); w = q.normal(size=(3, 3)); pad = lambda z: np.pad(z, 1); mv = lambda z: np.pad(z, ((0, 0), (1, 0)))[:, :28]; D = abs(mv(walk(pad(x), w)) - walk(pad(mv(x)), w)); R['8'] = dict(columns=[int(j) for j in np.where(D.max(0) > 1e-9)[0]], inside=float(D[:, 1:27].max()))
print({k: v for k, v in R.items() if k != '3'}, max(abs(g - 2 * abs(np.sin(k / 2))) for k, g in R['3']['diff']), max(abs(g - abs(1 + 2 * np.cos(k)) / 3) for k, g in R['3']['blur'])); json.dump(R, open(sys.argv[1], 'w'))
