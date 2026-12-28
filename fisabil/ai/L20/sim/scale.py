"""scale.py OUT.json : why divide by sqrt(d)? A query and n = 10 keys, all of d numbers drawn at random (mean 0, standard deviation 1), 4000 times for each d.
spread : standard deviation of the score q.k                       top : mean of the largest weight of softmax(score)
slope  : derivative of the weights, mean of sum_ij |da_i/ds_j|, taken by moving every score by a little (not from the formula). The same with the score divided by sqrt(d)."""
import json, sys
import numpy as np
g = np.random.default_rng(0); n, M = 10, 4000; R = dict(n=n, d=[], raw=[], div=[]); soft = lambda s: (e := np.exp(s - s.max(-1, keepdims=True))) / e.sum(-1, keepdims=True)


def ask(s):
    a = soft(s); t = 0.
    for j in range(n): u = s.copy(); u[:, j] += 1e-4; w = s.copy(); w[:, j] -= 1e-4; t += np.abs(soft(u) - soft(w)).sum(1) / 2e-4
    return dict(spread=float(s.std()), top=float(a.max(1).mean()), slope=float(t.mean()))


for d in [2 ** i for i in range(0, 11)]:
    s = np.concatenate([np.einsum('md,mnd->mn', g.standard_normal((500, d)), g.standard_normal((500, n, d))) for _ in range(M // 500)]); R['d'].append(d); R['raw'].append(ask(s)); R['div'].append(ask(s / d ** .5)); print(d, R['raw'][-1], R['div'][-1])
json.dump(R, open(sys.argv[1], 'w'))
