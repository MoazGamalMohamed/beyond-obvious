"""order.py OUT.json : the same bowl and the same dot; the dot above (as in the letter nun) or below (as in ba). One convolution layer followed by a global maximum cannot tell them apart; three convolution layers can."""
import json, sys, time
import numpy as np
from cnn import Net, Conv, ReLU, MaxPool, GlobalMax, Dense, train
S = 48


def bowl(q):
    """a bowl 14 to 18 wide and 5 to 7 high, drawn with a soft pen"""
    w, h, c = q.uniform(7, 9), q.uniform(4, 6), q.uniform(.9, 1.3); t = np.linspace(0, np.pi, 80); P = np.stack([h * np.sin(t) ** .7, w * np.cos(t)], 1); g = np.stack(np.meshgrid(np.arange(-2, 9), np.arange(-11, 12), indexing='ij'), -1); d = np.sqrt(((g[:, :, None] - P) ** 2).sum(-1)).min(-1); return np.clip(c + .5 - d, 0, 1)


def dot(q): r = q.uniform(1.2, 1.8); g = np.stack(np.meshgrid(np.arange(-2, 3), np.arange(-2, 3), indexing='ij'), -1); return np.clip(r + .5 - np.abs(g).sum(-1) * .8, 0, 1)


def pair(q):
    """one bowl, one dot, one distance: the dot below (0) and above (1). No patch of side 11 holds both, and no patch is cut by the border"""
    b, d = bowl(q), dot(q); gap = 10; H = 11 + gap + 5; i, j = q.integers(10, S - 10 - H + 1), q.integers(10, S - 10 - 23 + 1); k = j + 11 - 2 + q.integers(-3, 4); Z = np.zeros((2, S, S), np.float32)
    Z[0, i:i + 11, j:j + 23] = b; Z[0, i + 11 + gap:i + 16 + gap, k:k + 5] = d; Z[1, i:i + 5, k:k + 5] = d; Z[1, i + 5 + gap:i + 16 + gap, j:j + 23] = b; return Z


def batch(q, n): Z = np.concatenate([pair(q) for _ in range(n)]); return Z[:, None], np.tile([0, 1], n)


def reach(layers):
    """side of the receptive field: rule r + (F - 1) j, j doubled by every block"""
    r = j = 1; R = []
    for l in layers:
        if isinstance(l, Conv): r += (l.F - 1) * j
        elif isinstance(l, MaxPool): r += j; j *= 2
        else: continue
        R.append(r)
    return R


def measured(q):
    """the same, by changing the pixels one by one and looking which of them change one output in the middle"""
    L = [Conv(1, 2, 5, q), ReLU(), MaxPool(), Conv(2, 2, 5, q), ReLU(), MaxPool(), Conv(2, 2, 5, q), ReLU()]; R = []
    for l in L:
        if l.P: l.P = [np.abs(l.P[0]) + .1, l.P[1]]
    x = q.random((1, 1, 64, 64)).astype(np.float32)
    for n in (1, 3, 4, 6, 7):
        N = Net(L[:n]); base = N.forward(x); m = base.shape[-1] // 2; hit = np.zeros(64, bool)
        for c in range(64): z = x.copy(); z[:, :, :, c] += 5; hit[c] |= bool(N.forward(z)[0, 0, m, m] != base[0, 0, m, m])
        w = np.where(hit)[0]; R.append(int(w[-1] - w[0] + 1))
    return R


if __name__ == '__main__':
    q = np.random.default_rng(0); R = {}; t0 = time.time(); three = lambda: [Conv(1, 8, 5, q), ReLU(), MaxPool(), Conv(8, 12, 5, q), ReLU(), MaxPool(), Conv(12, 12, 5, q), ReLU(), GlobalMax(), Dense(12, 2, q)]; R['reach'] = [reach(three()), measured(q)]; print(R['reach'], flush=True)
    for name, L, steps in (('bag', [Conv(1, 16, 11, q, 0), ReLU(), GlobalMax(), Dense(16, 2, q)], 200), ('layers', three(), 400)):
        N = Net(L); T = train(N, lambda t: batch(q, 25), steps); x, y = batch(np.random.default_rng(99), 500); s = N.forward(x[:400]); R[name] = dict(loss=T[::10], error=N.error(x, y), parameters=int(sum(p.size for l in L for p in l.P)), twin=float(abs(s[0::2] - s[1::2]).max())); print(name, R[name]['error'], R[name]['parameters'], R[name]['twin'], T[-1], round(time.time() - t0), flush=True)
    json.dump(R, open(sys.argv[1], 'w'))
