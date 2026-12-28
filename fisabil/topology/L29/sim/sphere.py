"""sphere.py : electrons in the lowest Landau level on a sphere (Haldane's geometry). No edge, and total angular momentum L is a good number.

The flux through the sphere is 2Q flux quanta; the orbitals are m = -Q ... Q; radius R = sqrt(Q) magnetic lengths. Energies in units e^2 / (epsilon l_B).
The only input is the interaction of two electrons, given by one number V_J for every total angular momentum J of the pair. Coulomb: found here by integrating 1/(chord) over the sphere."""
from functools import lru_cache
from math import lgamma, exp, sqrt
import numpy as np
from scipy.special import lpmv, gammaln
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import eigsh

lf = lambda n: lgamma(n + 1)


@lru_cache(None)
def cg(j2, m1, m2, J):
    """<j m1 j m2 | J M> with j = j2/2 and doubled m1, m2 (Racah's sum)"""
    a, b, M2 = (j2 + m1) // 2, (j2 + m2) // 2, m1 + m2
    if abs(M2) > 2 * J: return 0.
    M = M2 // 2; am, bm = j2 - a, j2 - b
    pre = .5 * (np.log(2 * J + 1) + lf(J) * 2 + lf(j2 - J) - lf(j2 + J + 1) + lf(J + M) + lf(J - M) + lf(a) + lf(am) + lf(b) + lf(bm)); s = 0.
    for k in range(j2 - J + 1):
        t = (k, j2 - J - k, am - k, b - k, J - j2 + a + k, J - j2 + bm + k)
        if min(t) < 0: continue
        s += (-1) ** k * exp(pre - sum(lf(x) for x in t))
    return s


def legendre_parts(Q2):
    """1/chord = sum_l P_l(cos) / R : the parts of the interaction, and from them the pair energies V_J, by summing over the two-electron states (no closed formula)"""
    j2 = Q2; R = sqrt(Q2 / 2); V = {}
    x, w = np.polynomial.legendre.leggauss(2 * Q2 + 8); c, s = np.sqrt((1 + x) / 2), np.sqrt((1 - x) / 2)
    orb = np.array([np.exp(.5 * (lf(j2 + 1) - lf(p) - lf(j2 - p))) * c ** p * s ** (j2 - p) for p in range(j2 + 1)])             # orbital p = Q + m, integral over x of orb^2 / 2 = 1
    def direct(p1, p2, p3, p4):
        """<p1 p2 | 1/r | p3 p4> with p1 + p2 = p3 + p4; the azimuth gives the order mu = p1 - p3"""
        mu = abs(p1 - p3); f, g = orb[p1] * orb[p3] * w / 2, orb[p2] * orb[p4] * w / 2; t = 0.
        for l in range(mu, Q2 + 1): P = lpmv(mu, l, x) * np.exp(.5 * (gammaln(l - mu + 1) - gammaln(l + mu + 1))); t += (P @ f) * (P @ g)
        return t / R
    for J in range(Q2, -1, -1):                                          # use the state with M = J
        p = [(a, J + Q2 - a) for a in range(Q2 + 1) if 0 <= J + Q2 - a <= Q2]; v = np.array([cg(j2, 2 * a - j2, 2 * b - j2, J) for a, b in p])
        if J < Q2 - 7: break                                              # enough for the check
        A = np.array([[direct(a, b, a2, b2) for a2, b2 in p] for a, b in p]); V[J] = float(v @ A @ v / (v @ v))
    return V


def coulomb(Q2):
    """V_J by the closed formula of Fano, Ortolani, Colombo (1986); checked against the integration above in check()"""
    b = lambda n, k: lf(n) - lf(k) - lf(n - k); return {J: 2 * exp(b(2 * Q2 - 2 * J, Q2 - J) + b(2 * Q2 + 2 * J + 2, Q2 + J + 1) - 2 * b(2 * Q2 + 2, Q2 + 1)) / sqrt(Q2 / 2) for J in range(Q2 + 1)}


def contact(Q2):
    """only the smallest relative angular momentum (one) costs energy"""
    return {J: 1. if J == Q2 - 1 else 0. for J in range(Q2 + 1)}


def basis(N, Q2, M2):
    """all ways to seat N electrons in Q2 + 1 orbitals with doubled total m = M2, as bit patterns"""
    want = (M2 + N * Q2) // 2; assert (M2 + N * Q2) % 2 == 0; out = {(0, 0): np.array([0], np.int64)}
    for p in range(Q2 + 1):
        new = {}
        for (n, s), a in out.items():
            for d in (0, 1):
                n2, s2 = n + d, s + d * p; left = N - n2
                if left < 0 or s2 + left * (p + 1) + left * (left - 1) // 2 > want and left or s2 > want or s2 + left * Q2 - left * (left - 1) // 2 < want: continue
                new.setdefault((n2, s2), []).append(a | (d << p))
        out = {k: np.concatenate(v) for k, v in new.items()}
    return np.sort(out[(N, want)])


def table(n=16): return np.array([bin(i).count('1') for i in range(1 << n)], np.int8)
T16 = table(); pc = lambda x: T16[x & 0xffff] + T16[(x >> 16) & 0xffff]


def matrix(B, Q2, V, one=None):
    """H for pair energies V[J] in the basis B; one[p]: energy of the orbital p (a tip above the sheet)"""
    row, col, val = [], [], []; idx = np.arange(len(B)); Js = [J for J in V if V[J] != 0 and (Q2 - J) % 2 == 1]
    pairs = {}
    for a in range(Q2 + 1):
        for b in range(a + 1, Q2 + 1): pairs.setdefault(a + b, []).append((a, b))
    for s, P in pairs.items():
        C = np.array([[cg(Q2, 2 * a - Q2, 2 * b - Q2, J) for a, b in P] for J in Js if J >= abs(s - Q2)]).reshape(-1, len(P)); W = 2 * (C.T * np.array([V[J] for J in Js if J >= abs(s - Q2)])) @ C
        for i, (a, b) in enumerate(P):
            m = (1 << a) | (1 << b); k = idx[(B & m) == m]
            if not len(k): continue
            x = B[k] ^ m; s1 = pc(x & ((1 << a) - 1)) + pc(x & ((1 << b) - 1))
            for j, (c, d) in enumerate(P):
                if abs(W[i, j]) < 1e-14: continue
                n = (1 << c) | (1 << d); f = (x & n) == 0; y = x[f]; sg = (s1[f] + pc(y & ((1 << c) - 1)) + pc(y & ((1 << d) - 1))) & 1; col.append(k[f]); row.append(np.searchsorted(B, y | n)); val.append(W[i, j] * (1 - 2 * sg))
    if one is not None: d = sum(((B >> p) & 1) * one[p] for p in range(Q2 + 1)); row.append(idx); col.append(idx); val.append(d.astype(float))
    return csr_matrix((np.concatenate(val), (np.concatenate(row), np.concatenate(col))), shape=(len(B),) * 2)


def raise_L(B, Q2, M2, N):
    """matrix of L+ from the basis with M to the one with M + 1"""
    B2 = basis(N, Q2, M2 + 2); r, c, v = [], [], []; i = np.arange(len(B)); j = Q2 / 2
    for p in range(Q2):
        f = ((B >> p) & 1 == 1) & ((B >> (p + 1)) & 1 == 0); m = p - j; r.append(np.searchsorted(B2, B[f] ^ (3 << p))); c.append(i[f]); v.append(np.full(f.sum(), sqrt(j * (j + 1) - m * (m + 1))))
    return csr_matrix((np.concatenate(v), (np.concatenate(r), np.concatenate(c))), shape=(len(B2), len(B)))


def levels(N, Q2, V, k=8, M2=None, one=None, L=True):
    """lowest k levels in the sector M (default: smallest possible M): energies, total L of each, vectors, basis"""
    M2 = (N * Q2) % 2 if M2 is None else M2; B = basis(N, Q2, M2); H = matrix(B, Q2, V, one)
    if len(B) < 400: e, u = np.linalg.eigh(H.toarray()); e, u = e[:k], u[:, :k]
    else: e, u = eigsh(H, k=min(k, len(B) - 2), which='SA', v0=np.ones(len(B)), ncv=max(40, 3 * k)); o = np.argsort(e); e, u = e[o], u[:, o]
    l = None
    if L: U = raise_L(B, Q2, M2, N); M = M2 / 2; l = [(-1 + sqrt(1 + 4 * (float(np.sum((U @ u[:, i]) ** 2)) + M * M + M))) / 2 for i in range(u.shape[1])]
    return e, l, u, B


def occupation(u, B, Q2): return np.array([float((u ** 2)[(B >> p) & 1 == 1].sum()) for p in range(Q2 + 1)])


def check():
    for Q2 in (9, 15): V, W = coulomb(Q2), legendre_parts(Q2); print('2Q =', Q2, 'pair energies, formula and integration:', [(Q2 - J, round(V[J], 6), round(W[J], 6)) for J in range(Q2, Q2 - 6, -1)])


if __name__ == '__main__': check()
