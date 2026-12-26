"""forever.py OUT.json : the theorem applied to the squares of leftright.py. A square covers 16 to 49 points, all in one half. Unit arrow u: +1/20 on the right half, -1/20 on the left, 0 for the constant.
Then y u.x = (points covered)/20 >= 16/20 = g and |x|^2 <= 49 + 1 = R^2, so the neuron makes at most (R/g)^2 = 78 mistakes, however many squares it is shown. Here it is shown 200 000 in each of 20 runs."""
import json, sys, numpy as np
from leftright import N
n = 20000 if 'quick' in sys.argv else 200000; T = []
for k in range(20):
    r = np.random.default_rng(k); y = r.choice([-1, 1], n); s = r.integers(4, 8, n); a = (r.random(n) * (N // 2 - s + 1)).astype(int) + np.where(y > 0, N // 2, 0); t = (r.random(n) * (N - s + 1)).astype(int); w = np.zeros((N, N), int); b = 0; M = []; i = 0
    C = np.zeros((N + 1, N + 1), int)
    while i < n:                                                          # jump to the next wrong answer: sums over squares from the table of partial sums C
        C[1:, 1:] = w.cumsum(0).cumsum(1); e = slice(i, n); S = C[t[e] + s[e], a[e] + s[e]] - C[t[e], a[e] + s[e]] - C[t[e] + s[e], a[e]] + C[t[e], a[e]] + b; bad = np.flatnonzero(np.where(S > 0, 1, -1) != y[e])
        if not len(bad): break
        i += bad[0]; w[t[i]:t[i] + s[i], a[i]:a[i] + s[i]] += y[i]; b += int(y[i]); M.append(int(i + 1)); i += 1
    T.append(M)
c = [len(m) for m in T]; print('bound', round(50 / .8 ** 2, 1), '| mistakes in', n, 'squares, 20 runs: smallest', min(c), 'mean', np.mean(c), 'largest', max(c), '| last mistake at square', sorted(m[-1] for m in T)); json.dump(dict(bound=50 / .8 ** 2, mistakes=T), open(sys.argv[1], 'w'))
