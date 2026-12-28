"""check.py OUT.json : every number of problem video 14 (Lectures 29 and 30), made by programs that do not use the formula of the solution.
Needs NumPy only; about one minute."""
import json, math, sys
import numpy as np
rng = np.random.default_rng(14); R = {}
# 1  the chain of steps: the cups game itself. k swaps of five cups; at each step the written place is wrong with probability eps (one of the other four cups)
def cups(eps, k, n):
    true = rng.integers(0, 5, n); said = true.copy(); clean = np.ones(n, bool)
    for _ in range(k):
        a = rng.integers(0, 5, n); b = (a + rng.integers(1, 5, n)) % 5
        swap = lambda s: np.where(s == a, b, np.where(s == b, a, s))
        true, said = swap(true), swap(said); miss = rng.random(n) < eps
        said = np.where(miss, (said + rng.integers(1, 5, n)) % 5, said); clean &= ~miss
    return dict(all_right=float(clean.mean()), last_right=float((said == true).mean()))
R['chain'] = cups(.02, 30, 1_000_000); R['chain_small'] = cups(.00355, 30, 1_000_000)
R['chain_by_k'] = {k: cups(.02, k, 300_000) for k in (1, 5, 10, 20, 40, 60, 100, 150)}
# 2  the vote: n attempts, the right answer with probability p, one rival with probability s, the rest scattered over answers that never repeat; a tie is broken by a coin
def vote(p, s, n, games=200_000):
    c = rng.multinomial(n, [p, s, 1 - p - s], size=games); return float(((c[:, 0] > c[:, 1]) + .5 * (c[:, 0] == c[:, 1])).mean())
def need(p, s, goal=.99):
    lo, hi = 1, 2000
    while hi - lo > 1:
        m = (lo + hi) // 2; lo, hi = (lo, m) if vote(p, s, m) >= goal else (m, hi)
    return hi
R['vote'] = dict(need_03=need(.4, .3), need_02=need(.4, .2), at_373=vote(.4, .3, 373), at_76=vote(.4, .2, 76), wrong_first=vote(.3, .4, 373))
R['vote_curve'] = {str(s): {n: vote(.4, s, n, 100_000) for n in (1, 11, 31, 76, 151, 251, 373)} for s in (.3, .2)}; R['vote_curve']['bad'] = {n: vote(.3, .4, n, 100_000) for n in (1, 11, 31, 76, 151, 251, 373)}
# 3  the baseline: two answers with rewards 11 and 10, the first with probability 0.8 = sigmoid(z); the gradient of ln pi by finite differences, a million draws
z = math.log(4.); p = lambda z: 1 / (1 + math.exp(-z)); h = 1e-5
score = np.array([(math.log(p(z + h)) - math.log(p(z - h))) / (2 * h), (math.log(1 - p(z + h)) - math.log(1 - p(z - h))) / (2 * h)]); r = np.array([11., 10.])
pick = (rng.random(1_000_000) >= .8).astype(int); g = lambda b: (r[pick] - b) * score[pick]
J = lambda z: 11 * p(z) + 10 * (1 - p(z)); R['baseline'] = dict(score=score.tolist(), true_gradient=(J(z + h) - J(z - h)) / (2 * h), by_b={str(b): dict(mean=float(g(b).mean()), std=float(g(b).std())) for b in (0., 10.8, 10.2)})
B = np.linspace(9.5, 11.5, 201); R['baseline']['b_best'] = float(B[int(np.argmin([g(b)[:200_000].std() for b in B]))])
# 4  the words of a question: a library of 250000 pages, three words put on pages at random; how many other pages carry all of them, and how often there is none
N = 250_000; f3 = 88 / N
def pages(f2, games=4000):                                                       # pages with the rare word first, then the other two words on them
    a = rng.binomial(N - 1, f3, games); return rng.binomial(rng.binomial(a, f2), 1 / 50)
two = [int(((rng.random(N) < 1 / 15) & (rng.random(N) < 1 / 50)).sum()) for _ in range(40)]
R['words'] = dict(two_words=float(np.mean(two)), three=dict(mean=float((c := pages(1 / 15, 400_000)).mean()), alone=float((c == 0).mean())), linked=dict(mean=float((c := pages(1 / 2, 400_000)).mean()), alone=float((c == 0).mean())))
# 5  the capacity of one vector: d = 1024, a million other pages: random unit vectors; the page is the sum of m random facts, scaled to length one; the question is one of its facts
d, Q = 1024, 48; q = rng.standard_normal((Q, d), dtype=np.float32); q /= np.linalg.norm(q, axis=1, keepdims=True); top = {10_000: None, 1_000_000: None}; best = np.full(Q, -1., np.float32)
for i in range(100):
    X = rng.standard_normal((10_000, d), dtype=np.float32); X /= np.linalg.norm(X, axis=1, keepdims=True); best = np.maximum(best, (X @ q.T).max(0))
    if (i + 1) * 10_000 in top: top[(i + 1) * 10_000] = best.copy()
def found(m, best, tries=8):
    ok = 0
    for _ in range(tries):
        for j in range(Q): v = q[j] + (rng.standard_normal((m - 1, d)) / math.sqrt(d)).sum(0); ok += v @ q[j] / np.linalg.norm(v) > best[j]
    return ok / (tries * Q)
R['vector'] = {str(n): dict(noise_max=float(b.mean()), found={m: found(m, b) for m in (10, 20, 30, 37, 45, 55, 75, 110)}) for n, b in top.items()}
# 6  when to ask: 12 months; the model gives p to one month and shares the rest among 11; the surprise it expects, drawn; then a library that is wrong with probability r
def surprise(p, n=2_000_000): return float(np.where(rng.random(n) < p, -math.log(p), -math.log((1 - p) / 11)).mean())
P = np.round(np.arange(.5, .99, .005), 3); S = np.array([surprise(x, 1_000_000) for x in P]); R['ask'] = dict(S={str(x): surprise(x) for x in (.5, .795, .9)}, p_stop=float(np.interp(-1, -S, P)))
def info(r, n=2_000_000):                                                         # a person never seen: true month uniform, the page shows it or one of the other 11; mutual information from the counts
    t = rng.integers(0, 12, n); s = np.where(rng.random(n) < r, (t + rng.integers(1, 12, n)) % 12, t); C = np.histogram2d(t, s, bins=12)[0] / n
    return float((C[C > 0] * np.log(C[C > 0] / np.outer(C.sum(1), C.sum(0))[C > 0])).sum())
rr = np.round(np.arange(0, .61, .05), 2); I = np.array([info(x, 400_000) for x in rr]); R['ask'].update(info=dict(zip(map(str, rr), I.tolist())), r_stop=float(np.interp(-1, -I, rr)))
json.dump(R, open(sys.argv[1] if len(sys.argv) > 1 else 'check.json', 'w'), indent=1, default=float)
print(json.dumps(R, default=float))
