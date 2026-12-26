"""contest.py OUT.json : the field against the crystal. One sheet, a fixed field, and a crystal that grows from nothing.

  H = (p + e A)^2 / 2 m + V0 [cos 2 pi x + cos 2 pi y],      flux through one house phi = p / q (in units of h / e)
V0 = 0: Landau's ladder. V0 large: narrow bands of the crystal, each cut into q parts by the field (the butterfly). No Peierls clocks here: this is the full equation, so it also tests them.
Basis: Landau levels n = 0 ... NL - 1. A wave exp(i G r) of the crystal acts on the turning of the electron (matrix D) and on the centre of its circle; the centres of the houses in x and y
do not commute, for phi = p / q they are clock and shift matrices of size p with two angles. Output:
  phi = 1/3: energies of the lowest bands against V0, places where a gap closes, whole numbers (C, s) of the gaps before and after from counting electrons at neighbouring fields
  deep crystal: the gaps of the full equation over those of Harper's equation, for some fractions
Units: hbar = m = 1, length one house; energies are given in units of ER = pi^2 / 2 (an electron whose wave fits twice into a house)."""
import json, sys, time
from math import pi
import numpy as np
from scipy.linalg import expm
from butterfly import bands

ER = pi**2 / 2


class Field:
    def __init__(s, p, q, NL, nk=9):
        s.p, s.q, s.NL = p, q, NL; phi = p / q; s.w = 2 * pi * phi; l = 1 / np.sqrt(2 * pi * phi); n = NL + 60; a = np.diag(np.sqrt(np.arange(1, n)), 1)
        z = 2 * pi * l / np.sqrt(2); s.Dx = expm(1j * z * (a + a.T))[:NL, :NL]; s.Dy = expm(z * (a - a.T))[:NL, :NL]        # exp(i G eta) for G along x and along y
        th = 2 * pi * q / p; c = np.diag(np.exp(1j * th * np.arange(p))); h = np.eye(p, k=-1) + np.eye(p, k=p - 1) if p > 1 else np.eye(1); s.c, s.h = c, h
        k = 2 * pi * np.arange(nk) / nk; s.k = [(x, y) for x in k for y in k]; s.K = np.kron(np.diag(s.w * (np.arange(NL) + .5)), np.eye(p))
        s.X, s.Y = np.kron(s.Dx, s.c), np.kron(s.Dy, s.h)

    def E(s, V0, top=8, k=None):
        """the lowest levels for all pairs of angles; one level = one sub-band = 1 / q electrons for every house"""
        out = []
        for x, y in (k or s.k): V = V0 / 2 * (np.exp(1j * x / s.p) * s.X + np.exp(1j * y / s.p) * s.Y); out.append(np.linalg.eigvalsh(s.K + V + V.conj().T)[:top])
        return np.array(out)


def edges(E): return np.stack([E.min(0), E.max(0)], 1)


def numbers(V0, r, near=((3, 10), (4, 11), (5, 14), (4, 13))):
    """C and s of the gap over r full sub-bands at phi = 1/3: count the electrons under it at 1/3 and at neighbouring fields; n = C phi + s"""
    b = edges(Field(1, 3, 60, 12).E(V0, r + 1)); g = b[r, 0] - b[r - 1, 1]; mu = b[r - 1, 1] + g * np.linspace(.1, .9, 9); x, y = [1 / 3], [r / 3]
    for p, q in near:
        E = Field(p, q, 60, 4).E(V0, 8 * p); N = np.array([(E < m).sum(1) for m in mu]); same = [n for n in N if np.ptp(n) == 0]                  # a level of the gap that stays free of states for all angles
        if same: v, c = np.unique([n[0] for n in same], return_counts=True); x.append(p / q); y.append(v[c.argmax()] / q)
    C, s = np.polyfit(x, y, 1); return float(C), float(s), len(x), float(abs(np.polyval((C, s), x) - y).max())


def closing(r, lo, hi):
    """strength of the crystal at which the gap over r sub-bands closes (phi = 1/3)"""
    from scipy.optimize import minimize_scalar
    F = Field(1, 3, 60, 12); k = F.k
    g = lambda v: (lambda E: (E[:, r] - E[:, r - 1]).min())(F.E(v, r + 1, k)); m = minimize_scalar(g, bounds=(lo, hi), method='bounded', options=dict(xatol=1e-4)); return float(m.x), float(m.fun)


if __name__ == '__main__':
    t0 = time.time(); R = {}; F = Field(1, 3, 60, 12); V = np.linspace(0, 2.4, 61) * ER; B = np.array([edges(F.E(v, 5)) for v in V])
    R['fan'] = dict(p=1, q=3, V=(V / ER).round(4).tolist(), bands=(B / ER).round(5).tolist())
    R['close'] = {}
    for r, lo, hi in ((2, .9, 1.2), (3, .25, .45)): v, g = closing(r, lo * ER, hi * ER); R['close'][str(r)] = v / ER; print('phi = 1/3: the gap over %d sub-bands closes at V0 = %.3f ER (gap left %.1e ER)   %.0f s' % (r, v / ER, g / ER, time.time() - t0), flush=True)
    R['numbers'] = []
    for r, v in ((1, .2), (1, 2.), (2, .4), (2, 2.), (3, .15), (3, .8)): C, s, n, e = numbers(v * ER, r); R['numbers'].append([r, v, C, s]); print('gap over %d sub-bands, V0 = %.2f ER: C = %.4f, s = %.4f (from %d fields, largest miss %.1e)   %.0f s' % (r, v, C, s, n, e, time.time() - t0), flush=True)
    R['deep'] = []                                                  # Peierls' rule: gaps of the full equation against Harper's, in units of the whole width
    for v in (2., 4., 8.):
        row = [v]
        for p, q in ((1, 3), (2, 5)):
            b = edges(Field(p, q, 110 if v > 3 else 70, 8 if p == 1 else 4).E(v * ER, q)); h = np.sort(-bands(p, q).ravel()).reshape(-1, 2); f = lambda b: (b[1:, 0] - b[:-1, 1]) / (b[-1, 1] - b[0, 0]); row.append([f(b).round(4).tolist(), f(h).round(4).tolist()])
        R['deep'].append(row); print('V0 = %g ER: gaps over the whole width, full equation / Harper:' % v, *['%s / %s' % tuple(x) for x in row[1:]], '  %.0f s' % (time.time() - t0), flush=True)
    json.dump(R, open(sys.argv[1], 'w'))
