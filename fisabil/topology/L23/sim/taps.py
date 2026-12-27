"""taps.py OUT.json [N] [JOBS] : taps and drains (step 2 of Lecture 23)

census  : crystals drawn by lot, four amplitudes in a cell, two bands filled. All touching points of the filled and the empty bands are looked for in two ways that know
          nothing of each other: (1) the flux of the curvature that runs out of every small box of the map, (2) a walk downhill to the places where the levels meet, and there the
          sign of det V, the handedness of the slopes. Afterwards the flux out of a small cube round every point is compared with that sign.
          Rules under test: the charges add up to zero (Nielsen and Ninomiya 1981); film backwards: point k0 and point -k0 carry equal charges, so the points come in fours;
          centre of symmetry: opposite charges, so they come in twos, and the product of the signs of the filled states at the eight special points is (-1)^(number of pairs).
          (The sum of the fluxes vanishes by itself, because every wall between two boxes is counted twice with opposite signs. The sum of the signs of det V does not: that is the test.)
growing : flux through a cube round the tap that grows until it holds the drain too.
lines   : flow lines of the curvature from the tap to the drain in the building of Lecture 18 at J = 1."""
import json, sys, time
import numpy as np
from collections import Counter
from multiprocessing import Pool
from model import *

pi = np.pi; wrap = lambda x: (x + pi) % (2 * pi) - pi


def census(h, occ, M):
    """all points (place, sign of det V) and the number of contradictions: points whose own small cube lets out another flux than that sign, and one more if the number of points is not the number of boxes with flux.
    Starting places: every box with flux and every lowest place of the gap"""
    F, g = tiles(h, occ, M); Q = boxes(F); K = np.stack(np.meshgrid(*g, indexing='ij'), -1); D = direct(h, K, occ); low = np.ones(D.shape, bool)
    for d in np.ndindex(3, 3, 3): low &= D <= np.roll(D, tuple(x - 1 for x in d), (0, 1, 2))
    z, left, s = settle_all(h, np.concatenate([K[low], K[Q != 0] + pi / M]), occ); P = []
    for p, a, b in zip(z, left, s):
        if a < 1e-9 and all(np.linalg.norm(wrap(p - q)) > 1e-5 for q, c in P): P.append((p, int(b)))
    return P, int(len(P) != (Q != 0).sum()) + sum(round(flux_box(h, p, min([.03] + [np.abs(wrap(p - q)).max() / 3 for q, c in P if q is not p]), 6, occ)) != b for p, b in P)


def signs(h, occ):
    """product of the signs of all filled states at the eight special points (order: arrow, orbital; the second orbital has two lobes)"""
    C = kr(np.eye(2), np.diag([1., -1.])); s = 1
    for q in np.ndindex(2, 2, 2): u = np.linalg.eigh(bloch(h, pi * np.array(q)))[1][:, :occ]; s *= int(np.sign(np.linalg.det(u.conj().T @ C @ u).real))
    return s


def one(a):
    kind, seed = a; h = lot(np.random.default_rng([23, seed, len(kind)]), kind); M = 30; s = {'film': 1, 'centre': -1}.get(kind)
    while 1:
        P, bad = census(h, 2, M)                                                         # two points may hide in one box: the map is made finer until both searches agree
        if bad == 0 or M > 120: break
        M += 15
    twins = sum(any(np.linalg.norm(wrap(p + q)) < 1e-5 and b == s * c for q, c in P) for p, b in P) if s else 0
    return dict(kind=kind, points=len(P), sum=sum(b for p, b in P), bad=bad, M=M, twins=twins, eight=signs(h, 2) if kind == 'centre' else 0, first=[[*np.round(p, 4).tolist(), b] for p, b in P] if seed == 0 else None)


def flux_box(h, c, r, n=12, occ=2):
    """flux of the curvature (in units of 2 pi) out of a cube of half width r round c"""
    t = np.linspace(-r, r, n + 1); s = 0.
    for a in range(3):
        b, d = [(1, 2), (2, 0), (0, 1)][a]
        for sign in (1, -1):
            K = np.zeros((n + 1, n + 1, 3)); K[..., a] = sign * r; K[..., b], K[..., d] = np.meshgrid(t, t, indexing='ij'); u = np.linalg.eigh(bloch(h, K + c))[1][..., :occ]
            x, y = link(u[:-1], u[1:]), link(u[:, :-1], u[:, 1:]); s += sign * -np.angle(x[:, :-1] * y[1:] * x[:, 1:].conj() * y[:-1].conj()).sum() / (2 * pi)
    return s


def field(h, k, occ=2):
    """curvature vector of the filled bands: sum over filled n and empty m of i <n|dH|m> x <m|dH|n> / (E_n - E_m)^2 (all from the levels at k itself)"""
    E, u = np.linalg.eigh(bloch(h, k)); D = [u.conj().T @ slope(h, k, a) @ u for a in range(3)]; w = 1 / (E[:occ, None] - E[None, occ:]) ** 2; F = []
    for b, c in ((1, 2), (2, 0), (0, 1)): F.append(-2 * np.imag(D[b][:occ, occ:] * D[c][occ:, :occ].T * w).sum())
    return np.array(F)


def flow(h, k, occ=2, step=.03, most=900):
    """a line that follows the curvature from k on"""
    L = [k.copy()]
    for _ in range(most):
        a = field(h, k, occ); a = a / np.linalg.norm(a); b = field(h, k + step / 2 * a, occ); k = k + step * b / np.linalg.norm(b); L.append(k.copy())
        if direct(h, k, occ) < .05: break
    return np.array(L)


if __name__ == '__main__':
    out, N, J = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 60, int(sys.argv[3]) if len(sys.argv) > 3 else 4; t = time.time(); res = dict(census={})
    with Pool(J) as p: R = p.map(one, [(k, i) for k in ('free', 'film', 'centre', 'both') for i in range(N)], chunksize=2)
    for kind in ('free', 'film', 'centre', 'both'):
        r = [x for x in R if x['kind'] == kind]; n = Counter(x['points'] for x in r); four = sum(x['points'] % 4 == 0 for x in r); pairs = sum(x['twins'] == x['points'] for x in r); eight = sum(x['eight'] == (-1) ** (x['points'] // 2) for x in r)
        print(f"{kind:7s} crystals {len(r)}, points {sorted(n.items())}, sum of handedness always zero: {all(x['sum'] == 0 for x in r)}, contradictions between flux and handedness {sum(x['bad'] for x in r)}, finest grid {max(x['M'] for x in r)}, number divisible by 4 in {four}, by 2 in {sum(x['points'] % 2 == 0 for x in r)}, every point has its twin at -k0 in {pairs}, eight signs right in {eight}")
        res['census'][kind] = dict(crystals=len(r), points=[x['points'] for x in r], sums=[x['sum'] for x in r], bad=sum(x['bad'] for x in r), twins=pairs, eight=eight, first=next(x['first'] for x in r if x['first'] is not None))
    h = building(1.); K = float(np.arccos(-.25)); tap = np.array([0, 0, 2 * pi - K]); G = np.linspace(.15, 3.05, 30); res['growing'] = dict(r=G.round(3).tolist(), flux=[round(float(flux_box(h, tap, r, 24)), 4) + 0. for r in G], apart=2 * K - 2 * pi if K > pi else 2 * (pi - K), K=K)
    print('cube round the tap: flux', res['growing']['flux'], 'the drain is', round(2 * pi - 2 * K, 3), 'away')
    L = []
    for th in (35, 65, 90, 115, 145):
        for ph in range(0, 360, 60): v = np.array([np.sin(np.radians(th)) * np.cos(np.radians(ph + th)), np.sin(np.radians(th)) * np.sin(np.radians(ph + th)), np.cos(np.radians(th))]); L.append(flow(h, tap + .12 * v))
    res['lines'] = [x[::6].round(3).tolist() for x in L]; ends = [np.linalg.norm(wrap(x[-1] - [0, 0, K])) for x in L]; print('flow lines', len(L), 'end at the drain', sum(e < .2 for e in ends), 'steps', [len(x) for x in L][:8], round(time.time() - t, 1), 's'); json.dump(res, open(out, 'w'))
