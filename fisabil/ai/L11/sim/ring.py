"""ring.py OUT.json : yes inside a circle, no outside. How many neurons fence it? Every network learns by the definition of the slope; the best of 24 starts is kept and tested with 20000 new points."""
import json, sys, time
import numpy as np
from net import learn, total, loss
def points(m, seed): q = np.random.default_rng(seed); r = np.sqrt(np.r_[q.uniform(0, .9 ** 2, m // 2), q.uniform(1.25 ** 2, 2 ** 2, m - m // 2)]); a = q.uniform(0, 2 * np.pi, m); return np.c_[r * np.cos(a), r * np.sin(a)], np.r_[np.ones(m // 2), np.zeros(m - m // 2)]
X, y = points(120, 1); Xt, yt = points(20000, 2); R = dict(X=X.round(3).tolist(), y=y.tolist(), nets={}); t0 = time.time()
for n in (1, 2, 3, 4, 8):
    th, _ = learn(X, y, n, 24, 900, .5, 10 + n); L = loss(th, X, y, n); i = int(L.argmin()); e = lambda A, b: float(((total(th[i], A, n) > 0) == (b > 0)).mean()); R['nets'][n] = dict(th=th[i].round(3).tolist(), train=e(X, y), test=e(Xt, yt), parameters=4 * n + 1, share=float((((total(th, X, n) > 0) == (y > 0)).mean(1) > .99).mean())); print(n, {k: v for k, v in R['nets'][n].items() if k != 'th'}, '%.0f s' % (time.time() - t0), flush=True)
json.dump(R, open(sys.argv[1], 'w'))
