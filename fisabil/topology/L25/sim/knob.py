"""knob.py OUT.json : what turns the bridge t and the bank D between two rooms? A third room in the middle that sits on a superconductor

The two outer rooms hold only electrons with the arrow up. The middle room has one level (height z above the sea) for both arrows, joined to a superconductor with gap G:
    H = sum over arrows z d_s+ d_s + G (d_up+ d_dn+ + h.c.) + sum over i = 1, 2 of [ a_i c_i+ d_up + b_i c_i+ d_dn + h.c. ],     a_i keeps the arrow, b_i turns it (b_1 = -b_2 = b: the turn on the way in and on the way out are opposite)
Exact 16 x 16 matrix of all occupations. For weak links the four lowest states are the two rooms with a bridge t and a bank D. Formulas (second order in the links):
    t = (a^2 - b^2) z / (z^2 + G^2),   D = 2 a b G / (z^2 + G^2)      so that t = D at one height z of the middle level
Energies in units of G."""
import json, sys
import numpy as np

N = 4; c = []                                                                       # modes: 0 room 1, 1 middle up, 2 middle down, 3 room 2
for j in range(N):
    m = np.zeros((16, 16))
    for s in range(16):
        if s >> j & 1: m[s ^ (1 << j), s] = (-1) ** bin(s & ((1 << j) - 1)).count('1')
    c.append(m)
P = np.array([bin(s).count('1') % 2 for s in range(16)]); dg = lambda m: m.T


def low(z, a, b, G=1.):
    H = z * (dg(c[1]) @ c[1] + dg(c[2]) @ c[2]); T = G * dg(c[1]) @ dg(c[2]) + a * dg(c[0]) @ c[1] + b * dg(c[0]) @ c[2] + a * dg(c[3]) @ c[1] - b * dg(c[3]) @ c[2]; H = H + T + T.T
    shift = [a * a + b * b, a * a + b * b]                                          # the links also move the two outer levels a little: this is taken back below by a small price e of both rooms
    def even_odd(e):
        K = H + e * (dg(c[0]) @ c[0] + dg(c[3]) @ c[3]); return [np.linalg.eigvalsh(K[np.ix_(P == p, P == p)]) for p in (0, 1)]
    # the two rooms are at the sea level when the two lowest even states are as close as possible
    lo, hi = -1., 1.; g = (5 ** .5 - 1) / 2; f = lambda e: (lambda E: E[0][1] - E[0][0])(even_odd(e))
    for _ in range(60):
        x, y = hi - g * (hi - lo), lo + g * (hi - lo)
        if f(x) < f(y): hi = y
        else: lo = x
    e = (lo + hi) / 2; E = even_odd(e); return e, (E[0][1] - E[0][0]) / 2, (E[1][1] - E[1][0]) / 2, E[1][0] - E[0][0]     # price, D, t, odd - even


rows = []; a, b = .10, .05
for z in np.linspace(-3, 3, 61): e, D, t, d = low(z, a, b); E2 = z * z + 1; rows.append([float(x) for x in (z, t, D, d, abs((a * a - b * b) * z / E2), 2 * a * b / E2, e, -(a * a + b * b) * z / E2)])
r = np.array(rows); print('largest distance from the formulas, in units of a^2: t %.4f  D %.4f' % (abs(r[:, 1] - r[:, 4]).max() / a ** 2, abs(r[:, 2] - r[:, 5]).max() / a ** 2))
weak = []
for s in (1, .5, .25, .125): e, D, t, d = low(1.2, a * s, b * s); weak.append([s, float(t / ((a * a - b * b) * s * s * 1.2 / 2.44)), float(D / (2 * a * b * s * s / 2.44))])
print('t and D over their formulas for weaker and weaker links:', weak); star = 2 * a * b / (a * a - b * b); e, D, t, d = low(star, a, b); print('formula: equal at z = %.4f; there t = %.6f, D = %.6f, odd - even = %.1e' % (star, t, D, d))
json.dump(dict(rows=rows, weak=weak, star=[star, float(t), float(D), float(d)], a=a, b=b), open(sys.argv[1], 'w'))
