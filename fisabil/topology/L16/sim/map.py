"""map.py OUT.json: the two knobs of the sheet, m (first atom against second atom) and phi (the angle of the shortcuts), and the whole number that belongs to every setting.

1. map      C of the lower band on a grid of (phi, m): phases round all tiles of the cake (Lecture 7). The program does not know where a border should be.
2. border   for many angles phi: bisection between two whole numbers. Theory: |m| = 3 sqrt(3) s |sin phi|, s the strength of the shortcut.
3. closing  on the border: where does the cloth touch, and how large is the smallest gap elsewhere? Theory: at ONE tip only, K for m = - 3 sqrt(3) s sin phi, K' for m = + 3 sqrt(3) s sin phi.
4. valleys  the curvature of three settings as a picture, and its sum over the half of the cake that belongs to each tip. Theory for small masses: + 1/2 sgn(m_K) and - 1/2 sgn(m_K').
5. half     the sum over all tiles except the ones at the closed tip, on the border. Theory: the middle of the two whole numbers.
6. overlap  how strong may the shortcut be before the two bands overlap in energy for some angle? Theory: s = t / 3 (the centre of the cake against the tips).
Units of haldane.py."""
import json, sys, time
from math import pi, sqrt
import numpy as np
from haldane import A1, A2, TIP, low, parts, steps, tiles

t0 = time.time(); R = {}; S = .1; SENSE = float(np.sign(np.linalg.det(np.array([A1, A2]))))                                  # (k1, k2) runs in the same sense as (k_x, k_y) if this is + 1
def grid(n, off=.5): k = (np.arange(n) + off) * 2 * pi / n; return np.meshgrid(k, k, indexing='ij')
def chern(m, s, phi, n=48): d0, dx, dy, dz = parts(*grid(n), m, s, phi); g = tiles(low(dx, dy, dz)); return SENSE * float(g.sum()) / 2 / pi, 2 * float(np.sqrt(dx**2 + dy**2 + dz**2).min())


# 1
P, M = np.linspace(-pi, pi, 61), np.linspace(-8 * S, 8 * S, 49); C = np.array([[chern(m, S, p, 30) for p in P] for m in M]); R['map'] = dict(phi=P.tolist(), m=(M / S).tolist(), C=np.round(C[..., 0]).astype(int).tolist()); off = np.abs(C[..., 0] - np.round(C[..., 0])).max()
F = 3 * sqrt(3) * np.sin(P)[None, :]; T = (np.sign(M[:, None] / S + F) - np.sign(M[:, None] / S - F)) / 2; near = np.abs(np.abs(M[:, None] / S) - np.abs(F)) < 1e-9; bad = (np.round(C[..., 0]) != T) & ~near
print('map: %d settings, sums whole to %.0e; not equal to (sgn m_K - sgn m_K\') / 2: %d (%d settings stand exactly on the border)' % (C[..., 0].size, off, bad.sum(), near.sum()))
# 2
R['border'] = []
for p in np.linspace(-pi, pi, 41)[1:-1]:
    if abs(np.sin(p)) < .1: continue
    for sign in (1, -1):
        a, b = 0., sign * 8 * S; ca = round(chern(a, S, p)[0])
        for _ in range(22):
            c = (a + b) / 2
            if round(chern(c, S, p, 60)[0]) == ca: a = c
            else: b = c
        R['border'].append([float(p), float((a + b) / 2 / S), float(sign * 3 * sqrt(3) * abs(np.sin(p)))])
print('border: %d points, largest difference from 3 sqrt(3) |sin phi|: %.1e' % (len(R['border']), max(abs(a - b) for _, a, b in R['border'])))
# 3
R['closing'] = []; n = 1200; k1, k2 = grid(n, 0.)
for p in (pi / 2, pi / 4, -pi / 2):
    for sign in (1, -1):
        m = sign * 3 * sqrt(3) * S * np.sin(p); _, dx, dy, dz = parts(k1, k2, m, S, p); e = 2 * np.sqrt(dx**2 + dy**2 + dz**2); i = np.unravel_index(e.argmin(), e.shape); a = np.degrees([k1[i], k2[i]]); a = (a + 180) % 360 - 180
        other = e[(np.abs((k1 - k1[i] + pi) % (2 * pi) - pi) > .3) | (np.abs((k2 - k2[i] + pi) % (2 * pi) - pi) > .3)].min(); R['closing'].append([float(p), sign, a.tolist(), float(e.min()), float(other)]); print('phi = %+.2f, m = %+d * 3 sqrt3 s sin phi: gap %.1e at (k1, k2) = (%.1f, %.1f) degrees; smallest gap elsewhere %.3f t' % (p, sign, e.min(), *a, other))
# 4: the second atom stands one bridge above the first: with its true place the curvature has one sign in each valley
def cloth(k1, k2, m, s, p): _, dx, dy, dz = parts(k1, k2, m, s, p); u = low(dx, dy, dz); u[..., 1] = u[..., 1] * np.exp(-1j * (k1 + k2) / 3); return u
n = 900; k = (np.arange(n + 1) + .5) * 2 * pi / n; k1, k2 = np.meshgrid(k, k, indexing='ij'); c = k[:-1] + pi / n; c1, c2 = np.meshgrid(c, c, indexing='ij'); first = np.sin(c1) - np.sin(c2) - np.sin(c1 - c2) > 0; R['valleys'] = []
for name, m, s, p in (('m only', .3, 0., 0.), ('shortcut only', 0., .3 / (3 * sqrt(3)), pi / 2), ('m wins', .3, .1 / (3 * sqrt(3)), pi / 2), ('shortcut wins', .1, .3 / (3 * sqrt(3)), pi / 2)):
    g = SENSE * tiles(cloth(k1, k2, m, s, p), False) / 2 / pi; R['valleys'].append([name, m, s, p, float(g[first].sum()), float(g[~first].sum())]); print('%-14s m_K = %+.2f, m_K\' = %+.2f: first valley %+.3f, second valley %+.3f, both %+.4f' % (name, m + 3 * sqrt(3) * s * np.sin(p), m - 3 * sqrt(3) * s * np.sin(p), g[first].sum(), g[~first].sum(), g.sum()))
for m in (.1, .05, .025): g = [SENSE * tiles(cloth(k1, k2, a, b / (3 * sqrt(3)), pi / 2), False) / 2 / pi for a, b in ((m, 0.), (0., m))]; R.setdefault('small', []).append([m, *[float(x[q].sum()) for x in g for q in (first, ~first)]]); print('mass %.3f t: m only %+.3f %+.3f; shortcut only %+.3f %+.3f' % tuple(R['small'][-1]))
q = np.linspace(-3.2, 3.2, 121); KX, KY = np.meshgrid(q, q, indexing='ij'); h = 1e-3; R['picture'] = dict(q=[-3.2, 3.2])                                                          # density of the curvature on the plane (k_x, k_y), tiles of size h
for name, m, s in (('mass', .3, 0.), ('shortcut', 0., .3 / (3 * sqrt(3)))):
    cor = [np.stack([KX + a, KY + b], -1) for a, b in ((0, 0), (h, 0), (h, h), (0, h))]; u = [cloth(*steps(c), m, s, pi / 2) for c in cor]; o = lambda a, b: np.sum(a.conj() * b, -1); R['picture'][name] = np.round(-np.angle(o(u[0], u[1]) * o(u[1], u[2]) * o(u[2], u[3]) * o(u[3], u[0])) / h**2, 2).tolist()
# 5
R['half'] = []; n = 1500
for p, m, sides in ((pi / 2, 3 * sqrt(3) * S, (1, 0)), (pi / 2, -3 * sqrt(3) * S, (1, 0)), (-pi / 2, 3 * sqrt(3) * S, (-1, 0))):
    _, dx, dy, dz = parts(*grid(n), m, S, p); g = SENSE * tiles(low(dx, dy, dz)) / 2 / pi; _, a, b, c = parts(*grid(n, 1.), m, S, p); e = np.sqrt(a * a + b * b + c * c); v = float(np.polyval(np.polyfit((.05, .1, .2), [g[e > r].sum() for r in (.05, .1, .2)], 2), 0)); R['half'].append([float(p), float(m / S), v]); print('on the border phi = %+.2f, m = %+.3f s: sum without the closed tip %+.4f; the whole numbers on the two sides are %d and %d' % (p, m / S, v, *sides))
# 6
def overlap(s):
    """highest energy of the lower band minus lowest energy of the upper band, largest value over the angle phi"""
    out = []
    for p in np.linspace(0, pi, 25): d0, dx, dy, dz = parts(K1, K2, 0., s, p); e = np.sqrt(dx**2 + dy**2 + dz**2); out.append(float((d0 - e).max() - (d0 + e).min()))
    return max(out)


K1, K2 = grid(60, 0.); a, b = .2, .6
for _ in range(30):
    c = (a + b) / 2
    if overlap(c) > 1e-6: b = c
    else: a = c
R['overlap'] = float((a + b) / 2); print('the two bands begin to overlap at s = %.4f t (theory 1/3)' % R['overlap'])
json.dump(R, open(sys.argv[1], 'w'), separators=(',', ':')); print('%.0f s' % (time.time() - t0))
