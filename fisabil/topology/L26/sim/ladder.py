"""ladder.py OUT.json : the levels in the middle of a vortex, when the pairs turn M times on a circle round it

A pair of the electron part u and the hole part v shares the turns of the pairs: u ~ e^{i (j + M/2) theta}, v ~ e^{i (j - M/2) theta}. Both must close after one round, so j + M/2 is a whole number:
M even: j = 0, +-1, +-2 ...;   M odd: j = +-1/2, +-3/2 ...
    s      pairs with opposite arrows, one vortex:        M = 1
    p + ip the pairs turn with the direction (1) and round the vortex (+-1):  M = 2 or 0;  without a vortex M = 1
Every circle j is solved on its own in the functions of Bessel (disc of radius RD):   H = [[p^2 - 1, P], [P+, 1 - p^2]],   s: P = D(r) e^{i n theta},   p + ip: P = half of {D(r) e^{i n theta}, p_x + i p_y}.
D(r) = D0 tanh(r / X). Energies in units of the depth of the sea E_F (h^2 k^2 / 2m = k^2), lengths in 1 / k_F.
Printed: the levels whose electron sits in the vortex, divided by their step."""
import json, sys
import numpy as np
from scipy.special import jv, jn_zeros

RD, D0, KMAX = 70., .25, 2.2; X = 2 / D0 / np.pi * 1.0; r = (np.arange(2800) + .5) * RD / 2800; h = r[1] - r[0]; prof = lambda n: D0 * (np.tanh(r / X) if n else np.ones_like(r))


def J(l, x): return jv(abs(l), x) * ((-1) ** l if l < 0 else 1)


def basis(l):
    z = jn_zeros(abs(l), 90); z = z[z / RD < KMAX]; k = z / RD; return k, np.sqrt(2) / (RD * abs(jv(abs(l) + 1, z)))


def circle(kind, n, two_j):
    """levels E > 0 or all of the circle with j = two_j / 2, and the share of each level at r < 15"""
    M = n + (kind == 'p'); l, lv = (two_j + M) // 2, (two_j - M) // 2; assert (two_j + M) % 2 == 0
    k, N = basis(l); q, Q = basis(lv); u = N[:, None] * J(l, np.outer(k, r)); v = Q[:, None] * J(lv, np.outer(q, r)); w = r * h * prof(n)
    if kind == 's': P = (u * w) @ v.T
    else: P = 1j / 2 * ((u * w) @ (q[:, None] * Q[:, None] * J(lv + 1, np.outer(q, r))).T + (k[:, None] * N[:, None] * J(l - 1, np.outer(k, r)) * w) @ v.T)
    H = np.block([[np.diag(k * k - 1), P], [P.conj().T, np.diag(1 - q * q)]]); E, c = np.linalg.eigh(H); g = (r < 15) * r * h
    a, b = c[:len(k)].T @ u, c[len(k):].T @ v; return E, ((abs(a) ** 2 + abs(b) ** 2) * g).sum(1), a, b


if __name__ == '__main__':
    R = {}
    for name, kind, n in (('s, one vortex', 's', 1), ('p + ip, one vortex', 'p', 1), ('p + ip, one vortex the other way', 'p', -1)):
        M = n + (kind == 'p'); rows = []
        for tj in range(M % 2, 12, 2):
            E, s, _, _ = circle(kind, n, tj); i = [m for m in range(len(E)) if s[m] > .6 and abs(E[m]) < .97 * D0]; rows += [(tj / 2, float(E[m]), float(s[m])) for m in i]
        rows.sort(); print(name, [(a, round(e, 5), round(s, 2)) for a, e, s in rows][:9])
