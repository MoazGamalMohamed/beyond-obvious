"""problems.py DATADIR NETFOLDER OUT.json : the numbers of the solved problems, each made without the formula that the solution uses"""
import json, sys
import numpy as np
from cnn import Conv, MaxPool, two_layers
from data import load
from main import fetch, pictures
q = np.random.default_rng(0); R = {}
R['1'] = {f'{a}{b}{c}': float(max(a + b + c - 2.5, 0)) for a in (0, 1) for b in (0, 1) for c in (0, 1)}   # two dots and a bowl
def seen(plan):
    """touch the points one by one: which change the middle answer; plan = patches (3) and blocks (2)"""
    n = 64; out = []
    def run(x):
        for F in plan[:k]: x = np.array([x[i:i + 3].sum() for i in range(len(x) - 2)]) if F == 3 else np.array([max(x[i], x[i + 1]) for i in range(0, len(x) - 1, 2)])
        return x
    for k in range(1, len(plan) + 1): x = q.random(n); base = run(x); m = len(base) // 2; hit = [run(np.where(np.arange(n) == c, x + 9, x))[m] != base[m] for c in range(n)]; w = np.where(hit)[0]; out.append(int(w[-1] - w[0] + 1))
    return out
R['2'] = seen([3, 3, 2, 3, 3]); N = two_layers(q); R['3'] = [int(sum(p.size for p in l.P)) for l in N.L if len(l.P)]
B = MaxPool(); x = np.zeros((1, 1, 16, 16), np.float32); same = []
for i in range(4, 12):
    for j in range(4, 12): x[:] = 0; x[0, 0, i, j] = 1; a = B.forward(x).copy(); x[:] = 0; x[0, 0, i, j + 1] = 1; b = B.forward(x).copy(); x[:] = 0; x[0, 0, i, j + 2] = 1; c = B.forward(x); same.append([bool((a == b).all()), bool((np.roll(a, 1, 3) == c).all())])
R['5'] = np.mean(same, 0).tolist()
w = np.array([1., 2, -1]); W = np.zeros((3, 5)); [W[p].__setitem__(slice(p, p + 3), w) for p in range(3)]; d = np.array([1., 0, 2]); l = Conv(1, 1, 3, q, 0); l.P = [np.array([[0, 0, 0, *w, 0, 0, 0]]), np.zeros(1)]; x = q.random((1, 1, 3, 5)); l.forward(x); g = l.backward(d.reshape(1, 1, 1, 3)); R['6'] = dict(message=g[0, 0, 1].tolist(), table=(W.T @ d).tolist())
X, y = load(sys.argv[1])[4:]; P = pictures(X)[:2000]; u = y[:2000]; S = np.concatenate([P[:, :, 14:], P[:, :, :14]], 2); N = fetch(two_layers(q), sys.argv[2] + '/plain.npz'); R['8'] = dict(layers=[float((N.says(P) == u).mean()), float((N.says(S) == u).mean())])
def bag(A):
    Z = np.load(sys.argv[2] + '/bag.npz'); A = np.pad(A[:, 0], ((0, 0), (6, 6), (6, 6))); V = np.lib.stride_tricks.sliding_window_view(A, (11, 11), (1, 2)); return np.concatenate([np.maximum((V[i:i + 100].reshape(-1, 121) @ Z['W'].T).reshape(-1, 900, 64).max(1) + Z['b'], 0) @ Z['V'].T + Z['c'] for i in range(0, len(A), 100)]).argmax(1)
R['8']['bag'] = [float((bag(P) == u).mean()), float((bag(S) == u).mean())]; print(R); json.dump(R, open(sys.argv[3], 'w'))
