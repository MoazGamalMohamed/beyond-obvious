"""core.py OUT.json : from the bank of pairs to the equations of Ginzburg and Landau, and the size of the core of a vortex

All pairs carry the momentum hbar q. An excitation in the direction theta then costs sqrt(x^2 + D^2) +- h, h = hbar v q cos(theta) / 2. The free energy per place (N0 = 1) is
    F(D, q) = D^2 / V + sum over x, theta of [ |x| - E ] - T sum over both signs of [ ln(1 + exp(-(E +- h) / T)) - ln(1 + exp(-(|x| +- h) / T)) ]       with 1 / V = sum tanh(x / 2 T_c) / 2x
series  for small D and q it must become  D^2 [ ln(T / T_c) + X^2 q^2 ] + (b / 2) D^4 ;  the numbers X^2 and b are read off from the full sum
        Formulas (Gorkov 1959): b = 7 zeta(3) / (8 pi^2 T^2),  X^2 = 7 zeta(3) / (48 pi^2) (hbar v / T)^2 in three dimensions
depth   D(T) of the full sum against the root of the short formula near T_c: D^2 = -ln(T / T_c) / b
curves  F(D, 0) of the full sum at T = .9, 1, 1.1: the bowl that turns into a bowl with a hill in its middle
size    xi_0 = hbar v / (pi D(0)) against X at T_c: X / xi_0 = .74
Units: T_c = 1, hbar v = 1, k_B = 1."""
import json, sys
import numpy as np

z3 = sum(1 / k ** 3 for k in range(1, 200000)); W = 400.; R = {}
u = np.linspace(0, np.arcsinh(W / .02), 6001); x = .02 * np.sinh(u); wx = np.gradient(x); wx[0] /= 2; wx[-1] /= 2                       # energies 0 ... W, close together near the sea; both signs of x give the same: factor 2
c, wc = np.polynomial.legendre.leggauss(24); wc = wc / 2; L = lambda y: np.logaddexp(0, y); invV = 2 * (wx * np.where(x > 1e-9, np.tanh(x / 2) / (2 * np.maximum(x, 1e-9)), .25)).sum()


def F(D, q, T):
    E = np.sqrt(x * x + D * D); h = q * c / 2; s = 0.
    for hh, w in zip(h, wc): s += w * 2 * (wx * ((x - E) - T * (L(-(E + hh) / T) + L(-(E - hh) / T) - L(-(x + hh) / T) - L(-(x - hh) / T)))).sum()
    return D * D * invV + s


d = .05; a0 = lambda q, T: (4 * F(d / 2, q, T) / (d / 2) ** 2 - F(d, q, T) / d ** 2) / 3                                                   # coefficient of D^2, the D^4 part taken out
qs = np.array([0., .05, .1, .15, .2, .3, .4, .6, .8, 1.]); A = np.array([a0(q, 1.) for q in qs]); X2 = float(np.polyfit(qs[1:5] ** 2, (A[1:5] - A[0]) / qs[1:5] ** 2, 1)[1]); fX = 7 * z3 / (48 * np.pi ** 2)
b = float(2 * (F(d, 0, 1.) - F(d / 2, 0, 1.) * 4) / (d ** 4 * (1 - 1 / 4))); fb = 7 * z3 / (8 * np.pi ** 2)
print('X^2 %.5f formula %.5f   b %.5f formula %.5f   coefficient of D^2 at T_c %.1e, at T = .9 %.5f (ln .9 = %.5f)' % (X2, fX, b, fb, A[0], a0(0, .9), np.log(.9)))
R['series'] = dict(q=qs.tolist(), a=A.tolist(), X2=X2, fX=float(fX), b=b, fb=float(fb))


def best(T):
    lo, hi = 0., 2.5; g = (5 ** .5 - 1) / 2
    for _ in range(45):
        m, n = hi - g * (hi - lo), lo + g * (hi - lo)
        if F(m, 0, T) < F(n, 0, T): hi = n
        else: lo = m
    return (lo + hi) / 2


rows = [[float(t), float(best(t)), float(np.sqrt(-np.log(t) / fb))] for t in (.05, .3, .5, .7, .8, .9, .95, .98)]; R['depth'] = rows; print('T / T_c, D of the full sum, D of the short formula'); [print('  %.2f  %.4f  %.4f' % tuple(r)) for r in rows]
D0 = rows[0][1]; R['size'] = dict(D0=D0, ratio=float(np.sqrt(X2) * np.pi * D0)); print('D(0) / T_c = %.4f; X / xi_0 = %.4f (tables: .74)' % (D0, R['size']['ratio']))
g = np.linspace(0, 1.2, 25); R['curves'] = dict(D=g.tolist(), T=[.9, 1., 1.1], F=[[float(F(d, 0, t)) for d in g] for t in (.9, 1., 1.1)]); json.dump(R, open(sys.argv[1], 'w'))
