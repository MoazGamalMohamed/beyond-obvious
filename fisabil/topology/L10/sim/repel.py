#!/usr/bin/env python3
"""Lecture 10: what repulsion does to the well. Ring of L atoms, L/2 electrons of each spin kind, exact states of all of them together (no approximation).
Energy = bridges (-t1 inside the cell, -t2 between cells) + m on first atoms, -m on second atoms + U for every atom with two electrons on it. Ring closed with a minus sign when L/2 is even.
  repel.py OUT.json [L]
    1 on the line of equal bridges: where do the two lowest states cross?  (the well, and how it splits when U grows)
    2 electrons moved by one turn of the knobs, from the clock of all positions exp(2 pi i X / L), for a small circle, a wide circle, and a circle round one of the two wells"""
import itertools, json, sys
import numpy as np, scipy.sparse as sp
from scipy.sparse.linalg import eigsh
L = int(sys.argv[2]) if len(sys.argv) > 2 else 8; n = L // 2; pi = np.pi
S = [sum(1 << i for i in c) for c in itertools.combinations(range(L), n)]; at = {s: i for i, s in enumerate(S)}; D = len(S); occ = np.array([[s >> i & 1 for i in range(L)] for s in S], float)
def hop(which):                                                                  # one spin kind: electrons cross the bridges with parity `which`; ring sign so that the shell is closed
    r, c, v = [], [], []
    for j, s in enumerate(S):
        for i in range(which, L, 2):
            a, b = i, (i + 1) % L
            for p, q in ((a, b), (b, a)):
                if s >> q & 1 and not s >> p & 1:
                    u = s ^ (1 << q) ^ (1 << p); lo, hi = min(p, q), max(p, q); sg = (-1)**bin((s >> lo + 1) & ((1 << hi - lo - 1) - 1)).count('1'); w = (-1. if n % 2 == 0 else 1.) if b == 0 else 1.
                    r.append(at[u]); c.append(j); v.append(-sg * w)
    return sp.csr_matrix((v, (r, c)), (D, D))
I = sp.identity(D, format='csr'); both = lambda A: sp.kron(A, I, 'csr') + sp.kron(I, A, 'csr'); T1, T2 = both(hop(0)), both(hop(1)); st = np.array([1. if i % 2 == 0 else -1. for i in range(L)])
M = (np.add.outer(occ @ st, occ @ st)).ravel(); W = (occ @ occ.T).ravel(); X = np.arange(L) / 2 + .25; pos = np.add.outer(occ @ X, occ @ X).ravel(); Z = np.exp(2j * pi * pos / (L / 2))
def low(t1, t2, m, U, k=2, v0=None): H = t1 * T1 + t2 * T2 + sp.diags(m * M + U * W); E, V = eigsh(H, k=k, which='SA', v0=v0, tol=1e-9); o = np.argsort(E); return E[o], V[:, o]
def side(m, U): E, V = low(1., 1., m, U, 1); return np.real(np.vdot(V[:, 0], Z * V[:, 0]))   # equal bridges: the clock of positions stands at 0 or at half a turn; it jumps when the two lowest states cross
def crossing(U, lo=0., hi=None):
    hi = hi or U / 2 + 2.; s0 = np.sign(side(hi, U)); a = 1e-3
    if np.sign(side(a, U)) == s0: return 0.
    for _ in range(18):
        c = (a + hi) / 2
        if np.sign(side(c, U)) == s0: hi = c
        else: a = c
    return (a + hi) / 2
def turn(U, R1, Rm, m0=0., steps=48, d0=0.):                                       # knobs: t1 - t2 = d0 + R1 cos, m = m0 + Rm sin
    ph, gap, v = [], 9., None
    for s in range(steps):
        a = 2 * pi * (s + .5) / steps; d = d0 + R1 * np.cos(a); E, V = low(1 + d / 2, 1 - d / 2, m0 + Rm * np.sin(a), U); gap = min(gap, E[1] - E[0]); ph.append(np.angle(np.vdot(V[:, 0], Z * V[:, 0])))
    d = np.diff(np.array(ph + ph[:1])); d -= 2 * pi * np.round(d / 2 / pi); return d.sum() / 2 / pi, gap, abs(d).max() / 2 / pi
if __name__ == '__main__':
    out = {'L': L, 'wells': []}
    for U in (0., 1., 2., 3., 4., 6., 8.): c = crossing(U); out['wells'].append([U, round(c, 4)]); print(f'U = {U}: wells at m = +-{c:.3f}   (U/2 = {U / 2})', flush=True)
    out['turns'] = []
    for name, U, R1, Rm, m0 in (('small, no repulsion', 0., 1., 1., 0.), ('small, U = 6', 6., 1., 1., 0.), ('wide, U = 6', 6., 1., 4., 0.), ('round the upper well, U = 6', 6., 1., 1., None), ('same place, no repulsion', 0., 1., 1., None)):
        if m0 is None: m0 = dict(map(tuple, out['wells']))[6.]
        q, g, j = turn(U, R1, Rm, m0); out['turns'].append([name, U, R1, Rm, round(m0, 4), round(q, 4), round(g, 4)]); print(f'{name}: moved {q:+.4f} electrons per turn, smallest gap {g:.3f}, largest step {j:.2f}', flush=True)
    if len(sys.argv) > 1: json.dump(out, open(sys.argv[1], 'w'))
