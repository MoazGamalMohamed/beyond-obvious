"""knob.py OUT.json : what turns the bridge t and the bank D between two rooms? A third room in the middle that sits on a superconductor

The two outer rooms hold only electrons with the arrow up. The middle room has one level (height eps_m above the sea) for both arrows, joined to a superconductor with gap Delta_m:
    H = sum over arrows eps_m d_s+ d_s + Delta_m (d_up+ d_dn+ + h.c.) + sum over i = 1, 2 of [ l_s c_i+ d_up +- l_r c_i+ d_dn + h.c. ],     l_s keeps the arrow, l_r turns it (+ for room 1, - for room 2: the turn on the way in and on the way out are opposite)
Exact 16 x 16 matrix of all occupations. For weak links the four lowest states are the two rooms with a bridge t and a bank D. Formulas (second order in the links):
    t = (l_s^2 - l_r^2) eps_m / (eps_m^2 + Delta_m^2),   Delta = 2 l_s l_r Delta_m / (eps_m^2 + Delta_m^2)      so that t = Delta at one height eps_m of the middle level
Names here: em = eps_m, Dm = Delta_m, ls = l_s, lr = l_r, D = Delta. Energies in units of Delta_m."""
import json, sys
import numpy as np

N = 4; c = []                                                                       # modes: 0 room 1, 1 middle up, 2 middle down, 3 room 2
for j in range(N):
    m = np.zeros((16, 16))
    for s in range(16):
        if s >> j & 1: m[s ^ (1 << j), s] = (-1) ** bin(s & ((1 << j) - 1)).count('1')
    c.append(m)
P = np.array([bin(s).count('1') % 2 for s in range(16)]); dg = lambda m: m.T


def low(em, ls, lr, Dm=1.):
    H = em * (dg(c[1]) @ c[1] + dg(c[2]) @ c[2]); T = Dm * dg(c[1]) @ dg(c[2]) + ls * dg(c[0]) @ c[1] + lr * dg(c[0]) @ c[2] + ls * dg(c[3]) @ c[1] - lr * dg(c[3]) @ c[2]; H = H + T + T.T
    # the links also move the two outer levels a little: this is taken back below by a small mu of both rooms
    def even_odd(mu):
        K = H - mu * (dg(c[0]) @ c[0] + dg(c[3]) @ c[3]); return [np.linalg.eigvalsh(K[np.ix_(P == p, P == p)]) for p in (0, 1)]
    # the two rooms are at the sea level when the two lowest even states are as close as possible
    lo, hi = -1., 1.; g = (5 ** .5 - 1) / 2; f = lambda mu: (lambda E: E[0][1] - E[0][0])(even_odd(mu))
    for _ in range(60):
        x, y = hi - g * (hi - lo), lo + g * (hi - lo)
        if f(x) < f(y): hi = y
        else: lo = x
    mu = (lo + hi) / 2; E = even_odd(mu); return mu, (E[0][1] - E[0][0]) / 2, (E[1][1] - E[1][0]) / 2, E[1][0] - E[0][0]     # mu, D, t, odd - even


rows = []; ls, lr = .10, .05
for em in np.linspace(-3, 3, 61): mu, D, t, d = low(em, ls, lr); E2 = em * em + 1; rows.append([float(x) for x in (em, t, D, d, abs((ls * ls - lr * lr) * em / E2), 2 * ls * lr / E2, mu, (ls * ls + lr * lr) * em / E2)])
r = np.array(rows); print('largest distance from the formulas, in units of l_s^2: t %.4f  D %.4f' % (abs(r[:, 1] - r[:, 4]).max() / ls ** 2, abs(r[:, 2] - r[:, 5]).max() / ls ** 2))
weak = []
for s in (1, .5, .25, .125): mu, D, t, d = low(1.2, ls * s, lr * s); weak.append([s, float(t / ((ls * ls - lr * lr) * s * s * 1.2 / 2.44)), float(D / (2 * ls * lr * s * s / 2.44))])
print('t and D over their formulas for weaker and weaker links:', weak); star = 2 * ls * lr / (ls * ls - lr * lr); mu, D, t, d = low(star, ls, lr); print('formula: equal at eps_m = %.4f; there t = %.6f, D = %.6f, odd - even = %.1e' % (star, t, D, d))
json.dump(dict(rows=rows, weak=weak, star=[star, float(t), float(D), float(d)], ls=ls, lr=lr), open(sys.argv[1], 'w'))
