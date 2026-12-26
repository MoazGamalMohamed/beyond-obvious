"""bragg.py OUT.json : what does the first whole number count? A sheet whose bridges upwards are weaker, tu < t.

With tu = 0 the sheet is a set of separate rows: E = - 2 t cos(kappa), no gaps. The field's wave of strength tu kicks the electron by 2 pi phi at a time. A gap needs an electron thrown from kappa_F back to - kappa_F.
If this takes C kicks from the field's comb (and s from the comb of the houses) then 2 kappa_F = 2 pi (C phi + s): Bragg's law with two gratings, and n = kappa_F / pi = C phi + s electrons in every house.
The prediction to be tested: the gap (C, s) opens like tu^|C|,
  gap = 2 tu^|C| / product over j = 1 ... |C| - 1 of |E(kappa_F) - E(kappa_F - 2 pi phi j sign C)|      (perturbation theory of order |C|)
Output for phi = 3/11: for |C| = 1 ... 5 the gap of Harper's equation against tu / t up to tu = t, the prediction, and the slope of the numbers at small tu. Energies in units of t."""
import json, sys
from math import cos, pi, prod
import numpy as np
from gaps import rule

P, Q = 3, 11


def edges(p, q, tu):
    """edges of the bands of Harper's equation with bridges 1 to the side and tu upwards: cos(q kx) + tu^q cos(q ky) runs between its two ends"""
    def e(kx, ky): m = np.arange(q); H = np.diag(-2 * tu * np.cos(2 * pi * p * m / q + ky)).astype(complex); H[m[:-1], m[1:]] = H[m[1:], m[:-1]] = -1; H[0, -1] -= np.exp(-1j * q * kx); H[-1, 0] -= np.exp(1j * q * kx); return np.linalg.eigvalsh(H)
    a = np.array([e(x, y) for x in (0, pi / q) for y in (0, pi / q)]); return a.min(0), a.max(0)


if __name__ == '__main__':
    T = np.geomspace(.06, 1, 15); R = dict(p=P, q=Q, tu=T.tolist(), gaps=[]); lo, hi = zip(*[edges(P, Q, u) for u in T]); lo, hi = np.array(lo), np.array(hi)
    for r in range(1, Q):
        C, s = rule(P, Q, r)
        if r > Q // 2: continue
        g = lo[:, r] - hi[:, r - 1]; kF = pi * r / Q; E = lambda k: -2 * cos(k); theory = 2 / prod(abs(E(kF) - E(kF - 2 * pi * P / Q * j * np.sign(C))) for j in range(1, abs(C))); slope = float(np.polyfit(np.log(T[:4]), np.log(g[:4]), 1)[0])
        R['gaps'].append(dict(r=r, C=C, s=s, gap=g.tolist(), front=float(theory), slope=slope)); print('phi = %d/%d, %d bands full: C = %+d, s = %+d; gap grows like tu^%.3f; first point over prediction %.3f; at tu = t the gap is %.4f' % (P, Q, r, C, s, slope, g[0] / (theory * T[0]**abs(C)), g[-1]))
    json.dump(R, open(sys.argv[1], 'w'))
