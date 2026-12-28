"""wall.py OUT.json : Lecture 30, part 3. How much can one vector carry? Checked with vectors drawn at random, without any text.
A fact is a vector of length 1 in d dimensions, drawn at random. The vector of a page with m facts is the direction of their sum. The question is one of the facts.
  the right page answers with about  1/sqrt(m)      (its other facts share the vector)
  a wrong page answers with a number of mean 0 and spread 1/sqrt(d); the loudest of N wrong pages reaches about sqrt(2 ln N / d)
  so the right page is heard as long as      m < m* = d / (2 ln N).
Exact chance: the mean of F(s)^N over the answers s of the right page; F(s) = the chance that a vector drawn at random answers less than s, 1 - I_{1-s^2}((d-1)/2, 1/2) / 2 for s > 0
(the share of the sphere outside a cap; I = regularized incomplete beta function)."""
import json, sys, math, numpy as np
from scipy.special import betainc
G = np.random.default_rng(3); d, NS, MS = 100, (100, 1000, 10000, 100000), (1, 2, 3, 4, 5, 6, 8, 11, 16, 23, 32, 45, 64)
unit = lambda A: A / np.linalg.norm(A, axis=-1, keepdims=True); F = lambda s: np.where(s > 0, 1 - betainc((d - 1) / 2, .5, 1 - s * s) / 2, betainc((d - 1) / 2, .5, 1 - s * s) / 2)
def right(q, m, Q): return unit(q + (unit(G.normal(size=(Q, m - 1, d))).sum(1) if m > 1 else 0))
def theory(N, m, Q=4000): q = unit(G.normal(size=(Q, d))); return float((F((q * right(q, m, Q)).sum(1).clip(-1, 1)) ** N).mean())
out = dict(d=d, m=MS, runs={}, theory={}, star={}, loudest=[])
for N in NS:
    P = unit(G.normal(size=(N, d))).astype(np.float32); Q = 2000; q = unit(G.normal(size=(Q, d))); top = np.concatenate([(q[a:a + 250].astype(np.float32) @ P.T).max(1) for a in range(0, Q, 250)])       # the loudest wrong page for every question
    out['runs'][N] = [float(((q * right(q, m, Q)).sum(1) > top).mean()) for m in MS]; out['theory'][N] = [theory(N, m) for m in MS]; out['star'][N] = d / 2 / math.log(N); out['loudest'].append((N, float(top.mean()), math.sqrt(2 * math.log(N) / d)))
    print(N, 'm* = %.1f' % out['star'][N], 'loudest %.3f, rule %.3f' % out['loudest'][-1][1:], ' '.join('%d:%.2f/%.2f' % (m, a, b) for m, a, b in zip(MS, out['runs'][N], out['theory'][N])), flush=True)
json.dump(out, open(sys.argv[1], 'w'))
