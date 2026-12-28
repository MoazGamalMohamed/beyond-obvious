"""axis.py OUT.json : a source above a sink, kept apart by the turning eigenvalue (a Dirac semimetal).

Na3Bi near its centre, four states: |s,1/2>, |p,3/2>, |s,-1/2>, |p,-3/2> with a three-fold axis along z.  Numbers of the published calculation (Wang 2012, table of the k.p model): energies in eV, lengths in Angstrom.
 (a) levels along the axis; (b) flux of the Berry curvature through a small sphere round the crossing for each half (spin up, spin down) by plaquettes;
 (c) random extra terms, constant and linear in k_z, that obey the turn, time reversal and inversion, against terms that obey only time reversal and inversion: gap near the axis."""
import json
import sys
import numpy as np
from scipy.optimize import minimize
from crystal import average, group, chern, s0, sx, sy, sz, kron

M0, M1, M2, C0, C1, C2, A = -.08686, 10.6424, 10.3610, -.06382, 8.7536, -8.4008, 2.4598; J = np.array([.5, 1.5, -.5, -1.5])


def H(kx, ky, kz, turned=True):
    """eps + M tau_z + A (k_x s_z tau_x - k_y tau_y); order (s up, p up, s down, p down). M < 0 at the centre: the bands are inverted"""
    k2 = kx ** 2 + ky ** 2; e = C0 + C1 * kz ** 2 + C2 * k2; m = M0 + M1 * kz ** 2 + M2 * k2; return e * np.eye(4) + m * kron(s0, sz) + A * (kx * kron(sz, sx) - ky * kron(s0, sy))


def flux(block, kc, r=.01, n=40):
    t = np.linspace(1e-3, np.pi - 1e-3, n); f = 2 * np.pi * np.arange(n) / n; F = np.zeros((n, n, 2, 1), complex)
    for i, a in enumerate(t):
        for j, b in enumerate(f): F[i, j] = np.linalg.eigh(H(r * np.sin(a) * np.cos(b), r * np.sin(a) * np.sin(b), kc + r * np.cos(a))[block:block + 2, block:block + 2])[1][:, :1]
    d = lambda a, b: np.einsum('ijna,ijna->ij', a.conj(), b); x = F[1:]; o = F[:-1]; y = np.roll(F, -1, 1); return float(-np.angle(d(o, x) * d(x, y[1:]) * d(y[1:], y[:-1]) * d(y[:-1], o)).sum() / 2 / np.pi)


if __name__ == '__main__':
    kc = float(np.sqrt(-M0 / M1)); K = np.linspace(-.16, .16, 81); R = dict(kc=kc, k=K.tolist(), levels=[np.linalg.eigvalsh(H(0, 0, z)).tolist() for z in K], flux={n: [flux(b, s * kc) for s in (-1, 1)] for n, b in (('up', 0), ('down', 2))}); print('crossing at', kc, '1/A; flux of each half through a sphere at -kc, +kc:', R['flux'])
    # symmetries that act on the four states: turn by 120 degrees, time reversal, inversion (s even, p odd)
    turn = np.diag(np.exp(-2j * np.pi / 3 * J)); T = kron(1j * sy, s0); P = kron(s0, sz); o = np.eye(1, dtype=int); rng = np.random.default_rng(28); R['rand'] = []
    full = group([(o, turn, False), (-o, T, True), (-o, P, False)]); less = group([(-o, T, True), (-o, P, False)])
    def rand(G):
        """V(kz) = V0 + kz V1, averaged over G; g = -1 turns kz round"""
        a = [(lambda x: (x + x.conj().T) / 2)(rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4))) for _ in 'ab']; return [sum((1 if q == 0 else g[0, 0]) * U @ (a[q].conj() if an else a[q]) @ U.conj().T for g, U, an in G) / len(G) for q in (0, 1)]
    for t in range(10):
        r = []
        for G in (full, less):
            v = rand(G); f = lambda k: (lambda e: e[2] - e[1])(np.linalg.eigvalsh(H(*k) + .015 * (v[0] + 10 * k[2] * v[1])))
            r.append(min(float(minimize(f, x, method='Nelder-Mead', options=dict(xatol=1e-9, fatol=1e-13, maxiter=4000, maxfev=4000)).fun) for z in (.06, .09, .12) for x in ([1e-3, 0, z], [.02, .02, z])))
        R['rand'].append(r); print('gap in eV: with the turn %.1e, without %.1e' % tuple(r))
    json.dump(R, open(sys.argv[1], 'w'))
