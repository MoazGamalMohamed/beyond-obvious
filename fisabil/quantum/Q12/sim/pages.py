# pages.py RESULTS OUT.json: the numbers that the pages of the film draw: the results of the three programs, and photographs of the six atoms (random draws from the state that twins.py solves)
import json, sys
import numpy as np
R, out = sys.argv[1:3]; S, B, W = (json.load(open(f'{R}/{n}.json')) for n in ('recipes', 'bath', 'twins')); r = lambda v, k=4: [round(float(x), k) for x in v]
size = lambda L: r([np.hypot(v[0], v[1]) for v in L]); basis = lambda N, L: [(N,)] if L == 1 else [(k, *q) for k in range(N, -1, -1) for q in basis(N - k, L - 1)]
C = basis(6, 6); ix = {b: i for i, b in enumerate(C)}; J, U = 1., 1 / .64; H = np.diag([U / 2 * sum(n * (n - 1) for n in b) for b in C])
for i, b in enumerate(C):
    for p in range(5):
        for a, c in ((p, p + 1), (p + 1, p)):
            if b[a]: n = list(b); n[a] -= 1; n[c] += 1; H[ix[tuple(n)], i] -= J * np.sqrt(b[a] * (b[c] + 1))
E, V = np.linalg.eigh(H); p = np.zeros(len(C)); n = 40
for t in np.linspace(7, 60, n): p += abs(V @ (np.exp(-1j * E * t) * V[ix[(1,) * 6]])) ** 2 / n
site = [sum(q for q, b in zip(p, C) if b[2] == k) for k in range(4)]; assert np.allclose(site, W['site'][:4], atol=.02), site        # the same state as in twins.py
shots = [list(C[i]) for i in np.random.default_rng(5).choice(len(C), 24, p=p / p.sum())]
json.dump({'src': {k: r([v[a] for a in 'xyz']) for k, v in S['sources'].items()}, 'twins': [[r_[0], round(1 - 2 * r_[1], 4)] for r_ in S['twins']], 'bt': r(B['t']), 'one': size(B['one']), 'many': size(B['many']), 'spins': [[n, round(v, 3)] for n, v in B['n']],
           't': r(W['t']), 'S2': {k: r(v, 3) for k, v in W['S2'].items()}, 'site': r(W['site']), 'hot': r(W['hot']), 'size': r(W['size'], 3), 'shots': shots}, open(out, 'w'))
print(np.round(site, 3), shots[:6])
