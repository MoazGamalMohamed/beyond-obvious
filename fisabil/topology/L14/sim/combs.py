"""combs.py OUT.json : two combs that do not match, slid one after the other, and electrons that are counted at a gate. Schroedinger's equation in time, and nothing else.

Electrons live on a line in two waves:  H = p^2 / 2 + VA cos 2 pi (x - a) + VB cos 2 pi phi (x - b)
  comb A = the crystal: one valley (a house) in every length 1;   comb B = the field: one valley in every length 1 / phi;   a, b = how far each comb has been slid.
For phi = p/q both combs fit again after q houses. The r lowest bands are full: n = r / q electrons for every house. Three slow slides are followed in time:
  A alone by one house;   B alone by one of its waves (1 / phi houses);   both together by one house.
The electrons that pass a gate are the integral of the current. Nothing about integers, pumps or Chern numbers is put in. Output:
  gaps     for each case: phi, r, the electrons that passed in the three slides, the smallest gap on the way
  film     for two cases: density of the electrons along the line while the combs slide, and the count at the gate
Units: hbar = m = 1, length one house."""
import json, sys, time
from math import pi
import numpy as np

VA, VB, CUT, NK = 12., 1.6, 3, 12                                 # depth of the two waves, plane waves up to CUT x 2 pi, number of Bloch angles
CASES = ((1, 3, 1), (1, 3, 2), (2, 5, 2), (2, 5, 3))                 # p, q, full bands r
soft = lambda u: u - np.sin(2 * pi * u) / 2 / pi                  # a slide that starts and stops gently


class Line:
    def __init__(s, p, q, r, nk=NK, va=VA, vb=VB):
        s.p, s.q, s.r, s.va, s.vb = p, q, r, va, vb; M = CUT * q; j = np.arange(-M, M + 1); s.G = 2 * pi * j / q; s.n = len(j)
        s.k = 2 * pi / q * ((np.arange(nk) + .5) / nk - .5); up = np.eye(s.n, k=-1); s.A = np.linalg.matrix_power(up, q); s.B = np.linalg.matrix_power(up, p)
        s.K = np.array([np.diag((s.G + k)**2 / 2) for k in s.k]).astype(complex); s.V = s.G[None, :, None] + s.k[:, None, None]

    def H(s, a, b):
        V = s.va / 2 * np.exp(-2j * pi * a) * s.A + s.vb / 2 * np.exp(-2j * pi * s.p / s.q * b) * s.B; return s.K + V + V.conj().T

    def gap(s, a=0., b=0.): E = np.linalg.eigvalsh(s.H(a, b)); return E[:, s.r].min() - E[:, s.r - 1].max()

    def slide(s, da, db, T, steps, keep=0, x=None, start=None):
        """slide the combs by da, db in the time T; returns the electrons that passed (all along), the densities on the way (if keep) and the last states"""
        a0, b0, U = start or (0., 0., np.linalg.eigh(s.H(0, 0))[1][:, :, :s.r]); dt = T / steps; every = steps // keep if keep else 0
        cur = lambda U: float((np.abs(U)**2 * s.V).sum()) / len(s.k) / s.q; J, N, out = cur(U), [0.], []                               # current = density of the speeds
        if keep: W = np.exp(1j * np.outer(x, s.G)); rho = lambda: (np.abs(np.einsum('xg,kgn->kxn', W, U))**2).sum((0, 2)) / len(s.k) / s.q; out.append(rho())
        for i in range(steps):                                       # one step: the combs stand where they are in its middle; the current is read three times (Simpson's rule)
            u = soft((i + .5) / steps); E, S = np.linalg.eigh(s.H(a0 + da * u, b0 + db * u)); c = S.conj().transpose(0, 2, 1) @ U; f = np.exp(-.5j * dt * E)[:, :, None]
            m = cur(S @ (f * c)); U = S @ (f * f * c); e = cur(U); N.append(N[-1] + dt / 6 * (J + 4 * m + e)); J = e
            if keep and (i + 1) % every == 0: out.append(rho())
        return np.array(N), out, (a0 + da, b0 + db, U)


def case(c):
    p, q, r = c; L = Line(p, q, r); g = min(L.gap(0, b) for b in np.linspace(0, 1 / p, 25)); n = [float(L.slide(*v)[0][-1]) for v in ((1, 0, 320., 5600), (0, q / p, 960., 6400), (1, 1, 320., 5600))]
    print('phi = %d/%d, n = %d/%d: slide the crystal by one house %+.4f, the field by one wave %+.4f, both by one house %.4f = n %.4f; smallest gap %.2f' % (p, q, r, q, *n, r / q, g), flush=True)
    return dict(p=p, q=q, r=r, crystal=n[0], field=n[1], both=n[2], gap=g)


def film(c, frames=80, dots=20):
    """slide the field by one wave, then the crystal by one house: densities (dots points in every house, one cell), electrons that passed"""
    p, q, r = c; L = Line(p, q, r); x = np.arange(q * dots) / dots; N1, F1, s = L.slide(0, q / p, 960., 6400, frames, x); N2, F2, s = L.slide(1, 0, 320., 5600, frames, x, s); e, f = 6400 // frames, 5600 // frames
    return dict(p=p, q=q, r=r, dots=dots, field=dict(n=N1[::e].round(4).tolist(), rho=np.round(F1, 3).tolist()), crystal=dict(n=N2[::f].round(4).tolist(), rho=np.round(F2, 3).tolist()))


def haste(T): L = Line(1, 3, 2); return [T, float(L.slide(0, 3, T, max(1600, int(T * 6.7)))[0][-1])]


if __name__ == '__main__':
    from multiprocessing import Pool
    t0 = time.time(); R = dict(VA=VA, VB=VB)
    with Pool(int(sys.argv[2]) if len(sys.argv) > 2 else None) as P:
        a, b, c = P.map_async(case, CASES, 1), P.map_async(film, ((1, 3, 1), (1, 3, 2)), 1), P.map_async(haste, (15., 30., 60., 120., 240., 480., 960.), 1); R['gaps'], R['film'], R['haste'] = a.get(), b.get(), c.get()
    print('field slid by one wave in the time T (phi = 1/3, n = 2/3):', ', '.join('%g: %.4f' % tuple(h) for h in R['haste'])); json.dump(R, open(sys.argv[1], 'w')); print('%.0f s' % (time.time() - t0))
