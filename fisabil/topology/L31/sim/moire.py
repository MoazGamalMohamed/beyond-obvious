"""moire.py: tools for all programs of Lecture 31. Two layers of MoTe2 twisted by a small angle; the holes of one spin feel a potential in each layer and can cross from one layer to the other.
Everything repeats with the moire cell. Lengths in nm, energies in meV. Numbers of the material: A. P. Reddy and others, Phys. Rev. B 108, 085117 (2023): V, phi, w, mass, a0."""
import numpy as np

A0, MASS, V, PHI, W = .352, .62, 11.2, np.radians(-91.), -13.3                                               # lattice constant, mass in electron masses, depth and phase of the potential, crossing energy
KIN = 38.09982 / MASS                                                                                       # hbar^2 / 2 m in meV nm^2
COUL = 1439.964                                                                                             # e^2 / 4 pi eps0 in meV nm
R = lambda a: np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]])


class Moire:
    def __init__(self, degrees, cut=4.6):
        self.deg = degrees; self.a = A0 / (2 * np.sin(np.radians(degrees) / 2)); g = 4 * np.pi / (np.sqrt(3) * self.a)
        self.g = [R(np.pi / 3 * j) @ np.array([g, 0.]) for j in range(6)]; self.area = np.sqrt(3) / 2 * self.a ** 2         # six shortest waves of the moire pattern
        self.b1, self.b2 = self.g[0], self.g[1]; self.top = (self.g[0] + self.g[1]) / 3; self.bot = (self.g[0] + self.g[5]) / 3   # corners of the zone: where the band edge of each layer sits
        n = range(-9, 10); self.label = [(i, j) for i in n for j in n if np.linalg.norm(i * self.b1 + j * self.b2) < cut * g]; self.index = {q: k for k, q in enumerate(self.label)}; self.G = np.array([i * self.b1 + j * self.b2 for i, j in self.label]); n = len(self.G)
        D = {(1, 0): 0, (0, 1): 1, (-1, 1): 2, (-1, 0): 3, (0, -1): 4, (1, -1): 5}; self.step = D
        U = np.zeros((2 * n, 2 * n), complex)
        for q, k in self.index.items():
            for d, j in D.items():
                o = self.index.get((q[0] + d[0], q[1] + d[1]))
                if o is not None:                                                                            # potential of the hole: -2 V sum cos(g r + phi) over three directions; the phase has the opposite sign in the other layer
                    s = 1 if j % 2 == 0 else -1; U[o, k] -= V * np.exp(1j * s * -PHI); U[n + o, n + k] -= V * np.exp(1j * s * PHI)
            for d in ((0, 0), (0, 1), (-1, 1)):                                                             # crossing: w (1 + two waves)
                o = self.index.get((q[0] + d[0], q[1] + d[1]))
                if o is not None: U[o, n + k] += W; U[n + k, o] += W
        self.U, self.n = U, n

    def h(self, k):
        t = ((k + self.G - self.top) ** 2).sum(1), ((k + self.G - self.bot) ** 2).sum(1); return self.U + np.diag(KIN * np.concatenate(t))

    def bands(self, k, m=3):
        e, v = np.linalg.eigh(self.h(np.asarray(k, float))); return e[:m], v[:, :m]

    def shift(self, v, i, j):
        """coefficients of the same wave with every G moved by i b1 + j b2 (waves that leave the list are dropped)"""
        o = np.zeros_like(v); src, dst = [], []
        for q, k in self.index.items():
            t = self.index.get((q[0] + i, q[1] + j))
            if t is not None: src.append(k); dst.append(t)
        src, dst = np.array(src), np.array(dst); o[dst] = v[src]; o[self.n + dst] = v[self.n + src]; return o

    def potential(self, r):
        """energy of a resting hole in the two layers and the crossing term at the points r (…, 2)"""
        c = lambda f: -2 * V * sum(np.cos(r @ self.g[j] + f) for j in (0, 2, 4)); return c(-PHI), c(PHI), W * (1 + np.exp(1j * r @ self.g[1]) + np.exp(1j * r @ self.g[2]))
