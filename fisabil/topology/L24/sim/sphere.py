"""sphere.py OUT.json : the same pump in a weak field, one electron at a time (step 3 of Lecture 24)

A Weyl point with the speed v, energy of the upper cone eps = hbar v k. Units hbar = v = e = 1. The curvature of the upper cone is F = - chi k / (2 k^3) (that of the lower, filled cone runs out of a tap: + chi).
Equations of motion of an electron, charge -e (Lectures 7 and 17, now with both fields):
    r' = d eps/dk - k' x F,      k' = - E - r' x B
Solved for k' :  (1 + B.F) k' = - E - v x B - (E.B) F,   v = d eps/dk;   and 1 + B.F is the number of states in a unit cell of position and momentum, in units of 1/(2 pi)^3.
The filled ball k < k_F of the upper cone is followed: every point of its surface moves by k' alone (Runge and Kutta). The number of electrons inside is the integral of (1 + B.F) / (2 pi)^3.
Formula (step 3): dn/dt = chi E.B / (4 pi^2) for every angle between E and B, whatever k_F is, with or without the energy -m.B of the turning electron (its orbital moment)."""
import json, sys
import numpy as np

pi = np.pi


def flow(k, chi, E, B, moment):
    r = np.linalg.norm(k, axis=-1, keepdims=True); n = k / r; F = -chi * n / 2 / r ** 2; v = n.copy()
    if moment: b = (n @ B)[..., None]; v = v + chi / 2 * (B - 2 * b * n) / r ** 2                                # energy k + chi B.k / (2 k^2)
    return (-E - np.cross(v, B) - (E @ B) * F) / (1 + (F @ B)[..., None])


def number(k, dk1, dk2, w, chi, B):
    """electrons inside the surface k(u, phi): volume and the part B.F, both as integrals over the surface"""
    S = np.cross(dk1, dk2); r = np.linalg.norm(k, axis=-1); V = (k * S).sum(-1) / 3; Z = -chi / 2 * (k @ B) * (k * S).sum(-1) / r ** 3; return float(((V + Z) * w).sum() / (2 * pi) ** 3)


def follow(chi, E, B, kF=1., T=1., steps=200, moment=False, nu=24, nf=48, d=1e-4):
    x, wx = np.polynomial.legendre.leggauss(nu); f = np.arange(nf) * 2 * pi / nf; U, P = np.meshgrid(x, f, indexing='ij'); W = np.repeat(wx[:, None], nf, 1) * 2 * pi / nf
    at = lambda u, p: kF * np.stack([np.sqrt(1 - u * u) * np.cos(p), np.sqrt(1 - u * u) * np.sin(p), u], -1); h = d * (1 - U ** 2)                       # five neighbouring starts give the two edges of every piece of surface
    K = np.stack([at(U, P), at(U + h, P), at(U - h, P), at(U, P + d), at(U, P - d)]); out = []; dt = T / steps
    for j in range(steps + 1):
        if j % (steps // 10) == 0: out.append([j * dt, number(K[0], (K[3] - K[4]) / 2 / d, (K[1] - K[2]) / 2 / h[..., None], W, chi, B)])
        a = flow(K, chi, E, B, moment); b = flow(K + dt / 2 * a, chi, E, B, moment); c = flow(K + dt / 2 * b, chi, E, B, moment); e = flow(K + dt * c, chi, E, B, moment); K = K + dt / 6 * (a + 2 * b + 2 * c + e)
    return np.array(out)


if __name__ == '__main__':
    rows = []
    for chi, ang, kF, mo in ((1, 0, 1., 0), (1, 60, 1., 0), (1, 90, 1., 0), (1, 180, 1., 0), (-1, 0, 1., 0), (1, 30, 1.6, 0), (1, 0, 1., 1), (-1, 45, 1.3, 1)):
        B = .3 * np.array([0, 0, 1.]); E = .25 * np.array([np.sin(np.radians(ang)), 0, np.cos(np.radians(ang))]); o = follow(chi, E, B, kF, moment=bool(mo)); r = np.polyfit(o[:, 0], o[:, 1], 1)[0]; f = chi * (E @ B) / 4 / pi ** 2
        rows.append(dict(chi=chi, angle=ang, kF=kF, moment=mo, n0=o[0, 1], t=o[:, 0].tolist(), added=(o[:, 1] - o[0, 1]).tolist(), rate=float(r), formula=float(f)))
        print('chi %+d  angle %3d  k_F %.1f  moment %d : n(0) / (k_F^3 / 6 pi^2) = %.6f,  rate %.7f  formula %.7f' % (chi, ang, kF, mo, o[0, 1] / (kF ** 3 / 6 / pi ** 2), r, f))
    json.dump(dict(rows=rows), open(sys.argv[1], 'w'))
