"""corner.py OUT.json [N] : a touching point on paper and in a room (step 1 of Lecture 23)

Two levels touch where the three numbers d_x, d_y, d_z of their arrow d are zero together.
paper : graphene, a sheet with two momenta, is shaken: every bridge is changed by lot. Near a tip d(q) = V q + delta with V a 3 x 2 table, so the smallest
        length of d is the part of delta that stands on the plane of V. Formula: gap = 2 |delta . n|, n = the unit vector normal to the two columns of V.
room  : the building at J = 1, a crystal with three momenta, is shaken in the same way. V is a 3 x 3 table with an inverse, so the point only walks.
        Formula (first order): k0' = k0 - V^-1 delta.
dice  : matrices drawn by lot. Share of those whose two levels are closer than g: three numbers have to be small, so it falls as g^3 (g^2 when all entries are real).
Everything on the left side of a comparison comes from the levels of the shaken crystal itself (a search over the whole map); the formulas only know the crystal at rest."""
import json, sys
import numpy as np
from math import erf, exp, pi, sqrt
from scipy.optimize import minimize
from model import *

STEPS2 = ((1, 0), (0, 1), (1, -1)); STEPS3 = NEAR


def graphene():
    """honeycomb of Lecture 15: E psi_2 = -h psi_1, h = 1 + exp(i k1) + exp(i k2); the tips lie at k = +-(120, -120) degrees"""
    h = {}; m = np.array([[0, 0], [-1, 0]], complex); add(h, (0, 0), np.array([[0, -1], [-1, 0]], complex)); add(h, (-1, 0), m); add(h, (0, -1), m); return h


def shake(h, steps, rng, size):
    """every bridge of the crystal changes by lot: normal numbers of width size"""
    n = next(iter(h.values())).shape[0]; G = lambda: rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)); c = {}
    x = G(); add(c, (0,) * len(steps[0]), (x + x.conj().T) / 2 * size / sqrt(2))
    for d in steps: add(c, d, G() * size / 2 / sqrt(2))
    return c


def plus(a, b):
    c = dict(a)
    for d, x in b.items(): c[d] = c.get(d, 0) + x
    return c


def least(h, dim, occ, N, tries=6):
    """smallest distance of the two levels over the whole map: a grid, then a search downhill from its lowest places"""
    g = np.arange(N) * 2 * pi / N + .01; K = np.stack(np.meshgrid(*[g] * dim, indexing='ij'), -1).reshape(-1, dim); D = direct(h, K, occ); best = (9., None)
    for i in np.argsort(D)[:tries]:
        r = minimize(lambda k: direct(h, k, occ) ** 2, K[i], method='Nelder-Mead', options=dict(xatol=1e-9, fatol=1e-18, maxiter=2000)); best = min(best, (sqrt(max(r.fun, 0)), r.x.tolist()))
    return best


def arrow(h, c, k, occ):
    """the arrow delta that the change c gives to the two touching levels of h at k, and their slopes V"""
    u = np.linalg.eigh(bloch(h, k))[1][:, occ - 1:occ + 1]; m = u.conj().T @ bloch(c, k) @ u; dim = len(k)
    return np.array([np.trace(x @ m).real / 2 for x in (sx, sy, sz)]), np.array([[np.trace(x @ u.conj().T @ slope(h, k, a) @ u).real / 2 for a in range(dim)] for x in (sx, sy, sz)])


if __name__ == '__main__':
    out, N = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 100; rng = np.random.default_rng(1929); res = {}; h2 = graphene(); h3 = building(1.); tips = [2 * pi / 3 * np.array([1, -1]), 2 * pi / 3 * np.array([-1, 1])]
    K = np.arccos((1 - .25 - 1) / 1.); P0 = [settle(h3, np.array([0, 0, q]) + .03, 2)[0] for q in (K, 2 * pi - K)]; wrap = lambda x: (x + pi) % (2 * pi) - pi
    print('points of the building at rest', np.round(P0, 4).tolist(), 'formula cos K = (J^2 - t1^2 - t2^2) / 2 t1 t2: K =', round(K, 4))
    for size in (.01, .03, .1, .2):
        A = []; B = []; n = N if size == .03 else max(12, N // 4)
        for i in range(n):
            c = shake(h2, STEPS2, rng, size); g = least(plus(h2, c), 2, 1, 48, 4); f = []
            for k in tips: d, V = arrow(h2, c, k, 1); u = np.cross(V[:, 0], V[:, 1]); f.append(2 * abs(d @ u) / np.linalg.norm(u))
            A.append((g[0], min(f)))
        for i in range(n):
            c = shake(h3, STEPS3, rng, size); q = plus(h3, c)
            for j, k in enumerate(P0): d, V = arrow(h3, c, k, 2); f = -np.linalg.solve(V, d); z, left, e = settle(q, k + f, 2); B.append((j, left, *wrap(z - k), *f, int(np.sign(np.linalg.det(cone(q, z, 2)[0])))))
        A = np.array(A); B = np.array(B); w = np.linalg.norm(B[:, 2:5], axis=1); v = np.linalg.norm(B[:, 5:8], axis=1); e = np.linalg.norm(B[:, 2:5] - B[:, 5:8], axis=1)
        print('size %.2f | sheets %d: smallest gap %.5f, mean gap %.4f, formula %.4f, mean miss %.4f | crystals %d: points left %d, largest gap at them %.0e, mean walk %.4f, formula %.4f, mean miss %.4f, signs kept %s'
              % (size, len(A), A[:, 0].min(), A[:, 0].mean(), A[:, 1].mean(), abs(A[:, 0] - A[:, 1]).mean(), n, (B[:, 1] < 1e-9).sum(), B[:, 1].max(), w.mean(), v.mean(), e.mean(), sorted({(int(a), int(b)) for a, b in B[:, [0, 8]]})))
        res[str(size)] = dict(sheets=np.round(A, 6).tolist(), points=np.round(B, 6).tolist())
    m = 4000000; r = rng.normal(size=(m, 3)).astype(np.float32); G3 = 2 * np.sqrt((r ** 2).sum(1)); G2 = 2 * np.sqrt((r[:, :2] ** 2).sum(1)); g = [.05, .1, .2, .4, .8]; F3 = [erf(x / 2 / sqrt(2)) - sqrt(2 / pi) * x / 2 * exp(-x * x / 8) for x in g]; F2 = [1 - exp(-x * x / 8) for x in g]
    res['dice'] = dict(g=g, three=[float((G3 < x).mean()) for x in g], three_formula=F3, two=[float((G2 < x).mean()) for x in g], two_formula=F2); res['rest'] = np.round(P0, 6).tolist()
    print('matrices by lot, share closer than g', g, '\n  three numbers', ['%.2e' % x for x in res['dice']['three']], 'formula', ['%.2e' % x for x in F3], '\n  two numbers  ', ['%.2e' % x for x in res['dice']['two']], 'formula', ['%.2e' % x for x in F2])
    json.dump(res, open(out, 'w'))
