"""walk.py DATADIR OUT.json NET.npz : 64 filters of 11 x 11 at every place of the picture; of each feature map only the maximum is kept (max pooling), then ten output neurons. Its error, and the error when the digit moves over a larger page, against the network of Lecture 13 whose weights belong to fixed places"""
import json, sys, time
import numpy as np
from data import load
F, K, PAD = 11, 64, 6


def patches(X, side):
    """columns of side * side numbers -> (pictures, places, F * F)"""
    A = X.T.reshape(-1, side, side); V = np.lib.stride_tricks.sliding_window_view(A, (F, F), (1, 2)); return V.reshape(len(A), -1, F * F)


def page(X, side, at=None):
    """the 28 x 28 pictures on black pages of side * side, the corner of picture k at at[k]"""
    n = X.shape[1]; Z = np.zeros((n, side, side), np.float32); P = X.T.reshape(n, 28, 28); at = [(PAD, PAD)] * n if at is None else at
    for k, (i, j) in enumerate(at): Z[k, i:i + 28, j:j + 28] = P[k]
    return Z.reshape(n, -1).T


class Walker:
    def __init__(self, seed=0, dtype=np.float32):
        q = np.random.default_rng(seed); self.P = [(q.normal(size=(K, F * F)) * np.sqrt(.5) / F).astype(dtype), np.zeros(K, dtype), (q.normal(size=(10, K)) / np.sqrt(K)).astype(dtype), np.zeros(10, dtype)]

    def forward(self, X, side):
        W, b, V, c = self.P; C = patches(X, side); s = C @ W.T; j = s.argmax(1); h = np.maximum(np.take_along_axis(s, j[:, None], 1)[:, 0] + b, 0); self.memo = C, j, h; return h @ V.T + c

    def slopes(self, X, y, side):
        s = self.forward(X, side); B = len(y); C, j, h = self.memo; p = np.exp(s - s.max(1, keepdims=True)); p /= p.sum(1, keepdims=True); L = float(-np.log(p[np.arange(B), y] + 1e-30).mean()); D = p; D[np.arange(B), y] -= 1; D /= B; d = (D @ self.P[2]) * (h > 0)
        return L, [np.einsum('bk,bkf->kf', d, C[np.arange(B)[:, None], j]), d.sum(0), D.T @ h, D.sum(0)]   # only the place of the maximum has a derivative

    def error(self, X, y, side, B=250): return float(np.mean(np.concatenate([self.forward(X[:, i:i + B], side).argmax(1) != y[i:i + B] for i in range(0, X.shape[1], B)])))


def train(N, X, y, steps, eta=.003, B=100, seed=1):
    q = np.random.default_rng(seed); m, v = [np.zeros_like(p) for p in N.P], [np.zeros_like(p) for p in N.P]; T = []
    for t in range(1, steps + 1):
        j = q.integers(0, X.shape[1], B); L, G = N.slopes(page(X[:, j], 28 + 2 * PAD), y[j], 28 + 2 * PAD); T.append(L); e = eta * (1 + np.cos(np.pi * t / steps)) / 2
        for p, g, a, u in zip(N.P, G, m, v): a *= .9; a += .1 * g; u *= .999; u += .001 * g * g; p -= (e * (a / (1 - .9 ** t)) / (np.sqrt(u / (1 - .999 ** t)) + 1e-8)).astype(p.dtype)
    return T


if __name__ == '__main__':
    XT, yT, XV, yV, X, y = load(sys.argv[1]); t0 = time.time(); q = np.random.default_rng(4); N = Walker(3, np.float64); Z, t = XT[:, :6].astype(float), yT[:6]; Q = page(Z, 40).astype(float); L, G = N.slopes(Q, t, 40); worst = 0
    for p, g in zip(N.P, G):
        for _ in range(60): i = tuple(q.integers(0, n) for n in p.shape); o = p[i]; p[i] = o + 1e-6; a = N.slopes(Q, t, 40)[0]; p[i] = o - 1e-6; b = N.slopes(Q, t, 40)[0]; p[i] = o; worst = max(worst, abs((a - b) / 2e-6 - g[i]))
    R = dict(check=[worst, float(max(abs(g).max() for g in G))], parameters=sum(p.size for p in Walker().P)); N = Walker(0); T = train(N, XT, yT, 2500); R['loss'] = T[::10]; R['time'] = time.time() - t0; print(R['check'], R['parameters'], round(R['time']), flush=True)
    R['val'] = N.error(page(XV, 40), yV, 40); R['test'] = N.error(page(X, 40), y, 40); n = 2000; U, u = X[:, :n], y[:n]; R['place'] = [[d, N.error(page(U, 64, [(18, 18 + d)] * n), u, 64)] for d in (-8, -4, 0, 4, 8)]; R['lot'] = N.error(page(U, 64, [tuple(v) for v in q.integers(10, 27, (n, 2))]), u, 64); np.savez(sys.argv[3], **{k: p for k, p in zip('WbVc', N.P)})
    print({k: v for k, v in R.items() if k != 'loss'}, round(time.time() - t0)); json.dump(R, open(sys.argv[2], 'w'))
