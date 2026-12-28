"""check.py OUT.json : every number of problem video 15 (Lectures 31 and 32), made by programs that do not use the formula of the solution.
Needs NumPy only; under a minute."""
import json, math, sys
import numpy as np
rng = np.random.default_rng(15); R = {}
# 1  the score function of two pictures, +1 and -1: draw a picture, add noise, keep the samples that land near x, and take the mean of their pictures; the score from the slope of the log of the counted density
def two(x, s2, n=40_000_000, h=.05):
    s = math.sqrt(s2); m = 0; tot = 0; lo = hi = 0
    for _ in range(n // 4_000_000):
        x0 = rng.integers(0, 2, 4_000_000) * 2. - 1; y = x0 + s * rng.standard_normal(4_000_000); near = np.abs(y - x) < .02; m += x0[near].sum(); tot += near.sum()
        lo += (np.abs(y - (x - h)) < h).sum(); hi += (np.abs(y - (x + h)) < h).sum()
    return dict(estimate=float(m / tot), score_counted=float(math.log(hi / lo) / (2 * h)))
R['score'] = {str(s2): two(.5, s2) for s2 in (.5, 2.)}
# 2  guidance on a line: p(x) normal with mean 0 and variance 4, p(x|c) normal with mean 2 and variance 1; walk with the drift (1 + w) score(x|c) - w score(x) and kicks (Langevin), then measure
def walk(w, n=200_000, steps=1500, b=.01):
    x = rng.standard_normal(n)
    d = lambda f, x, h=1e-4: (f(x + h) - f(x - h)) / (2 * h); lp = lambda x: -x ** 2 / 8; lc = lambda x: -(x - 2) ** 2 / 2
    for _ in range(steps): x = x + b * ((1 + w) * d(lc, x) - w * d(lp, x)) + math.sqrt(2 * b) * rng.standard_normal(n)
    return dict(mean=float(x.mean()), var=float(x.var()))
R['guide'] = {str(w): walk(w) for w in (0, 2)}
# 3  copying: three training pictures at squared distances 100, 104, 110; only the differences count, so points on a line at 0, 2, -sqrt(10) from our place; draw a picture and noise, keep what lands at our place, count its origin
def origin(s, times=(1, 1, 1), n=60_000_000):
    P = np.array([0., 2., -math.sqrt(10)]); t = np.array(times) / sum(times); C = np.zeros(3)
    for _ in range(n // 6_000_000): k = np.searchsorted(np.cumsum(t), rng.random(6_000_000)); C += np.bincount(k[np.abs(P[k] + s * rng.standard_normal(6_000_000)) < .02], minlength=3)[:3]
    return (C / C.sum()).tolist()
R['copy'] = dict(s5=origin(5), s1=origin(1), s1_eight=origin(1, (1, 8, 1)), s05=origin(.5))
# 4  the bits of a weight: a million groups of 64 weights drawn uniformly in their range, rounded to 2^b levels
W = rng.random((40_000, 64)); lo, hi = W.min(1, keepdims=True), W.max(1, keepdims=True)
mse = lambda b: float(((lo + np.round((W - lo) / (hi - lo) * (2 ** b - 1)) * (hi - lo) / (2 ** b - 1) - W) ** 2).mean())
R['bits'] = dict(mse={b: mse(b) for b in (2, 3, 4, 5, 8)}, ratio_2_4=mse(2) / mse(4))
N, BW, PJ, BAT = 3e9, 50e9, 640e-12 / 32, 15 * 3600
R['phone'] = {b: dict(bytes=N * b / 8, t=N * b / 8 / BW, per_s=1 / (N * b / 8 / BW), joule=N * b * PJ, tokens=BAT / (N * b * PJ)) for b in (32, 4, 2)}
# 5  (problem 6 of the video) the draft: big model p, small model q over three letters; the rule played letter by letter
p, q = np.array([.5, .3, .2]), np.array([.7, .2, .1]); cp, cq = np.cumsum(p), np.cumsum(q); rest = np.maximum(p - q, 0); cr = np.cumsum(rest / rest.sum())
def play(g, n=1_000_000):
    d = np.minimum(np.searchsorted(cq, rng.random((n, g))), 2); ok = rng.random((n, g)) < np.minimum(1, p[d] / q[d]); run = np.cumprod(ok, 1).sum(1)
    first = np.where(ok[:, 0], d[:, 0], np.minimum(np.searchsorted(cr, rng.random(n)), 2)); return float(ok.mean()), float((run + 1).mean()), np.bincount(first, minlength=3) / n
a, m4, f = play(4); R['draft'] = dict(alpha=a, letters4=m4, first=f.tolist(), speed={g: play(g, 400_000)[1] / (1 + .1 * g) for g in range(1, 13)})
# 6  (problem 5 of the video) eight experts: pairs of letters sent to the experts by their shares, and how often the two letters of a pair meet in one expert
F = np.array([1 / 2, 1 / 4, 1 / 8, 1 / 16, 1 / 16, 0, 0, 0]); c = np.cumsum(F); n = 4_000_000; e1, e2 = np.searchsorted(c, rng.random(n)), np.searchsorted(c, rng.random(n)); same = float((e1 == e2).mean())
R['experts'] = dict(same=same, effective=1 / same, penalty=8 * same, equal=float((rng.integers(0, 8, n) == rng.integers(0, 8, n)).mean()))
json.dump(R, open(sys.argv[1] if len(sys.argv) > 1 else 'check.json', 'w'), indent=1, default=float); print(json.dumps(R, default=float))
