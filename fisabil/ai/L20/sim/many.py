"""many.py OUT.json : how many things can be found again? n keys of d signs +1 or -1 by lot; the question is the first key with a tenth of its signs turned round.
bag    : the memory is one table J = sum k k^T / d (Hopfield 1982), and the answer is sign(J q) after one step; error = part of the signs that are wrong
search : all keys are kept, a = softmax(q.k), and the answer is sign(sum a k)
wrong  : part of 300 trials in which the answer is not the key, sign for sign. half: the n at which half of the answers are wrong (between the points, on a logarithmic line)
rule   : ln 2 / P(q.k >= right score) for a key by lot, the n at which another key as near as the right one is as likely as not (exact binomial sum)"""
import json, sys, time
from math import comb, log
import numpy as np
g = np.random.default_rng(0); R = {}; t0 = time.time()


def trial(d, n, m):
    bad = [0, 0]; f = round(d / 10)
    for _ in range(m):
        k = g.integers(0, 2, (n, d), dtype=np.int8) * 2 - 1; q = k[0].copy(); q[g.permutation(d)[:f]] *= -1; s = (k.astype(np.int16) @ q.astype(np.int16)).astype(np.float64)
        x = s @ k; bad[0] += bool((np.where(x == 0, q, np.sign(x)) != k[0]).any()); a = np.exp(s - s.max()); x = a @ k; bad[1] += bool((np.sign(x) != k[0]).any())
    return bad[0] / m, bad[1] / m


for d in (10, 20, 30, 40, 50, 60):
    r = []
    for e in range(1, 19):
        n = 2 ** e
        if n * d > 9e6: break
        m = 300 if n < 5000 else 60; b, s = trial(d, n, m); r.append([n, b, s])
        if s > .9 and b > .9: break
    R[d] = r; half = [next((float(np.exp(np.log(r[i - 1][0]) + (np.log(r[i][0] / r[i - 1][0])) * (.5 - r[i - 1][c]) / (r[i][c] - r[i - 1][c]))) for i in range(1, len(r)) if r[i][c] >= .5), None) for c in (1, 2)]; print(d, half, r[-1], round(time.time() - t0), flush=True); R['half%d' % d] = half; f = round(d / 10); R['rule%d' % d] = log(2) * 2 ** d / sum(comb(d, j) for j in range(f + 1))
json.dump(R, open(sys.argv[1], 'w'))
