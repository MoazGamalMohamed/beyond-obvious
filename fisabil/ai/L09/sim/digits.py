"""digits.py DATADIR OUT.json : ten neurons with one softmax on MADBase, trained by mini-batches with loss -log p of the true digit; then the question: when it says 70 percent, is it right 70 times of 100?"""
import json, sys
import numpy as np
tr, te = [np.load(f'{sys.argv[1]}/{n}.npz') for n in ('train', 'test')]; f = lambda t: (np.c_[t['X'].reshape(-1, 784) / np.float32(255), np.ones(len(t['y']), np.float32)].astype(np.float32), t['y'].astype(int)); X, y = f(tr); Z, t = f(te); rng = np.random.default_rng(0); R = {}
def soft(S): S = S - S.max(1, keepdims=True); E = np.exp(S); return E / E.sum(1, keepdims=True)
def J(W, X, y): return float(-np.log(soft(X @ W)[np.arange(len(y)), y] + 1e-30).mean())
W = np.zeros((785, 10), np.float32); I = np.eye(10, dtype=np.float32); R['start'] = J(W, Z, t); eta = .1; B = 100; H = []
# the slope (p - y) x against differences
i = rng.integers(0, len(y), 50); V = rng.normal(0, .01, W.shape); G = X[i].T.astype(float) @ (soft(X[i] @ V) - I[y[i]]) / 50; worst = 0
for _ in range(30): a, b = rng.integers(0, 785), rng.integers(0, 10); d = np.zeros_like(V); d[a, b] = 1e-5; worst = max(worst, abs((J(V + d, X[i].astype(float), y[i]) - J(V - d, X[i].astype(float), y[i])) / 2e-5 - G[a, b]))
R['slope_check'] = float(worst)
for ep in range(20):
    o = rng.permutation(len(y))
    for a in range(0, len(y), B): j = o[a:a + B]; W -= eta * X[j].T @ (soft(X[j] @ W) - I[y[j]]) / B
    P = soft(Z @ W); H.append([ep + 1, J(W, X[:10000], y[:10000]), J(W, Z, t), float((P.argmax(1) == t).mean())])
    if ep in (0, 4, 9, 19): print(H[-1], flush=True)
R['learn'] = H; c = P.max(1); ok = P.argmax(1) == t; R['cal'] = []
for a, b in zip((0, .5, .6, .7, .8, .9, .95, .99), (.5, .6, .7, .8, .9, .95, .99, 1.01)): k = (c >= a) & (c < b); R['cal'].append([a, min(b, 1), int(k.sum()), float(c[k].mean()), float(ok[k].mean())])
R['sure'] = dict(n=int((c > .99).sum()), right=float(ok[c > .99].mean())); R['unsure'] = dict(n=int((c < .6).sum()), right=float(ok[c < .6].mean()))
u = np.argsort(c)[:12]; R['doubt'] = [dict(i=int(k), y=int(t[k]), P=np.round(P[k], 3).tolist()) for k in u]; v = np.where(~ok)[0]; v = v[np.argsort(-c[v])][:8]; R['surely_wrong'] = [dict(i=int(k), y=int(t[k]), P=np.round(P[k], 3).tolist()) for k in v]
k = np.where(ok & (c > .999))[0]; R['sure_ones'] = [dict(i=int(a), y=int(t[a]), P=np.round(P[a], 4).tolist()) for a in [k[t[k] == d][3] for d in range(10)]]
# something that is no digit: noise, and a letter drawn as a cross
no = rng.random((2000, 784)); Q = soft(np.c_[no, np.ones(2000)] @ W).max(1); R['noise'] = dict(mean=float(Q.mean()), share90=float((Q > .9).mean()))
np.save(sys.argv[2].replace('.json', '_W.npy'), W); json.dump(R, open(sys.argv[2], 'w')); print(json.dumps({k: v for k, v in R.items() if k not in ('learn', 'sure_ones')}))
