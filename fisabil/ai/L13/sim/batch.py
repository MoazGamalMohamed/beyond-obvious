"""batch.py DATADIR OUT.json : steps from a few pictures. (1) how far the slope from B pictures is from the slope from all; (2) the error against the number of pictures seen, B = 1, 10, 100, 1000, all; (3) a ball in a valley with noisy slopes: how wide does it shake"""
import json, sys, time
import numpy as np
from back import start, slopes, walk
from data import load
XT, yT, XV, yV, _, _ = load(sys.argv[1]); R = {}; err = lambda W, b: float((walk(W, b, XV)[1][-1].argmax(0) != yV).mean()); q = np.random.default_rng(2); W, b = start([784, 128, 10], 0); flat = lambda G: np.concatenate([g.ravel() for g in G[0] + G[1]]); g = flat(slopes(W, b, XT, yT))
R['noise'] = [[B, float(np.sqrt(np.mean([((flat(slopes(W, b, XT[:, j], yT[j])) - g) ** 2).sum() for j in (q.integers(0, 50000, B) for _ in range(40))]) / (g ** 2).sum()))] for B in (10, 30, 100, 300, 1000, 3000)]; print(R['noise'])
def curve(B, eta, seen):
    W, b = start([784, 128, 10], 0); q = np.random.default_rng(1); n = 0; H = []; M = [m for m in (1000, 3000, 10000, 30000, 100000, 300000, 1000000, 3000000) if m <= seen]; t0 = time.time()
    while M:
        j = q.integers(0, 50000, B) if B < 50000 else slice(None); gW, gb = slopes(W, b, XT[:, j], yT[j]); n += B
        for A, G in zip(W + b, gW + gb): A -= np.float32(eta) * G
        if n >= M[0]: H.append([n, err(W, b), time.time() - t0]); M = [m for m in M if m > n]
    return H
R['seen'] = {}
for B, eta, seen in ((50000, .3, 3e6), (1000, .3, 1e6), (100, .3, 1e6), (10, .1, 3e5), (1, .01, 3e4)): R['seen'][B] = curve(B, eta, seen); print(B, R['seen'][B], flush=True)
# a ball in the valley h w^2 / 2, slope h w + noise of size s / sqrt(B): the width of its shaking against eta s^2 / (B h (2 - eta h))
h, s = 1., 1.; R['shake'] = []
for B in (1, 10, 100):
    for eta in (.03, .1, .3, 1.):
        w = np.zeros(4000)
        for k in range(int(8 / eta) + 20): w -= eta * (h * w + s / np.sqrt(B) * q.normal(size=4000))
        R['shake'].append([B, eta, float((w ** 2).mean()), eta * s * s / B / h / (2 - eta * h)])
print(np.round(R['shake'], 5)); json.dump(R, open(sys.argv[2], 'w'))
