"""ladder.py OUT.json : a crystal with two Weyl points in a magnetic field along the line that joins them (step 1 of Lecture 24)

The building of Lecture 23 (J = 1): the drain (chi = -1) sits at k_z = +K, the tap (chi = +1) at k_z = -K, cos K = (J^2 - t1^2 - t2^2) / (2 t1 t2). Field B along +z, flux phi (in units of h/e) through every cell.
The levels are those of the full crystal (a matrix of 4 q rows for phi = 1/q). Formulas:
    a slice of fixed k_z is a cone with the mass m(k_z) = J - |t1 + t2 exp(i k_z)|, so
    level zero    E_0 = m(k_z), near a point  E_0 = - chi hbar v_z (k_z - k_0) : one direction only
    other levels  E_N = +- sqrt(m^2 + 2 N (hbar v / l)^2),   1 / l^2 = 2 pi phi,   v = s, N = 1, 2, ...
    residents     one state for every flux quantum and every k_z; filled levels per cell n = C phi + 2 (Lecture 14), C = -1 between the points (through k_z = pi) and 0 outside.
On a lattice the field also lifts the weak bridge a little, t1 -> t1 + pi phi t3 (mean of t3 k^2 / 2 in the lowest level), which moves the crossings by an amount proportional to phi; the slopes and the ladder are compared for phi -> 0."""
import json, sys
import numpy as np
from model import *

pi = np.pi; J = 1.; s, t1, t2, t3 = P['s'], P['t1'], P['t2'], P['t3']; K = float(np.arccos((J ** 2 - t1 ** 2 - t2 ** 2) / (2 * t1 * t2))); VZ = t1 * t2 * np.sin(K) / J
mass = lambda kz, phi=0.: J - abs(t1 + pi * phi * t3 + t2 * np.exp(1j * np.asarray(kz)))


def levels(q, kz, kx=0., ky=0.):
    kz = np.asarray(kz, float); return np.linalg.eigh(in_field(building(J), q, np.stack([0 * kz + kx, 0 * kz + ky, kz], -1)))


def zero(q, kz):
    """energies, and the number of the level zero: the arrow points down everywhere, the two rooms are in the combination with the lower energy, and it is the state of this kind nearest to m(k_z)"""
    E, u = levels(q, kz); T = t1 + pi / q * t3 + t2 * np.exp(-1j * np.asarray(kz)); w = np.stack([0 * T, 1 + 0 * T, 0 * T, -np.exp(-1j * np.angle(T))], -1) / 2 ** .5
    a = (abs(np.einsum('ka,kxan->kxn', w.conj(), u.reshape(len(E), q, 4, -1))) ** 2).sum(1); n = np.where(a > .85, abs(E - mass(kz, 1 / q)[:, None]), 9.).argmin(1); return E, n, a[np.arange(len(E)), n]


def crossing(q, side):
    """the place near side * K where the level zero passes the energy of the points, and its slope there (secant steps on the exact levels)"""
    def f(k): E, n, a = zero(q, [k]); return E[0, n[0]]
    u = t1 + pi / q * t3; a = side * float(np.arccos((J ** 2 - u ** 2 - t2 ** 2) / (2 * u * t2))); b = a + .02; fa, fb = f(a), f(b)
    for _ in range(30):
        if abs(fb) < 1e-13 or fa == fb: break
        a, b, fa = b, b - fb * (b - a) / (fb - fa), fb; fb = f(b)
    d = 1e-3; return b, (f(b + d) - f(b - d)) / 2 / d


if __name__ == '__main__':
    q = 24; kz = np.linspace(-pi, pi, 193); E, n, a = zero(q, kz); i = np.arange(len(kz)); near = abs(kz) < 2.6; print('flux 1/24, level zero for |k_z| < 2.6: smallest share of the pure state %.4f, largest distance from m(k_z) %.4f' % (a[near].min(), abs(E[i, n] - mass(kz, 1 / q))[near].max()))
    z = np.linspace(-pi, pi, 13); F = (np.linalg.eigvalsh(in_field(building(J), q, np.stack([0 * z, 0 * z, z], -1))) < 0).sum(1); C = [round(chern(sheet(building(J), 2, k), 2)) for k in z]; print('Chern numbers of slices from k_z = -pi to pi', C, '\n  filled levels per cell: C phi + 2 =', [round(2 + c / q, 4) for c in C], '\n  counted                      ', (F / q).round(4).tolist())
    g = np.stack(np.meshgrid(np.linspace(0, 2 * pi, 7), np.linspace(0, 2 * pi, 7), [-1.2], indexing='ij'), -1).reshape(-1, 3); e = np.sort(abs(np.linalg.eigvalsh(in_field(building(J), q, g))), 1)[:, 0]; print('width of the level zero over the whole plane %.1e' % np.ptp(e)); T = []
    for p in (12, 16, 24, 32, 48, 64, 96, 128):
        kt, vt = crossing(p, -1); kd, vd = crossing(p, 1); e = levels(p, [kt])[0][0]; e = np.delete(e, abs(e).argmin()); up, dn = e[e > 0].min(), -e[e < 0].max(); u = t1 + pi / p * t3; v = u * t2 * np.sin(np.arccos((J ** 2 - u ** 2 - t2 ** 2) / (2 * u * t2))) / J
        T.append([1 / p, kt, vt, kd, vd, v, up, dn, s * (4 * pi / p) ** .5]); print('flux 1/%-3d: tap at %.4f, slope %.4f; drain at %.4f, slope +%.4f (formula %.4f); first other levels +%.4f, -%.4f, their mean / formula %.4f' % (p, kt, vt, kd, vd, v, up, dn, (up * dn) ** .5 / T[-1][-1]))
    x = np.array([[t[0], (t[6] * t[7]) ** .5 / t[8]] for t in T[-4:]]); print('for a field that goes to zero: mean of the first two levels / formula %.4f;  slope %.4f (formula %.4f)' % (np.polyfit(x[:, 0], x[:, 1], 2)[-1], np.polyfit(x[:, 0], [t[4] for t in T[-4:]], 2)[-1], VZ))
    k = E.shape[1] // 2; W = E[:, k - 9:k + 9]; json.dump(dict(q=q, kz=kz.tolist(), E=W.round(4).tolist(), zero=mass(kz, 1 / q).round(5).tolist(), C=C, filled=F.tolist(), K=K, vz=float(VZ), table=T), open(sys.argv[1], 'w'))
