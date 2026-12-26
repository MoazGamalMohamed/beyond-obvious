"""luck.py OUT.json : a thousand students guess ten tosses of a coin. The best of them, and the same student on the next ten."""
import json, sys
import numpy as np
from math import comb
rng = np.random.default_rng(1); M, n, best, after, ten = 1000, 10, [], [], 0
for _ in range(4000):
    c = rng.integers(0, 2, 2 * n); G = rng.integers(0, 2, (M, 2 * n)); r = (G == c); s = r[:, :n].sum(1); k = s.argmax(); best.append(int(s[k])); after.append(int(r[k, n:].sum()))
R = dict(best=float(np.mean(best)), all10=float(np.mean(np.array(best) == 10)), all10_exact=1 - (1 - 2. ** -n) ** M, nine=float(np.mean(np.array(best) >= 9)), after=float(np.mean(after)), hist=np.bincount(best, minlength=11).tolist())
c = rng.integers(0, 2, 20); G = rng.integers(0, 2, (M, 20)); r = G == c; s = r[:, :10].sum(1); R['one'] = dict(hist=np.bincount(s, minlength=11).tolist(), expected=[M * comb(10, k) / 1024 for k in range(11)], best=int(s.max()), after=int(r[s.argmax(), 10:].sum()))
print(R); json.dump(R, open(sys.argv[1], 'w'))
