"""cones.py OUT.json: the energies of the honeycomb. Where do the two ladders of energies touch, and how steep are they there?

1. tips     the zeros of h, searched on the doughnut without the formula, while the third bridge grows from 0 to 2.6 t. Theory: the three bridges close a triangle.
2. slope    energy against distance from the tip in 360 directions. Theory: 3 b t / 2, the same in all.
3. mass     area inside a line of equal energy, and from it the mass that a turning electron shows, (1 / 2 pi) dArea / dE. Theory: E / v^2, which grows as the root of the number of electrons.
4. places   how many states lie between 0 and E. Theory for one spin and both valleys: E^2 / (2 pi v^2) for each square of side b."""
import json, sys, time
from math import acos, pi, sqrt
import numpy as np
from scipy.optimize import brentq, minimize
from honey import A1, A2, B_NM, E, HBAR, HOUSE, ME, TIP, T_EV, V, h, steps

t0 = time.time(); R = {}
# 1. tips
k = np.linspace(-pi, pi, 121)[:-1]; K1, K2 = np.meshgrid(k, k, indexing='ij'); R['tips'] = []; worst = 0
for t3 in np.linspace(0, 2.6, 27):
    t = (1., 1., t3); a = np.abs(h(K1, K2, t)); found = []
    for i in np.argsort(a.ravel())[:12]:
        m = minimize(lambda p: abs(h(p[0], p[1], t)), (K1.flat[i], K2.flat[i]), method='Nelder-Mead', options=dict(xatol=1e-9, fatol=1e-12, maxiter=800)); p = (m.x + pi) % (2 * pi) - pi
        if all(np.abs(np.angle(np.exp(1j * (p - q)))).max() > 1e-3 for q, _ in found): found.append((p, m.fun))
    zero = [p for p, f in found if f < 1e-6]; gap = 2 * min(f for _, f in found)
    theory = None if not 0 < t3 < 2 else (acos((t3 * t3 - 2) / 2), acos(-t3 / 2))                                        # law of cosines: k1 and k2 have opposite signs
    if theory:
        worst = max(worst, max(max(abs(abs(p[0]) - theory[0]), abs(abs(p[1]) - theory[1])) for p in zero)); assert len(zero) == 2 and zero[0][0] * zero[0][1] < 0
    R['tips'].append(dict(t3=round(float(t3), 3), zeros=[[float(v) for v in p] for p in zero] if theory else [], gap=float(gap)))
gaps = [(r['t3'], r['gap']) for r in R['tips'] if r['t3'] > 2]; print('tips: two for every 0 < t3 < 2 t, largest distance from the triangle rule %.0e; gaps beyond 2 t minus 2 (t3 - 2 t): %.0e' % (worst, max(abs(g - 2 * (t - 2)) for t, g in gaps)))
# 2. slope
th = np.arange(360) * pi / 180; u = np.stack([np.cos(th), np.sin(th)], -1); at = lambda q: np.abs(h(*steps(TIP + np.asarray(q)[..., None] * u))); R['slope'] = {}
for q in (.001, .02, .1, .3): e = at(q) / q; R['slope'][str(q)] = [float(e.min()), float(e.mean()), float(e.max())]; print('slope at distance %.3f / b: %.4f to %.4f, formula %.1f' % (q, e.min(), e.max(), V))
si = 1.5 * B_NM * 1e-9 * T_EV * E / HBAR; R['v'] = si; print('speed %.3e m/s for t = %.1f eV' % (si, T_EV))
# 3. mass of a turning electron, against the number of electrons (four copies: two valleys, two spins)
ray = lambda e, a: brentq(lambda q: abs(h(*steps(TIP + q * np.array([np.cos(a), np.sin(a)])))) - e, 1e-9, .9)
area = lambda e: np.mean([ray(e, a)**2 for a in np.arange(120) * 2 * pi / 120]) * pi; R['mass'] = []
for n in (.5, 1, 2, 3, 4, 5, 6, 7):
    want = pi**2 * n * 1e16 * (B_NM * 1e-9)**2; e = brentq(lambda e: area(e) - want, 1e-4, .6); d = 1e-3 * e; m = (area(e + d) - area(e - d)) / (2 * d) / (2 * pi)                          # 4 area / (2 pi)^2 = n
    kg = m * HBAR**2 / (T_EV * E * (B_NM * 1e-9)**2); f = HBAR * sqrt(pi * n * 1e16) / si; R['mass'].append([n, e * T_EV, kg / ME, f / ME]); print('%.1f x 10^12 electrons in a square centimetre: energy %.3f eV, turning mass %.4f, formula %.4f electron masses' % (n, e * T_EV, kg / ME, f / ME))
# 4. places
M = 3000; k = (np.arange(M) + .5) / M * 2 * pi; a = np.concatenate([np.abs(h(k[i:i + 300, None], k[None])).ravel() for i in range(0, M, 300)]); R['places'] = []
for e in (.05, .1, .2, .4): n = (a < e).mean() / HOUSE; f = e * e / (2 * pi * V * V); R['places'].append([e, n, f]); print('states between 0 and %.2f t: %.3e, formula %.3e' % (e, n, f))
json.dump(R, open(sys.argv[1], 'w')); print('%.0f s' % (time.time() - t0))
