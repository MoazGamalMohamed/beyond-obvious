"""crystal.py : crystals about which only the symmetry is known.

A crystal is a list of hopping matrices {R: h_R}, H(k) = sum_R h_R exp(i k.R), with h_{-R} = h_R^dagger.
A symmetry is (rotation of the lattice, matrix U, antiunitary or not): U H(k)^(*) U^-1 = H(g k).
random_crystal() fills the hoppings with random numbers and averages them over the group that the given symmetries generate. Nothing else is put in."""
import itertools
import numpy as np

s0, sx, sy, sz = np.eye(2, dtype=complex), np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1. + 0j, -1])


def kron(*a):
    m = np.eye(1)
    for x in a: m = np.kron(m, x)
    return m


def group(gens, tol=1e-9):
    """all products of the generators (g, U, anti); two elements with the same g and anti and the same action on matrices count once"""
    n = len(gens[0][1]); d = len(gens[0][0]); G = [(np.eye(d, dtype=int), np.eye(n, dtype=complex), False)]
    same = lambda a, b: a[2] == b[2] and np.array_equal(a[0], b[0]) and abs(abs(np.trace(a[1].conj().T @ b[1])) - n) < tol
    new = list(G)
    while new:
        out = []
        for g, U, a in new:
            for h, V, b in gens:
                e = (h @ g, V @ (U.conj() if b else U), a != b)
                if not any(same(e, x) for x in G + out): out.append(e)
        G += out; new = out
    return G


def average(h, G):
    """h = {R: matrix} -> its mean over the group; an antiunitary element sends R -> g R and h -> U h* U^-1 (time reversal turns k round, so R stays R)"""
    out = {}
    for R, m in h.items():
        for g, U, a in G:
            Q = tuple(int(x) for x in g @ np.array(R)); out[Q] = out.get(Q, 0) + U @ (m.conj() if a else m) @ U.conj().T / len(G)
    return out


def random_crystal(G, reach, rng, n, size=1., decay=.6):
    d = len(G[0][0]); h = {}
    for R in itertools.product(range(-reach, reach + 1), repeat=d):
        if sum(abs(x) for x in R) > reach: continue
        w = size * decay ** np.linalg.norm(R); m = w * (rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))); h[R] = h.get(R, 0) + m / 2; Q = tuple(-x for x in R); h[Q] = h.get(Q, 0) + m.conj().T / 2
    return average(h, G)


def add(*hs):
    out = {}
    for h in hs:
        for R, m in h.items(): out[R] = out.get(R, 0) + m
    return out


def bloch(h, k):
    """H(k) for an array of momenta of shape (..., d)"""
    k = np.asarray(k, float); R = np.array(list(h)); M = np.array([h[tuple(r)] for r in R]); return np.tensordot(np.exp(1j * (k @ R.T)), M, axes=(-1, 0))


def chern(F, shape=None):
    """Chern number of the states F[i, j, :, a] on a closed grid, by plaquettes (Lecture 7)"""
    dot = lambda a, b: np.linalg.det(np.einsum('ijna,ijnb->ijab', a.conj(), b)); x = np.roll(F, -1, 0); y = np.roll(F, -1, 1); xy = np.roll(x, -1, 1)
    f = np.angle(dot(F, x) * dot(x, xy) * dot(xy, y) * dot(y, F)); return -f.sum() / (2 * np.pi), np.abs(f).max()
