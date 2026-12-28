"""cooper.py OUT.json : two electrons that attract each other weakly, above a sea that is full

bind   the matrix of the pair: places k of energy x_k = 0 ... w above the sea (N0 places per energy and arrow), energy 2 x_k, and every place joined to every other by -V. Lowest eigenvalue -E_b.
       Formula (Cooper 1956): E_b = 2 w / (exp(2 / (N0 V)) - 1): there is a bound pair for the weakest attraction
free   the same two electrons without the sea, in empty space of three dimensions: places grow as the root of the energy. Formula: bound only when N0 V > 1
gap    many electrons at once: the equation of the gap 1 / V = sum 1 / 2E solved by iteration, against D = w / sinh(1 / (N0 V)); and at temperature: T_c and D(T); ratio D(0) / k_B T_c = pi exp(-gamma) = 1.764
Energies in units of w."""
import json, sys
import numpy as np

R = {}


def places(root, n=900):
    """energies and weights that catch very small energies: logarithmic steps"""
    u = np.linspace(np.log(1e-12), 0, n); x = np.exp(u); w = x * np.gradient(u); w[0] /= 2; w[-1] /= 2; return x, w * (np.sqrt(x) if root else 1.)


def bound(g, root):
    """-E_b of the matrix 2 x_k d_kk' - g sqrt(w_k w_k'); the lowest root of 1 = g sum w / (2 x - E) by the matrix itself"""
    x, w = places(root); s = np.sqrt(w); return float(np.linalg.eigvalsh(np.diag(2 * x) - g * np.outer(s, s))[0])


G = [.1, .12, .15, .2, .25, .3, .4, .5]; rows = []
for g in G: rows.append([g, -bound(g, False), 2 / (np.exp(2 / g) - 1)])
R['bind'] = rows; print('N0 V, binding energy from the matrix, formula'); [print('  %.2f  %.4e  %.4e' % tuple(r)) for r in rows]
rows = [[g, max(0., -bound(g, True))] for g in np.round(np.arange(.5, 2.01, .1), 2)]; R['free'] = [[float(a), float(b)] for a, b in rows]; print('empty space in three dimensions:', [(float(a), round(float(b), 4)) for a, b in rows])
x, w = places(False, 4000); T = lambda D, t: g * (w / np.sqrt(x * x + D * D) * (np.tanh(np.sqrt(x * x + D * D) / 2 / t) if t > 0 else 1.)).sum()


def solve(f, lo, hi):
    for _ in range(80):
        m = np.sqrt(lo * hi)
        if f(m) > 1: lo = m
        else: hi = m
    return np.sqrt(lo * hi)


rows = []
for g in (.15, .2, .25, .3): D = solve(lambda d: T(d, 0), 1e-9, 1); tc = solve(lambda t: T(0, t), 1e-9, 1); rows.append([g, float(D), float(1 / np.sinh(1 / g)), float(tc), float(D / tc)])
R['gap'] = rows; print('N0 V, gap, formula, k T_c, ratio (1.764)'); [print('  %.2f  %.4e  %.4e  %.4e  %.4f' % tuple(r)) for r in rows]
g = .2; D0, tc = rows[1][1], rows[1][3]; cur = [[float(t), float(solve(lambda d: T(d, t * tc), 1e-9 * D0, 1) / D0) if t < 1 else 0.] for t in np.linspace(.05, 1, 39)]; R['curve'] = cur; print('D(T) / D(0) at T / T_c = .5, .9: %.4f %.4f (tables: .957, .526)' % (np.interp(.5, *np.transpose(cur)), np.interp(.9, *np.transpose(cur)))); json.dump(R, open(sys.argv[1], 'w'))
