"""problems.py CHECKS.json OUT.json : the numbers of problems 1, 2, 4, 6, 7 and 8 of the notes"""
import json, sys
import numpy as np
H = json.load(open(sys.argv[1])); q = np.random.default_rng(0); P = {}; P['1'] = dict(p9=.9 ** 100, width=10 ** (1 / 100), low=10 ** (-1 / 100))
s = q.normal(size=2000000); P['2'] = dict(kept=float((np.where(s > 0, s, .1 * s) ** 2).mean()), law=(1 + .01) / 2)
u = np.array([2., 4, 6, 8]); z = (u - u.mean()) / u.std(); P['4'] = dict(mu=u.mean(), tau=u.std(), z=z.tolist(), out=(2 * z + 1).tolist(), again=((10 * u - (10 * u).mean()) / (10 * u).std()).tolist())
def adam(G, eps=1e-8, b=.9, c=.999):
    m = v = 0; S = []
    for t, g in enumerate(G, 1): m = b * m + (1 - b) * g; v = c * v + (1 - c) * g * g; S.append(m / (1 - b ** t) / (np.sqrt(v / (1 - c ** t)) + eps))
    return S
P['6'] = dict(one=adam([1.])[0], big=adam([-100.])[0], tiny=adam([1e-10])[0], steady=adam([3.] * 5))
b, c = .9, .999; bound = (1 - b) / np.sqrt(1 - c) / np.sqrt(1 - b * b / c); worst = 0; g = (b / c) ** np.arange(400)[::-1]; m = ((1 - b) * b ** np.arange(400)[::-1] * g).sum(); v = ((1 - c) * c ** np.arange(400)[::-1] * g * g).sum(); P['7'] = dict(bound=float(bound), reached=float(m / np.sqrt(v)))
P['8'] = {k: [H[k][0], H[k][-1]] for k in ('right', 'wrong', 'sign')}; print(json.dumps(P, indent=1)); json.dump(P, open(sys.argv[2], 'w'))
