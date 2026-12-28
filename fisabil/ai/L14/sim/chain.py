"""chain.py OUT.json : the mean square of the outputs through 30 layers of rectifiers, forward and backward, for three standard deviations of the first weights; against the law gain^(2 l); and the half that explains the 2 in sigma^2 = 2/n"""
import json, sys
import numpy as np
q = np.random.default_rng(0); R = {}; n, K = 200, 30; s = q.normal(size=10 ** 6); R['half'] = float((np.maximum(s, 0) ** 2).mean() / (s ** 2).mean()); R['chain'] = {}
for gain in (.8, 1., 1.25):
    F, G = np.zeros((100, K + 1)), np.zeros((100, K + 1))
    for r in range(100):
        h = q.normal(size=n); F[r, 0] = (h ** 2).mean(); gates, Ws = [], []
        for l in range(K): W = q.normal(size=(n, n)) * gain * np.sqrt(2 / n); u = W @ h; h = np.maximum(u, 0); F[r, l + 1] = (h ** 2).mean(); gates.append(u > 0); Ws.append(W)
        d = q.normal(size=n); G[r, K] = (d ** 2).mean()
        for l in range(K - 1, -1, -1): d = Ws[l].T @ (d * gates[l]); G[r, l] = (d ** 2).mean()
    R['chain'][gain] = dict(forward=(F / F[:, :1]).mean(0).tolist(), median=np.median(F / F[:, :1], 0).tolist(), backward=(G / G[:, K:]).mean(0).tolist()); print(gain, 'forward', R['chain'][gain]['forward'][-1], 'backward', R['chain'][gain]['backward'][0], 'law', gain ** (2 * K))
print(R['half']); json.dump(R, open(sys.argv[1], 'w'))
