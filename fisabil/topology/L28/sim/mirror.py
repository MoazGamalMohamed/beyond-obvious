"""mirror.py OUT.json : two cones on one face of a crystal, with a mirror and without.

Crystal: two copies (rho) of the simplest inverted insulator of Lecture 22, H = sum_j sin k_j tau_x s_j + (m - sum_j cos k_j) tau_z, m = 2: bands inverted at one momentum.
The copies are coupled by random matrices. They always obey time reversal T = i s_y K. In the first family they also obey the mirror x -> -x, M = i tau_z s_x, M^2 = -1.
The program (a) sorts the states of the plane k_x = 0 by the eigenvalue +i or -i of M and counts the Chern number of each half by plaquettes;
(b) cuts the crystal into a slab and looks for the smallest gap on its face.
(c) turns the face: a coupling that is odd under the mirror stands for a small tilt of the crystal.  Nothing about cones is put in."""
import json
import sys
import numpy as np
from crystal import *

m0 = 2.; rho = lambda a, b, c: kron(a, b, c); T = (np.eye(3, dtype=int), rho(s0, s0, 1j * sy), True); M = (np.diag([-1, 1, 1]), rho(s0, 1j * sz, sx), False)
E = np.eye(3, dtype=int); base = {(0, 0, 0): m0 * rho(s0, sz, s0)}
for j, s in enumerate((sx, sy, sz)):
    hop = rho(s0, sx, s) / 2j - rho(s0, sz, s0) / 2; base[tuple(E[j])] = hop; base[tuple(-E[j])] = hop.conj().T


def mix(G, rng, size):
    """random coupling at one place that obeys the group G (here only its matrices matter)"""
    x = rng.normal(size=(8, 8)) + 1j * rng.normal(size=(8, 8)); x = (x + x.conj().T) / 2; return size * average({(0, 0, 0): x}, G)[(0, 0, 0)]


def slab(h, kx, ky, L):
    D = 8; X = np.zeros((D * L, D * L), complex); on = sum(m * np.exp(1j * (R[0] * kx + R[1] * ky)) for R, m in h.items() if R[2] == 0); up = sum(m * np.exp(1j * (R[0] * kx + R[1] * ky)) for R, m in h.items() if R[2] == 1)
    for z in range(L):
        X[D * z:D * z + D, D * z:D * z + D] = on
        if z + 1 < L: X[D * z:D * z + D, D * z + D:D * z + 2 * D] = up; X[D * z + D:D * z + 2 * D, D * z:D * z + D] = up.conj().T
    return X


def face(h, L, kx, ky):
    """the four levels of the upper face: the four states below and the four above the middle belong to the two faces; the height operator tells them apart"""
    e, v = np.linalg.eigh(slab(h, kx, ky, L)); i = np.arange(4 * L - 4, 4 * L + 4); v = v[:, i]; z = np.repeat(np.arange(L), 8)
    w, u = np.linalg.eigh(v.conj().T @ (z[:, None] * v)); t = u[:, -4:]; return np.linalg.eigvalsh(t.conj().T @ (e[i, None] * t)), w


def gap(h, L, k): return (lambda e: e[2] - e[1])(face(h, L, *k)[0])


def smallest(h, L, line=False):
    """smallest gap of the upper face. line=True: only on the mirror line k_x = 0; else on the disc |k| < 1 (time reversal gives its other half). First a coarse grid, then a fine search from the three best points"""
    f = lambda k: gap(h, L, (0., k[0]) if line else k); g = np.linspace(-1, 1, 11)
    c = sorted([(f([b]), b) for b in np.linspace(0, 1.2, 25)] if line else [(f([a, b]), a, b) for a in g for b in g if b >= 0 and np.hypot(a, b) <= 1.01])[:3]; d = len(c[0]) - 1
    r = min((minimize(f, x[1:], method='Nelder-Mead', options=dict(xatol=1e-7, fatol=1e-10, initial_simplex=[x[1:]] + [tuple(np.array(x[1:]) + .04 * np.eye(d)[j]) for j in range(d)])) for x in c), key=lambda r: r.fun); return float(r.fun), [float(v) for v in r.x]


def bulk(h): q = 2 * np.pi * np.arange(10) / 10; e = np.linalg.eigvalsh(bloch(h, np.stack(np.meshgrid(q, q, q, indexing='ij'), -1))); return float(e[..., 4].min() - e[..., 3].max())


if __name__ == '__main__':
    from scipy.optimize import minimize
    rng = np.random.default_rng(28); GT, GM = group([T]), group([T, M]); L = 12; R = dict(mirror=[], none=[]); k = np.linspace(-.7, .7, 57); n = 24; w = 2 * np.pi * np.arange(n) / n + .01
    lab, V = np.linalg.eigh(-1j * M[1])                                        # -i M: +1 is the eigenvalue +i of the mirror, -1 is -i
    for t in range(8):
        c = mix(GT, rng, .3); even = (c + M[1] @ c @ M[1].conj().T) / 2; odd = c - even
        for name, x in (('mirror', even), ('none', even + odd)):
            h = add(base, {(0, 0, 0): x}); g, at = smallest(h, L, name == 'mirror'); r = dict(gap=g, at=at, bulk=bulk(h))
            if name == 'mirror':
                H = bloch(h, np.stack(np.meshgrid(0., w, w, indexing='ij'), -1)[0]); C = []
                for z in (1, -1):
                    P = V[:, np.sign(lab) == z]; F = np.linalg.eigh(P.conj().T @ H @ P)[1][..., :2]; C.append(round(float(chern(F)[0]), 3))
                r['C'] = C
            if t == 0: r['levels'] = [np.round(face(h, L, 0., q)[0], 4).tolist() for q in k]
            R[name].append(r); print(t, name, {x: y for x, y in r.items() if x != 'levels'}, flush=True)
        if t == 0: R['tilt'] = [[float(x), smallest(add(base, {(0, 0, 0): even + x * odd}), L, x == 0)[0]] for x in np.linspace(0, 1, 6)]; print(R['tilt'])
    R['k'] = k.tolist(); json.dump(R, open(sys.argv[1], 'w'))
