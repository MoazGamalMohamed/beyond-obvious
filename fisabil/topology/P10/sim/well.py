"""well.py: the well of Lecture 20 and nothing else: a layer of HgTe (thickness d) between two walls of Hg(1-x)Cd(x)Te.

An electron in such a crystal has eight amplitudes (Kane's model): s-like with arrow up and down, p-like with the projections 3/2, 1/2, -1/2, -3/2 of its total turn, and two more p-like ones which lie deep below.
The numbers of the two crystals come from E. G. Novik et al., Phys. Rev. B 72, 035321 (2005), Table I, and the gap of the mixed crystal from J. P. Laurenti et al., J. Appl. Phys. 67, 6454 (1990); nothing is fitted here.
The film knows neither a crossing nor a street: it solves Schroedinger's equation across the layers for every momentum k = (kx, ky) along them.

    levels(d, kx, ky)   all energies of the well (eV) and their states
    ladder(d)           at k = 0: E1 (s-like, even), H1, H2 (heavy, p-like) and the states
    pair(d)             the two levels nearest to the middle of the gap written as a two-level problem for small k:  C - D k^2 + (M - B k^2) sz + A (kx sx - ky sy);  A, B, C, D, M follow from the states, all other levels included in second order
Units: eV and Angstrom."""
import numpy as np
from functools import lru_cache
from math import pi, sqrt

U0 = 3.809982                                                                                              # hbar^2 / (2 m0), m0 = mass of a free electron
HGTE = dict(Eg=-.303, so=1.08, F=0., g1=4.1, g2=.5, g3=1.3, kap=-.4)
CDTE = dict(Eg=1.606, so=.91, F=-.09, g1=1.47, g2=-.28, g3=.03, kap=-1.31)
EP, STEP = 18.8, .570; P = sqrt(EP * U0)                                                                   # Kane's coupling between s and p; step of the p-like edge from CdTe up to HgTe
WALL, NB = 100., 60                                                                                        # thickness of each wall in the box; number of waves


def mixed(x):
    m = {k: (1 - x) * HGTE[k] + x * CDTE[k] for k in HGTE}; m['Eg'] = -.303 * (1 - x) + 1.606 * x - .132 * x * (1 - x); m['Ev'] = -STEP * x; return m


@lru_cache(None)
def waves(d, wall=WALL, nb=NB):
    """standing waves of the whole box; the integrals of their products over the well and over the box"""
    L = d + 2 * wall; q = np.arange(1, nb + 1) * pi / L; a, b = wall, wall + d; s, t = np.subtract.outer(q, q), np.add.outer(q, q)
    S = lambda w, z: np.where(np.abs(w) < 1e-12, z, np.sin(w * z) / np.where(np.abs(w) < 1e-12, 1, w)); K = lambda w, z: np.where(np.abs(w) < 1e-12, 0, -np.cos(w * z) / np.where(np.abs(w) < 1e-12, 1, w))
    def part(z0, z1):
        ss = (S(s, z1) - S(s, z0) - S(t, z1) + S(t, z0)) / L; cc = (S(s, z1) - S(s, z0) + S(t, z1) - S(t, z0)) / L; sc = (K(t, z1) - K(t, z0) + K(s, z1) - K(s, z0)) / L     # sin sin, cos cos, sin(m) cos(n)
        return ss, cc * np.outer(q, q), sc * q[None, :]
    return part(a, b), part(0, L)


def pieces(d, x=.7, wall=WALL, nb=NB):
    """H(k) = H0 + kx Hx + ky Hy + (quadratic terms); every block is a matrix between the standing waves"""
    w, b = mixed(0), mixed(x); IN, ALL = waves(d, wall, nb); f = lambda v, k: v(b) * ALL[k] + (v(w) - v(b)) * IN[k]
    one = lambda v: f(v, 0); kk = lambda v: f(v, 1)                                                        # f(z)  and  kz f(z) kz
    an = lambda v: -1j * (f(v, 2) - f(v, 2).T); co = lambda v: -1j * (f(v, 2) + f(v, 2).T)                 # {f, kz}  and  [f, kz]
    kz = -1j * ALL[2]; kz = (kz + kz.conj().T) / 2; Id = np.eye(nb); return w, b, one, kk, an, co, kz, Id


def matrix(d, kx, ky, x=.7, axial=False, wall=WALL, nb=NB):
    w, b, one, kk, an, co, kz, Id = pieces(d, x, wall, nb); kp, km, k2 = kx + 1j * ky, kx - 1j * ky, kx * kx + ky * ky; r2, r3, r6 = sqrt(2), sqrt(3), sqrt(6); H_ = lambda M: M.conj().T
    T = one(lambda m: m['Ev'] + m['Eg']) + U0 * (one(lambda m: 2 * m['F'] + 1) * k2 + kk(lambda m: 2 * m['F'] + 1)); U = one(lambda m: m['Ev']) - U0 * (one(lambda m: m['g1']) * k2 + kk(lambda m: m['g1']))
    V = -U0 * (one(lambda m: m['g2']) * k2 - 2 * kk(lambda m: m['g2'])); mu, gb = one(lambda m: (m['g3'] - m['g2']) / 2) * (not axial), one(lambda m: (m['g3'] + m['g2']) / 2)
    R = -U0 * r3 * (mu * kp ** 2 - gb * km ** 2); a, c = an(lambda m: m['g3']), co(lambda m: m['kap']); Sb = lambda k: -U0 * r3 * k * (a + c); St = lambda k: -U0 * r3 * k * (a - c / 3); C = 2 * U0 * km * c; D = one(lambda m: m['so']); O = 0 * Id
    rows = [[T, O, -P / r2 * kp * Id, sqrt(2 / 3) * P * kz, P / r6 * km * Id, O, -P / r3 * kz, -P / r3 * km * Id],
            [O, T, O, -P / r6 * kp * Id, sqrt(2 / 3) * P * kz, P / r2 * km * Id, -P / r3 * kp * Id, P / r3 * kz],
            [O, O, U + V, -Sb(km), R, O, Sb(km) / r2, -r2 * R], [O, O, O, U - V, C, R, r2 * V, -sqrt(3 / 2) * St(km)],
            [O, O, O, O, U - V, H_(Sb(kp)), -sqrt(3 / 2) * St(kp), -r2 * V], [O, O, O, O, O, U + V, r2 * H_(R), Sb(kp) / r2], [O, O, O, O, O, O, U - D, C], [O, O, O, O, O, O, O, U - D]]
    n = len(Id); H = np.zeros((8 * n, 8 * n), complex)
    for i in range(8):
        for j in range(i, 8): H[i * n:i * n + n, j * n:j * n + n] = rows[i][j]
    up = np.triu(H, 0); D0 = np.diag(np.diag(H)); H = np.triu(H, 1); H = H + H.conj().T + D0.real; return H


def levels(d, kx=0., ky=0., **o): return np.linalg.eigh(matrix(d, kx, ky, **o))


def ladder(d, **o):
    """k = 0: the heavy p-like levels stand alone; the s-like ones mix with the light p-like ones.  E1 is the lowest level of the mixed family whose s-like part is even and which came down from above"""
    nb = o.get('nb', NB); H = matrix(d, 0, 0, **o); n = nb; h, hv = np.linalg.eigh(H[2 * n:3 * n, 2 * n:3 * n]); i = np.r_[0:n, 3 * n:4 * n, 6 * n:7 * n]; e, v = np.linalg.eigh(H[np.ix_(i, i)])
    even = np.arange(nb) % 2 == 0; s = (np.abs(v[:n]) ** 2).sum(0); ev = (np.abs(v[:n][even]) ** 2).sum(0) > .5 * s; k = [j for j in range(len(e)) if ev[j] and s[j] > .35 and e[j] > -.3][0]
    full = np.zeros((8 * n, 2), complex); full[i, 0] = v[:, k]; full[2 * n:3 * n, 1] = hv[:, -1]
    return dict(E1=float(e[k]), H1=float(h[-1]), H2=float(h[-2]), H3=float(h[-3]), s=float(s[k]), states=full, mixed=[float(q) for q in e if -.35 < q < .6])


def pair(d, x=.7, **o):
    """the two-level problem of the arrow-up pair (E1+, H1+): exact first order in k, second order through all other levels"""
    nb = o.get('nb', NB); h = 1e-4; M = lambda a, b: matrix(d, a, b, x=x, axial=True, **o); H0 = M(0, 0); Hx = (M(h, 0) - M(-h, 0)) / (2 * h); H2 = (M(h, 0) + M(-h, 0) - 2 * H0) / (2 * h * h); L = ladder(d, x=x, **o); S = L['states']; e, v = np.linalg.eigh(H0)
    # phases: make the coupling real and positive
    a = S[:, 0].conj() @ Hx @ S[:, 1]; S = S * np.array([1, abs(a) / a]); A = float((S[:, 0].conj() @ Hx @ S[:, 1]).real); E = np.array([L['E1'], L['H1']]); q = np.zeros(2)
    own = np.array([min(abs(e[j] - E[0]), abs(e[j] - E[1])) < 1e-9 for j in range(len(e))]); W = v[:, ~own]; ew = e[~own]; X = W.conj().T @ Hx @ S
    for i in range(2): q[i] = (S[:, i].conj() @ H2 @ S[:, i]).real + float((np.abs(X[:, i]) ** 2 / (E[i] - ew)).sum())
    return dict(d=d, A=A, C=(E[0] + E[1]) / 2, M=(E[0] - E[1]) / 2, B=(q[1] - q[0]) / 2, D=-(q[0] + q[1]) / 2, E1=E[0], H1=E[1], s=L['s'])


def crossing(x=.7, a=45., b=80.):
    from scipy.optimize import brentq
    return brentq(lambda d: (lambda L: L['E1'] - L['H1'])(ladder(d, x=x)), a, b, xtol=1e-3)
