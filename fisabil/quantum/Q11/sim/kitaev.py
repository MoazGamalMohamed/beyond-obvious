"""kitaev.py: from a rough list of words to any precision: a small turn is written as two turns forward and the same two backward.
Checks: (1) the turn that is left after "x forward, y forward, x back, y back" by the angle d; (2) what an error of the two turns does to it; (3) the whole construction, level after level: error and number of T gates."""
import json, sys, time
import numpy as np
from words import H, S, T, mul, inv, turn, angle, levels, tree, random_turns
t0 = time.time(); rng = np.random.default_rng(3); R = {}; one = np.array([1., 0, 0, 0]); xyz = np.eye(3)
com = lambda a, b: mul(a, mul(b, mul(inv(a), inv(b))))
R['d'] = [2., 1., .5, .2, .1, .05, .02, .01]; R['left'] = [float(angle(one, com(turn(xyz[0], d), turn(xyz[1], d)))) for d in R['d']]
wrong = lambda g, e: mul(turn((lambda n: n / np.linalg.norm(n))(rng.normal(size=3)), e), g); R['e'] = []
for d in (.2, .1, .05, .02):
    a, b = turn(xyz[0], d), turn(xyz[1], d); w = [float(angle(com(a, b), com(wrong(a, d * d), wrong(b, d * d)))) for _ in range(200)]; R['e'].append([d, d * d, float(np.mean(w))])
L = levels(8); W = np.concatenate(L); NT = np.repeat(np.arange(9), [len(x) for x in L]); tr = tree(W)


def rough(u): i = tr.query(u)[1] % len(W); return W[i], NT[i]


def split(u):
    """v, w with v w v^-1 w^-1 = u, for a small turn u"""
    u = u if u[0] >= 0 else -u; s = np.linalg.norm(u[1:]); n = u[1:] / s; lo, hi = 0., np.pi / 2
    for _ in range(60):
        m = (lo + hi) / 2; k = np.sin(m / 2) ** 2; lo, hi = (m, hi) if 2 * k * np.sqrt(1 - k * k) < s else (lo, m)
    v, w = turn(xyz[0], lo), turn(xyz[1], lo); c = com(v, w); c = c if c[0] >= 0 else -c; m = c[1:] / np.linalg.norm(c[1:]); a = np.cross(m, n)
    g = np.array([1 + m @ n, *a]); g /= np.linalg.norm(g); return mul(g, mul(v, inv(g))), mul(g, mul(w, inv(g)))      # the axis of the commutator is turned onto the axis of u


def approach(u, n):
    if n == 0: return rough(u)
    g, k = approach(u, n - 1); v, w = split(mul(u, inv(g))); v, a = approach(v, n - 1); w, b = approach(w, n - 1); return mul(com(v, w), g), k + 2 * a + 2 * b


U = random_turns(60, rng); R['level'] = []
for n in range(5):
    r = [approach(u, n) for u in U[:60 if n < 4 else 25]]; e = np.array([angle(g, u) for (g, _), u in zip(r, U)]); R['level'].append([n, float(np.exp(np.log(e).mean())), float(np.mean([k for _, k in r]))]); print(R['level'][-1], round(time.time() - t0, 1), flush=True)
print({k: v for k, v in R.items() if k != 'level'}); json.dump(R, open(sys.argv[1], 'w'))
