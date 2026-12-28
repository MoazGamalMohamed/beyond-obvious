"""problems.py OUT.json: the numbers of the solved problems of Lecture 24, each one computed from its definition.
   1 the first loss of GPT-2; 2 H0 and H1 of a two-symbol chain (exact, and counted on a long simulated text); 3 the share of the text that is never used
   (formula and a simulation that draws the samples the way train.py does); 5 the learning-rate schedule of train.py; 6 the cost of GPT-3; 7 counting models on their own training text."""
import json, math, sys
from collections import Counter
import numpy as np
H = lambda p: -sum(q * math.log2(q) for q in p if q > 0); o = {}
o['p1'] = dict(bits=math.log2(50257), nats=math.log(50257), extra_bits=0.1 / (2 * math.log(2)))
# 2: after a always b; after b, a or b with one half each
pa = 1 / 3; o['p2'] = dict(H0=H([pa, 1 - pa]), H1=pa * 0 + (1 - pa) * 1)
r = np.random.default_rng(0); x = [0]
for _ in range(10 ** 6): x.append(1 if x[-1] == 0 else int(r.integers(2)))
x = np.array(x); f0 = np.bincount(x) / len(x); pairs = Counter(zip(x[:-1], x[1:])); n1 = Counter(x[:-1])
o['p2']['counted'] = dict(H0=H(f0), H1=sum(c / (len(x) - 1) * -math.log2(c / n1[a]) for (a, b), c in pairs.items()))
# 3: samples of T+1 symbols at random starts, every symbol after the first is predicted
T, B, M = 128, 32, 16000; N = 222_316_693 - 3_000_000; lam = M * B * T / (N - T - 1); lam_little = 8000 * B * T / (1_000_000 - T - 1)
starts = np.sort(r.integers(0, N - T - 1, M * B)); j = r.integers(T + 1, N - T - 1, 200_000)
asked = np.searchsorted(starts, j - 1, side='right') - np.searchsorted(starts, j - T - 1, side='right')   # starts i with i+1 <= j <= i+T
o['p3'] = dict(lam=lam, never=math.exp(-lam), lam_little=lam_little, never_little=math.exp(-lam_little), simulated_never=float(np.mean(asked == 0)), simulated_mean=float(asked.mean()))
# 5: the schedule of train.py, in units of the largest rate
eta = lambda m: min(1, (m + 1) / 300) * (.1 + .9 * .5 * (1 + math.cos(math.pi * min(m, M) / M)))
o['p5'] = {str(m): eta(m) for m in (0, 299, 8000, 16000)}; o['p5']['mean'] = float(np.mean([eta(m) for m in range(M)]))
o['p6'] = dict(C=6 * 1.75e11 * 3e11, paper=3.14e23)
# 7: counting models with a context of k symbols, tested on the text they were counted on
def table(s, k):
    les = [(s[t - k:t], s[t]) for t in range(k, len(s))]; n = Counter(les); nc = Counter(c for c, _ in les)
    return sum(-math.log2(n[l] / nc[l[0]]) for l in les) / len(les), len(les)
o['p7'] = {str(k): table('ابابابب', k) for k in (1, 5)}
json.dump(o, open(sys.argv[1], 'w'), indent=1); print(json.dumps(o, indent=1))
