"""edge.py DATADIR OUT.json : a filter with a few weights: a step of brightness and the filter (-1, 1); four small patterns on one digit; the same digit moved; blur"""
import base64, json, sys
import numpy as np
from data import load
def walk(x, w):
    """s[i, j] = sum over the patch of w[u, v] x[i + u, j + v]: the same weights at every place"""
    n, m = w.shape; return sum(w[u, v] * x[u:x.shape[0] - n + 1 + u, v:x.shape[1] - m + 1 + v] for u in range(n) for v in range(m))
if __name__ == '__main__':
    X = load(sys.argv[1])[4]; y = load(sys.argv[1])[5]; r = lambda a: np.round(a, 3).tolist(); line = np.array([0, 0, 0, 0, 1, 1, 1, 1, .5, .5, .5]); R = dict(line=line.tolist(), diff=walk(line[None], np.array([[-1., 1]]))[0].tolist())
    right = np.array([[-1., 0, 1]] * 3); kinds = dict(side=right, down=right.T, blur=np.full((3, 3), 1 / 9)); i = int(np.where(y == 7)[0][3]); x = X[:, i].reshape(28, 28).astype(float); z = np.pad(x, 10); R['digit'] = r(z); R['maps'] = {k: r(walk(z, w)) for k, w in kinds.items()}; R['kinds'] = {k: r(w) for k, w in kinds.items()}
    m = np.roll(z, (3, -5), (0, 1)); R['moved'] = r(m); a, b = walk(z, right), walk(m, right); R['same'] = float(abs(np.roll(a, (3, -5), (0, 1)) - b).max())
    q = np.random.default_rng(0); n = 12; A = q.normal(size=(n, n)); S = np.roll(np.eye(n), 1, 0); C = sum(np.linalg.matrix_power(S, k) @ A @ np.linalg.matrix_power(S.T, k) for k in range(n)) / n   # the part of A that does not care where the ring begins
    M = np.kron(np.eye(n), S) - np.kron(S.T, np.eye(n)); R['ring'] = dict(numbers=n * n, free=int(n * n - np.linalg.matrix_rank(M)), stripes=float(max(abs(C[i, j] - C[(i + 1) % n, (j + 1) % n]) for i in range(n) for j in range(n))), swap=float(abs(S @ C - C @ S).max()), waves=float(max(abs(C @ v - (v.conj() @ C @ v) / n * v).max() for v in [np.exp(2j * np.pi * k * np.arange(n) / n) for k in range(n)])))
    print(R['diff'], R['same'], R['ring']); json.dump(R, open(sys.argv[2], 'w'))
