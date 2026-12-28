"""tune.py DATADIR NETFOLDER OUT.json : what the trained layers detect. First layer: every filter is shown a soft edge at 72 angles, as Hubel and Wiesel did, and its largest output is noted. Second layer: the patches of 14 x 14 points at which each filter gave its largest value"""
import json, sys
import numpy as np
from cnn import two_layers
from data import load
from main import fetch, pictures
A = np.arange(72) * 5
def edge(deg, S=15): g = np.arange(S) - S // 2; X, Y = np.meshgrid(g, g); a = np.deg2rad(deg); return 1 / (1 + np.exp(-(X * np.cos(a) + Y * np.sin(a)) / .4))   # bright on the side to which the angle points
def answers(W, b):
    """the largest output of each filter to the edge at each angle, wherever the edge falls in the patch"""
    F = 5; P = np.stack([np.lib.stride_tricks.sliding_window_view(edge(d), (F, F)).reshape(-1, F * F) for d in A]); return (P @ W.T + b).max(1).T   # filter, angle
def narrow(c): p = np.maximum(c, 0); return float(abs((p * np.exp(1j * np.deg2rad(A))).sum()) / max(p.sum(), 1e-9))   # 1 = one direction only, 0 = all alike
XT, yT, XV, yV, X, y = load(sys.argv[1]); X = pictures(X); q = np.random.default_rng(0); R = {}
for w in ('plain', 'random'):
    N = fetch(two_layers(q), f'{sys.argv[2]}/{w}.npz'); W, b = N.L[0].P; C = answers(W, b); k = [narrow(c) for c in C]; R[w] = dict(filters=np.round(W.reshape(-1, 5, 5), 4).tolist(), bias=b.tolist(), curves=np.round(C, 4).tolist(), narrow=k); print(w, np.round(np.sort(k), 2), 'silent', int((C.max(1) <= 0).sum()), 'mean', np.mean([v for v, c in zip(k, C) if c.max() > 0]))
N = fetch(two_layers(q), f'{sys.argv[2]}/plain.npz'); h = N.forward(X[:2000], 5); R['maps'] = [np.round(N.forward(X[:1], u)[0], 2).tolist() for u in (2, 5)]; best = []   # after the second rectifier
P = np.pad(X[:2000, 0], ((0, 0), (6, 6), (6, 6)))
for k in range(32):
    M = h[:, k].reshape(2000, -1); top = M.max(1); o = np.argsort(-top)[:6]; L = []
    for n in o: i, j = divmod(int(M[n].argmax()), 14); L.append(P[n, 2 * i:2 * i + 14, 2 * j:2 * j + 14])
    best.append(dict(top=float(top[o[0]]), often=float((top > 0).mean()), digits=y[o].tolist(), patches=np.round(L, 2).tolist()))
R['best'] = best; json.dump(R, open(sys.argv[3], 'w'))
