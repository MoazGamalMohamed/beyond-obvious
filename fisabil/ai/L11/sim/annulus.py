"""annulus.py OUT.json : problem 8 of the notes. Yes between two circles (1 < |x| < 1.6), no inside and outside. The best of 24 starts, tested with 20000 new points."""
import json, sys
import numpy as np
from net import learn, total, loss
def points(m, seed):
    q = np.random.default_rng(seed); h, k = m // 2, m // 4; r = np.sqrt(np.r_[q.uniform(1, 1.6 ** 2, h), q.uniform(0, .8 ** 2, k), q.uniform(1.8 ** 2, 2.4 ** 2, m - h - k)]); a = q.uniform(0, 2 * np.pi, m); return np.c_[r * np.cos(a), r * np.sin(a)], np.r_[np.ones(h), np.zeros(m - h)]
X, y = points(160, 1); Xt, yt = points(20000, 2); R = {}
for n in (3, 4, 6, 8, 12):
    th, _ = learn(X, y, n, 24, 1500, .3, 40 + n); L = loss(th, X, y, n); acc = ((total(th, Xt, n) > 0) == (yt > 0)).mean(1); R[n] = dict(best=float(acc[L.argmin()]), train=float(((total(th, X, n) > 0) == (y > 0)).mean(1)[L.argmin()]), good=int((acc > .95).sum())); print(n, R[n], flush=True)
json.dump(R, open(sys.argv[1], 'w'))
