"""pool.py DATADIR WALK.json OUT.json [mean flat] : why the maximum and not the mean of the map? The network of walk.py (same first weights, same training pictures, same steps) with two other ways to sum up a map:
   mean : every answer passes the rectifier, then the mean over all places
   flat : the mean of the map without a rectifier. By exchanging two sums it is (sum of the weights) x (all the ink) / places + b, so all 64 neurons see one number, the ink
Measured: the error on the page of the lessons (40 x 40) and on a page of 64 x 64 at places drawn at random, as walk.py did for the maximum"""
import json, os, sys, time
import numpy as np
from data import load
from walk import F, K, PAD, Walker, page, patches, train
GAIN = float(os.environ.get('GAIN', 30))


class Mean(Walker):
    """h_k = g x mean over the places i of f(W_k . x_i + b_k), f = rectifier (flat = False) or f(s) = s (flat = True). The gain g only changes the unit of h (the ten outputs could absorb it); without it the 64 reports are tiny and the same recipe learns slowly"""
    flat, g = False, 1.

    def forward(self, X, side):
        W, b, V, c = self.P; C = patches(X, side); s = C @ W.T + b
        if not self.flat: np.maximum(s, 0, out=s)
        h = self.g * s.mean(1); self.memo = C, s, h; return h @ V.T + c

    def slopes(self, X, y, side):
        z = self.forward(X, side); B = len(y); C, s, h = self.memo; n = C.shape[1]; p = np.exp(z - z.max(1, keepdims=True)); p /= p.sum(1, keepdims=True); L = float(-np.log(p[np.arange(B), y] + 1e-30).mean()); D = p; D[np.arange(B), y] -= 1; D /= B
        u = np.broadcast_to((self.g * (D @ self.P[2]) / n)[:, None], s.shape) * (1 if self.flat else s > 0); u = u.astype(C.dtype)                 # every active place has a derivative
        return L, [u.reshape(-1, K).T @ C.reshape(-1, F * F), u.sum((0, 1)), D.T @ h, D.sum(0)]


if __name__ == '__main__':
    XT, yT, XV, yV, X, y = load(sys.argv[1]); W = json.load(open(sys.argv[2])); R = json.load(open(sys.argv[3])) if os.path.exists(sys.argv[3]) else {}; R['max'] = dict(test=W['test'], first=dict(map(tuple, W['place']))[0], lot=W['lot']); q = np.random.default_rng(4)
    for name in sys.argv[4:] or ('mean', 'flat'):
        t0 = time.time(); N = Mean(3, np.float64); N.flat, N.g = name == 'flat', GAIN; N.P[1] += .05 * q.normal(size=K); Z, t = XT[:, :4].astype(float), yT[:4]; Q = page(Z, 40).astype(float); L, G = N.slopes(Q, t, 40); worst = 0
        for p, g in zip(N.P, G):
            for _ in range(8): i = tuple(q.integers(0, n) for n in p.shape); o = p[i]; p[i] = o + 1e-6; a = N.slopes(Q, t, 40)[0]; p[i] = o - 1e-6; b = N.slopes(Q, t, 40)[0]; p[i] = o; worst = max(worst, abs((a - b) / 2e-6 - g[i]))
        N = Mean(0); N.flat, N.g = name == 'flat', GAIN; steps = int(os.environ.get('STEPS', 2500)); T = train(N, XT, yT, steps); n = 2000; U, u = X[:, :n], y[:n]; at = [tuple(v) for v in np.random.default_rng(5).integers(10, 27, (n, 2))]
        R[name] = dict(gain=GAIN, check=[worst, float(max(abs(g).max() for g in G))], loss=T[::10], test=N.error(page(X, 40), y, 40), first=N.error(page(U, 40), u, 40), lot=N.error(page(U, 64, at), u, 64), time=time.time() - t0)
        if N.flat:   # the exchange of the two sums, checked on the trained network with every digit far from the rim
            A = page(U[:, :50], 64, [(18, 18)] * 50).astype(float); N.P = [p.astype(float) for p in N.P]; N.forward(A, 64); h = N.memo[2]; M = (64 - F + 1) ** 2; R[name]['ink'] = float(abs(h - GAIN * (A.sum(0)[:, None] * N.P[0].sum(1) / M + N.P[1])).max() / abs(h).max())
        print(name, {k: v for k, v in R[name].items() if k != 'loss'}, flush=True); json.dump(R, open(sys.argv[3], 'w'))
