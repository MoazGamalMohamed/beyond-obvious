"""main.py DATADIR WHICH OUT.json NET.npz : a network with two convolution layers recognizes handwritten digits. WHICH = plain | again (another start) | random (the first layer keeps its random weights) | moved (every training picture is moved at random by up to 4 pixels)"""
import json, sys, time
import numpy as np
from cnn import two_layers, train
from data import load


def pictures(A): return A.T.reshape(-1, 1, 28, 28).astype(np.float32)


def move(x, i, j):
    """the ink moved by i lines and j columns, black behind it"""
    z = np.zeros_like(x); H = 28; z[:, :, max(i, 0):H + min(i, 0), max(j, 0):H + min(j, 0)] = x[:, :, max(-i, 0):H - max(i, 0), max(-j, 0):H - max(j, 0)]; return z


def save(N, name): np.savez(name, **{f'{n}_{i}': p for n, l in enumerate(N.L) for i, p in enumerate(l.P)})
def fetch(N, name): Z = np.load(name); [l.P.__setitem__(i, Z[f'{n}_{i}']) for n, l in enumerate(N.L) for i in range(len(l.P))]; return N


if __name__ == '__main__':
    XT, yT, XV, yV, X, y = load(sys.argv[1]); XT, XV, X = [pictures(a) for a in (XT, XV, X)]; which = sys.argv[2]; q = np.random.default_rng(dict(plain=0, again=1, random=0, moved=0)[which]); N = two_layers(q, small=1. if which == 'random' else .05); start = N.L[0].P[0].copy(); t0 = time.time()
    if which == 'random': N.frozen = (0,)
    def batch(t):
        j = q.integers(0, len(yT), 64); x = XT[j]
        if which == 'moved': x = np.concatenate([move(x[k:k + 8], *q.integers(-4, 5, 2)) for k in range(0, 64, 8)])
        return x, yT[j]
    T = train(N, batch, 3000); R = dict(loss=T[::10], time=time.time() - t0, parameters=int(sum(p.size for l in N.L for p in l.P)), val=N.error(XV, yV)); s = N.says(X); R['test'] = float((s != y).mean()); R['wrong'] = [[int(i), int(y[i]), int(s[i])] for i in np.where(s != y)[0]]
    R['shift'] = [[d, N.error(move(X[:2000], 0, d), y[:2000])] for d in range(7)]; save(N, sys.argv[4]); np.save(sys.argv[4][:-4] + '_start.npy', start); print(which, R['time'], R['val'], R['test'], R['shift']); json.dump(R, open(sys.argv[3], 'w'))
