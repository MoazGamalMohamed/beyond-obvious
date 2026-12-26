"""fountain.py OUT.json: no bridges here. Electrons in a smooth honeycomb landscape, in a magnetic field that is up in the middle of every cell, down round the atoms, and ZERO on the whole.

H = (p + e A)^2 / 2M + V, solved with plane waves. Landscape V = V0 (cos g1 r + cos g2 r + cos g3 r): hills in the middle of the cells, two equal hollows (the atoms) in every house; W (sin g1 r + sin g2 r + sin g3 r)
makes the two hollows different. Field B = B1 (cos g1 r + cos g2 r + cos g3 r), whose mean is zero. Position r is measured from the middle of a cell.

1. curve    the angle that A gives to a step, taken along the straight way. Theory (a mirror line passes through every bridge): zero on every bridge, the same angle phi on all shortcuts, with the sense of a whirl.
2. bands    the two lowest energies at the two tips. Theory of the bridges: gap 0 without field; with field m_K = - m_K'.
3. map      the whole number C of the lowest band from the phases round all tiles of the cake, for many (B1, W). Theory: C = (sgn m_K - sgn m_K') / 2, the masses read from the same equation at the two tips only.
Units: b (distance of the two atoms) = 1, hbar^2 / 2 M b^2 = 1; beta = e B1 b^2 / hbar."""
import json, sys, time
from math import pi, sqrt
import numpy as np

t0 = time.time(); R = {}; NG = 5
A1, A2 = sqrt(3) * np.array([.5, sqrt(3) / 2]), sqrt(3) * np.array([-.5, sqrt(3) / 2]); G1, G2 = 2 * pi * np.linalg.inv(np.stack([A1, A2])).T                             # A_i . G_j = 2 pi delta_ij
STAR = [(1, 0), (0, 1), (-1, -1)]                                                                                            # three of the six shortest G, 120 degrees apart
g = np.array([n * G1 + k * G2 for n, k in STAR]); GG = float(g[0] @ g[0]); TIP = np.array([4 * pi / (3 * sqrt(3)), 0.])
assert np.allclose(np.linalg.norm(g, axis=1), sqrt(GG)) and np.allclose(g.sum(0), 0)
L = [(n, k) for n in range(-NG, NG + 1) for k in range(-NG, NG + 1) if np.linalg.norm(n * G1 + k * G2) < 4.7 * sqrt(GG)]; IDX = {q: i for i, q in enumerate(L)}; Q = np.array([n * G1 + k * G2 for n, k in L]); NP = len(L)


def shift(c):
    """matrix of a function sum c[(n, k)] exp(i (n G1 + k G2) r) between the plane waves"""
    M = np.zeros((NP, NP), complex)
    for (n, k), v in c.items():
        for (a, b), j in IDX.items():
            i = IDX.get((a + n, b + k))
            if i is not None: M[i, j] += v
    return M


def parts():
    cos, sin = {}, {}
    for n, k in STAR: cos[n, k] = cos[-n, -k] = .5; sin[n, k] = -.5j; sin[-n, -k] = .5j
    ax, ay = {}, {}                                                                                                          # A = z x grad chi with laplacian chi = B, for beta = 1
    for (n, k), v in zip(STAR, g): ax[n, k], ax[-n, -k], ay[n, k], ay[-n, -k] = .5j * v[1] / GG, -.5j * v[1] / GG, -.5j * v[0] / GG, .5j * v[0] / GG
    sq = {}
    for c in (ax, ay):
        for p, u in c.items():
            for q, w in c.items(): r = (p[0] + q[0], p[1] + q[1]); sq[r] = sq.get(r, 0) + u * w
    return [shift(c) for c in (cos, sin, ax, ay, sq)]


COS, SIN, AX, AY, AA = parts()


def odd(beta, V0):
    """a second field with zero mean: up at the first atoms, down at the second ones, B = B1 (sin g1 r + sin g2 r + sin g3 r). Gap at the two tips"""
    ax, ay = {}, {}
    for (n, k), v in zip(STAR, g):
        for s in (1, -1): ax[s * n, s * k], ay[s * n, s * k] = .5 * v[1] / GG, -.5 * v[0] / GG
    sq = {}
    for c in (ax, ay):
        for p, u in c.items():
            for q, w in c.items(): r = (p[0] + q[0], p[1] + q[1]); sq[r] = sq.get(r, 0) + u * w
    X, Y, Z = (shift(c) for c in (ax, ay, sq)); out = []
    for s in (1, -1): K = Q + s * TIP; e = np.linalg.eigvalsh(np.diag((K**2).sum(1)) + V0 * COS + beta * (X * K[None, :, 0] + Y * K[None, :, 1] + K[:, None, 0] * X + K[:, None, 1] * Y) + beta**2 * Z); out.append(float(e[1] - e[0]))
    return out


def ham(k, V0, W, beta): K = Q + k; return np.diag((K**2).sum(1)) + V0 * COS + W * SIN + beta * (AX * K[None, :, 0] + AY * K[None, :, 1] + K[:, None, 0] * AX + K[:, None, 1] * AY) + beta**2 * AA


# 1. the angle along straight ways, from A alone (Lecture 14: the way from r to r' turns the clock by -(e / hbar) int A dl)
def A(r, beta=1.): s = np.sin(r @ g.T); return beta / GG * np.stack([-(s @ g[:, 1]), s @ g[:, 0]], -1)
def angle(p, q, beta=1.): u = (np.arange(2000) + .5) / 2000; r = p + u[:, None] * (q - p); return float(-(A(r, beta) @ (q - p)).mean())
corner = [np.array([np.cos(a), np.sin(a)]) for a in np.radians([210, 270, 330, 30, 90, 150])]                                  # the six atoms round the middle: first, second, first, second ...
R['bridge'] = [angle(corner[i], corner[(i + 1) % 6]) for i in range(6)]; R['short'] = [angle(corner[i], corner[(i + 2) % 6]) for i in range(6)]
x = (np.arange(400) + .5) / 400; X, Y = np.meshgrid(x, x, indexing='ij'); r = X[..., None] * A1 + Y[..., None] * A2; R['mean'] = float(np.cos(r @ g.T).sum(-1).mean())
print('mean of the field %.1e; angle on the six bridges %s; on the six shortcuts, walked counter-clockwise %s (times beta)' % (R['mean'], np.round(R['bridge'], 12), np.round(R['short'], 6)))


def tips(V0, W, beta):
    """at each tip: half the gap, with the sign + if the lower state lives on the second atom (odd or even under the turn by 120 degrees is read from its weight in the two hollows)"""
    out = []
    for s in (1, -1):
        e, u = np.linalg.eigh(ham(s * TIP, V0, W, beta)); w = [abs(np.exp(1j * (Q + s * TIP) @ p) @ u[:, 0])**2 for p in (corner[0], corner[1])]; out.append(float(np.sign(w[1] - w[0]) * (e[1] - e[0]) / 2) if e[1] - e[0] > 1e-9 else 0.)
    return out


def chern(V0, W, beta, n=18):
    U = np.zeros((n + 1, n + 1, NP), complex); gap = 9e9
    for i in range(n):
        for j in range(n): e, u = np.linalg.eigh(ham(((i + .5) * G1 + (j + .5) * G2) / n, V0, W, beta)); U[i, j] = u[:, 0]; gap = min(gap, e[1] - e[0])
    def move(u, dn, dk):                                                                                                     # the same state seen one reciprocal step further
        v = np.zeros_like(u)
        for (a, b), i in IDX.items():
            q = IDX.get((a + dn, b + dk))
            if q is not None: v[..., i] = u[..., q]
        return v
    U[n, :n] = move(U[0, :n], 1, 0); U[:n, n] = move(U[:n, 0], 0, 1); U[n, n] = move(U[0, 0], 1, 1); o = lambda a, b: np.sum(a.conj() * b, -1); a, b, c, d = U[:-1, :-1], U[1:, :-1], U[1:, 1:], U[:-1, 1:]
    return float(-np.angle(o(a, b) * o(b, c) * o(c, d) * o(d, a)).sum() / 2 / pi * np.sign(np.linalg.det(np.stack([G1, G2])))), float(gap)


V0 = 8.


def cell(q): b, W = q; c, gap = chern(V0, W, b, 12); a, d = tips(V0, W, b); return [b, W, c, gap, a, d]


def close(b):
    """how different must the hollows be to close the gap at one tip? Bisection with the mass at that tip only"""
    from scipy.optimize import brentq
    return [b, brentq(lambda W: tips(V0, W, b)[0 if b < 0 else 1], -1.2, 1.2, xtol=1e-9)]


if __name__ == '__main__':
    from multiprocessing import Pool
    e, k = np.linalg.eigvalsh(ham(np.zeros(2), V0, 0, 0)), np.linalg.eigvalsh(ham(TIP, V0, 0, 0)); R['t'] = float((e[1] - e[0]) / 6); print('without field: the two energies differ by %.1e at the tip and by 6 t at the centre, t = %.4f; next band %.2f higher' % (k[1] - k[0], R['t'], k[2] - k[1]))
    R['mass'] = [[b, *tips(V0, 0, b), R['short'][0] * b] for b in (.25, .5, 1., 1.5, 2., 3., 4., 5., 6., 7., 8.)]; t2 = R['mass'][0][1] / (3 * sqrt(3) * np.sin(R['mass'][0][3])); R['t2'] = float(t2)
    for b, a, d, phi in R['mass']: print('beta %.2f, phi %+.3f: masses at the tips %+.4f %+.4f; 3 sqrt3 t2 sin(phi) = %+.4f with t2 = %.4f' % (b, phi, a, d, 3 * sqrt(3) * t2 * np.sin(phi), t2))
    with Pool(int(sys.argv[2]) if len(sys.argv) > 2 else None) as P: R['map'] = P.map(cell, [(b, W) for b in np.linspace(-3, 3, 13) for W in np.linspace(-.3, .3, 13)], 4); R['border'] = P.map(close, [b for b in np.linspace(-3, 3, 25) if abs(b) > .1])
    R['odd'] = [[b, *odd(b, V0)] for b in (1., 2., 3.)]; print('field up at the first atoms and down at the second: gap at the tips', ['%.0e %.0e' % tuple(r[1:]) for r in R['odd']])
    bad = [r for r in R['map'] if r[4] * r[5] != 0 and round(r[2]) != (np.sign(r[4]) - np.sign(r[5])) / 2]; off = max(abs(r[2] - round(r[2])) for r in R['map']); print('%d points of the map; C is whole to %.0e; numbers that differ from half the difference of the signs at the tips: %d' % (len(R['map']), off, len(bad)))
    R['count'] = {c: sum(round(r[2]) == c for r in R['map']) for c in (-1, 0, 1)}; print('points with C = -1, 0, +1:', R['count']); json.dump(R, open(sys.argv[1], 'w')); print('%.0f s' % (time.time() - t0))
