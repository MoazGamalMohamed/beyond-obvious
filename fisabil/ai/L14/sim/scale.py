"""scale.py OUT.json : with batch normalization the loss does not depend on the length of the weight vectors: w . gradient = 0, the gradient at 5 w is a fifth of the gradient at w, and plain descent can only make the weight vectors longer; a rectifier after batch normalization is active for some picture of the batch"""
import json, sys
import numpy as np
from deep import Net
q = np.random.default_rng(5); X, y = q.normal(size=(20, 50)), q.integers(0, 10, 50); N = Net([20, 30, 30, 10], 2, level=True, dtype=np.float64); L, G = N.slopes(X, y); w, g = N.W[1].copy(), G[1].copy(); R = {}
R['turn'] = float(abs((w * g).sum(1)).max() / np.sqrt((w ** 2).sum(1) * (g ** 2).sum(1)).max()); N.W[1] = 5 * w; L5, G5 = N.slopes(X, y); R['loss'] = [L, L5]; R['fifth'] = [float((g * G5[1]).sum() / (g * g).sum()), .2]
N.W[1] = w - .5 * g; R['length'] = [float((N.W[1] ** 2).sum()), float((w ** 2).sum() + .25 * (g ** 2).sum()), float((w ** 2).sum())]; N.W[1] = w.copy()
asleep = 0
for k in range(200):
    N = Net([20, 128, 10], k, gain=float(np.exp(q.normal())), level=True, dtype=np.float64); N.W[0] += q.normal(size=(128, 1)); N.forward(X + 3 * q.normal(size=(20, 1)), True); asleep += int((N.memo[0][0].max(1) <= 0).sum())
R['asleep'] = [asleep, 200 * 128]; print(json.dumps(R)); json.dump(R, open(sys.argv[1], 'w'))
