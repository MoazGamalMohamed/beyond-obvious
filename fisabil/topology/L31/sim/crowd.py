"""crowd.py: tools: N holes of one spin in the lowest moire band of a sheet of N_s cells closed into a torus. They repel each other as charges do (energy e^2 / (4 pi eps0 eps r)). The whole problem is solved exactly inside this band.
Two fluxes through the two holes of the torus shift every momentum (flux = (f1, f2) in flux quanta)."""
import numpy as np
from numba import njit
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import eigsh
from moire import Moire, COUL

SHEET = {12: (4, 2), 21: (5, 1), 27: (6, 3)}                                                                 # corner of the sheet in moire vectors; all three keep the threefold symmetry


@njit(cache=True)
def find(st, x):
    a, b = 0, len(st) - 1
    while a <= b:
        c = (a + b) >> 1
        if st[c] == x: return c
        if st[c] < x: a = c + 1
        else: b = c - 1
    return -1


@njit(cache=True)
def pop(x):
    c = 0
    while x: x &= x - 1; c += 1
    return c


@njit(cache=True)
def fill(st, eps, W, add, sub, ns, count):
    """two passes: count the entries of every column, then write them. W[a, b, i, j]: two holes go from i, j to a, b"""
    n = len(st); ptr = np.zeros(n + 1, np.int64); ind = np.zeros(1 if count else count_all(st, add, sub, ns), np.int32); val = np.zeros(len(ind), np.complex64); m = 0; occ = np.zeros(ns, np.int64)
    for s in range(n):
        x = st[s]; k = 0; d = 0.
        for i in range(ns):
            if x >> i & 1: occ[k] = i; k += 1; d += eps[i]
        first = True
        for p in range(k):
            for q in range(p + 1, k):
                i, j = occ[p], occ[q]; y = x & ~(1 << i) & ~(1 << j); s1 = pop(y >> i) + pop(y >> j); K = add[i, j]
                for a in range(ns):
                    b = sub[K, a]
                    if b <= a or y >> a & 1 or y >> b & 1: continue
                    if a == i and b == j: d += W[a, b, i, j].real; continue
                    z = y | 1 << a | 1 << b; ind[m] = find(st, z); val[m] = W[a, b, i, j] * (1 - 2 * ((s1 + pop(y >> a) + pop(y >> b)) & 1)); m += 1
        ind[m] = s; val[m] = d; m += 1; ptr[s + 1] = m
    return ptr, ind[:m], val[:m]


@njit(cache=True)
def count_all(st, add, sub, ns):
    m = 0; occ = np.zeros(ns, np.int64)
    for x in st:
        k = 0; m += 1
        for i in range(ns):
            if x >> i & 1: occ[k] = i; k += 1
        for p in range(k):
            for q in range(p + 1, k):
                i, j = occ[p], occ[q]; y = x & ~(1 << i) & ~(1 << j); K = add[i, j]
                for a in range(ns):
                    b = sub[K, a]
                    if b > a and not (y >> a & 1) and not (y >> b & 1): m += 1
    return m


@njit(cache=True)
def states(ns, N, add):
    """all ways of putting N holes on ns momenta, with their total momentum"""
    n = 1
    for i in range(N): n = n * (ns - i) // (i + 1)
    K = np.zeros(n, np.int16); st = np.zeros(n, np.int64); x = (1 << N) - 1
    for s in range(n):
        k = 0
        for i in range(ns):
            if x >> i & 1: k = add[k, i]
        K[s] = k; st[s] = x; c = x & -x; r = x + c; x = (((r ^ x) >> 2) // c) | r
    return K, st


class Crowd:
    def __init__(self, ns, N, degrees, eps=10., flux=(0., 0.), cut=3.2, kinetic=1., strength=1.):
        m = self.m = Moire(degrees, cut); p, q = SHEET[ns]; self.ns, self.N = ns, N; T = np.array([[p, q], [p - q, p]])              # the moire vectors make 120 degrees; T2 is T1 turned by 60 degrees
        grid = [(i, j) for i in range(ns) for j in range(ns) if (i * p + j * q) % ns == 0 and (i * (p - q) + j * p) % ns == 0]; assert len(grid) == ns   # k = (i b1 + j b2) / ns with exp(i k T) = 1
        self.grid = grid; pos = {g: k for k, g in enumerate(grid)}; self.add = np.array([[pos[(a[0] + b[0]) % ns, (a[1] + b[1]) % ns] for b in grid] for a in grid]); self.sub = np.array([[pos[(a[0] - b[0]) % ns, (a[1] - b[1]) % ns] for b in grid] for a in grid])
        TI = np.linalg.inv(T.astype(float)); df = TI @ np.array(flux); B = np.array([m.b1, m.b2]); self.k = np.array([(g[0] / ns + df[0]) * m.b1 + (g[1] / ns + df[1]) * m.b2 for g in grid])   # shifted momenta: k T_j = 2 pi (integer + flux_j)
        E, u = zip(*[m.bands(k, 1) for k in self.k]); self.eps = np.array([e[0] for e in E]) * kinetic; self.eps -= self.eps.mean(); self.u = u = np.array([x[:, 0] for x in u]); r = 3
        lab = [(i, j) for i in range(-r, r + 1) for j in range(-r, r + 1) if np.linalg.norm(i * m.b1 + j * m.b2) < 2.7 * np.linalg.norm(m.b1)]; where = {g: k for k, g in enumerate(lab)}
        S = np.stack([np.stack([m.shift(u[k], *g) for k in range(ns)]) for g in lab]); lam = np.zeros((len(lab), ns, ns), complex); Q = np.zeros((len(lab), ns, ns))
        for x, g in enumerate(lab):                                                                          # lam[G, a, i] = <u_a| exp(i (k_a - k_i + G) r) |u_i>: coefficient of a at g + G times coefficient of i at g
            lam[x] = np.einsum('ap,ip->ai', u.conj(), S[x]); d = self.k[:, None] - self.k[None] + g[0] * m.b1 + g[1] * m.b2; Q[x] = np.linalg.norm(d, axis=-1)
        self.lam, self.lab, self.Q, self.where = lam, lab, Q, where; self.W = self.pairs(np.where(Q > 1e-9, 2 * np.pi * COUL / eps * strength / np.maximum(Q, 1e-9), 0) / (ns * m.area))
        self.corners = [pos[g] for g in ((0, 0), (ns // 3, ns // 3), (2 * ns // 3, 2 * ns // 3)) if g in pos]; K, st = states(ns, N, self.add); self.sector = [st[K == k] for k in range(ns)]

    def pairs(self, vq):
        """matrix of a pair energy whose Fourier transform (over the area) is vq[G, a, i]: two holes go from i, j to a, b"""
        ns, lam = self.ns, self.lam; W = np.zeros((ns,) * 4, complex); G = np.array(self.grid)
        for i in range(ns):
            for j in range(ns):
                K = self.add[i, j]
                for a in range(ns):
                    b = self.sub[K, a]; g0 = (G[i] + G[j] - G[a] - G[b]) // ns; w = 0
                    for x, g in enumerate(self.lab):
                        o = self.where.get((g0[0] - g[0], g0[1] - g[1]))
                        if o is not None and vq[x, a, i]: w += vq[x, a, i] * lam[x, a, i] * lam[o, b, j]
                    W[a, b, i, j] = w
        return (W - W.transpose(0, 1, 3, 2)).astype(np.complex64)

    def matrix(self, K):
        st = self.sector[K]; ptr, ind, val = fill(st, self.eps, self.W, self.add, self.sub, self.ns, False); return csr_matrix((val, ind, ptr), shape=(len(st),) * 2)

    def low(self, K, k=4, vec=False):
        A = self.matrix(K); r = eigsh(A.conj(), k, which='SA', return_eigenvectors=vec, tol=1e-6, ncv=max(24, 3 * k)); return (np.sort(r)) if not vec else (r[0][np.argsort(r[0])], r[1][:, np.argsort(r[0])])

    def occupation(self, K, v):
        st = self.sector[K]; return np.array([(abs(v) ** 2)[(st >> i & 1) == 1].sum() for i in range(self.ns)])

    def structure(self, K, v):
        """S(q) = < rho(-q) rho(q) > / N of the projected density for every allowed q (first the smallest vector of each class), without the exchange-free part of a single hole"""
        one = Crowd.__new__(Crowd); one.__dict__.update(self.__dict__); out = []; keep = self.eps
        for q in range(1, self.ns):
            i0 = 0; best = None
            for x, g in enumerate(self.lab):                                                               # the vector k_q + G of smallest length
                d = self.k[q] - self.k[0] + g[0] * self.m.b1 + g[1] * self.m.b2; best = min(best or (9e9, 0, 0), (round(float(d @ d), 6), g[0], g[1]))
            D = self.k[q] - self.k[0] + best[1] * self.m.b1 + best[2] * self.m.b2; vq = np.zeros_like(self.Q); size = np.zeros(self.ns)
            for x, g in enumerate(self.lab):
                d = self.k[:, None] - self.k[None] + g[0] * self.m.b1 + g[1] * self.m.b2; hit = np.linalg.norm(d - D, axis=-1) < 1e-6; vq[x][hit] = 1; vq[x][np.linalg.norm(d + D, axis=-1) < 1e-6] = 1
                a, i = np.nonzero(hit); size[i] += abs(self.lam[x, a, i]) ** 2
            one.W = one.pairs(vq); one.eps = size; A = one.matrix(K); out.append((float(np.linalg.norm(D)), float((v.conj() @ (A.conj() @ v)).real / self.N)))
        return out
