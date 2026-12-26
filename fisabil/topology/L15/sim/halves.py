"""halves.py OUT.json: one cone carries one half. Three separate tests, none of them knows about the others.

1. valleys  the first atom raised by m, the second lowered (white boron nitride). Curvature of the lower ladder from the overlaps round every small tile (Lecture 7), summed over the half of the
            doughnut that belongs to one tip. Theory: +1/2 sgn(m) at the first tip and -1/2 sgn(m) at the second when m is small, sum zero for every m.
2. disc     the same sum over a disc of radius Q round the tip. Theory: 1/2 (1 - m / sqrt(m^2 + (v Q)^2)).
3. moment   the crystal of Lecture 7 exactly at the moment when its number jumps from 0 to -1: the cloth touches at ONE tip. Sum over all tiles except the ones at the tip. Theory: the middle, -1/2.
            And Lecture 1: the turns of m + exp(i t) at m = 1, where the curve passes through zero: 1/2."""
import json, sys, time
from math import pi, sqrt
import numpy as np
from honey import A1, A2, HOUSE, TIP, V, h, steps

t0 = time.time(); R = {}


def low(dx, dy, dz):
    """lower state of d . sigma, written in one of two ways so that it never becomes 0 / 0"""
    e = np.sqrt(dx * dx + dy * dy + dz * dz); up = dz < 0; a, b = np.where(up, dz - e, -(dx - 1j * dy)), np.where(up, dx + 1j * dy, dz + e); n = np.sqrt(np.abs(a)**2 + np.abs(b)**2); return np.stack([a / n, b / n], -1)


def tiles(u, wrap):
    """phase round every tile of a grid of states u[x][y][2], counter-clockwise"""
    f = (lambda a, s, ax: np.roll(a, -s, ax)) if wrap else (lambda a, s, ax: a)
    if wrap: a, b, c, d = u, np.roll(u, -1, 0), np.roll(np.roll(u, -1, 0), -1, 1), np.roll(u, -1, 1)
    else: a, b, c, d = u[:-1, :-1], u[1:, :-1], u[1:, 1:], u[:-1, 1:]
    o = lambda p, q: np.sum(p.conj() * q, -1); return -np.angle(o(a, b) * o(b, c) * o(c, d) * o(d, a))


def honey(k1, k2, m): z = h(k1, k2); u = low(-z.real, -z.imag, m); u[..., 1] = u[..., 1] * np.exp(-1j * (k1 + k2) / 3); return u                          # the second atom stands one bridge above the first, k . (0, b) = (k1 + k2) / 3: with the true places the curvature has one sign in each valley


# 1. valleys. The doughnut in the angles k1, k2; a tile belongs to the tip on whose side the triangle of the three bridges turns the same way
N = 900; k = (np.arange(N + 1) + .5) * 2 * pi / N; k1, k2 = np.meshgrid(k, k, indexing='ij'); c = k[:-1] + pi / N; c1, c2 = np.meshgrid(c, c, indexing='ij'); R['valleys'] = []
first = np.sin(c1) - np.sin(c2) - np.sin(c1 - c2) > 0                                                                       # the triangle of the bridges changes its sense on the border between the two halves
turn = np.sign(np.linalg.det(np.array([A1, A2])))                                                                             # (k1, k2) runs in the same sense as (k_x, k_y) if this is + 1
for m in (.4, .2, .1, .05, .025, -.1):
    g = tiles(honey(k1, k2, m), False) * turn / (2 * pi); a, b = float(g[first].sum()), float(g[~first].sum()); R['valleys'].append([m, a, b]); print('m = %+.3f t: first valley %+.4f, second valley %+.4f, both %+.1e; tiles of the other sign %.4f' % (m, a, b, a + b, (np.mean(g[first] * m < -1e-12) + np.mean(g[~first] * m > 1e-12)) / 2))
p = np.polyfit([r[0] for r in R['valleys'][2:5]], [r[1] for r in R['valleys'][2:5]], 2); R['limit'] = float(p[2]); print('first valley for m -> 0: %+.4f' % p[2])
# 2. disc
R['disc'] = []; n = 401
for Q in (.05, .1, .2):
    for m in (.02, .1):
        s = np.linspace(-Q, Q, n); X, Y = np.meshgrid(s, s, indexing='ij'); u = honey(*steps(np.stack([TIP[0] + X, TIP[1] + Y], -1)), m); g = tiles(u, False); xc = (s[1:] + s[:-1]) / 2; r = np.hypot(*np.meshgrid(xc, xc, indexing='ij')); a = float(g[r < Q].sum() / 2 / pi); f = .5 * (1 - m / sqrt(m * m + (V * Q)**2)); R['disc'].append([Q, m, a, f]); print('disc Q = %.2f, m = %.2f t: %.4f, theory %.4f' % (Q, m, a, f))
# 3. moment: d = (-2 s sin kx, 2 s sin ky, delta / 2 + 2 t0 (cos kx + cos ky)) of Lecture 7
N = 1200; k = (np.arange(N) + .5) * 2 * pi / N - pi; X, Y = np.meshgrid(k, k, indexing='ij'); R['moment'] = []
for d in (-9., -8.2, -8., -7.8, -4., 0., 4., 7.8, 8., 8.2, 9.):
    u = low(-2 * np.sin(X), 2 * np.sin(Y), d / 2 + 2 * (np.cos(X) + np.cos(Y))); g = tiles(u, True) / 2 / pi; c = (np.arange(N) + 1) * 2 * pi / N - pi; CX, CY = np.meshgrid(c, c, indexing='ij'); dz = np.sqrt(4 * np.sin(CX)**2 + 4 * np.sin(CY)**2 + (d / 2 + 2 * (np.cos(CX) + np.cos(CY)))**2)
    touch = abs(d) in (8., 0.); v = float(np.polyval(np.polyfit((.05, .1, .2), [g[dz > r].sum() for r in (.05, .1, .2)], 2), 0)) if touch else float(g.sum())                  # tiles nearer to the tip than r left out, r -> 0
    R['moment'].append([d, v]); print('Lecture 7, delta = %+.1f t0: %+.4f%s' % (d, v, '   (the cloth touches here)' if touch else ''))
t = (np.arange(200000) + .5) * 2 * pi / 200000; R['winding'] = [[m, float(np.mean((1 + m * np.cos(t)) / (1 + m * m + 2 * m * np.cos(t))))] for m in (0., .25, .5, .75, .9, 1., 1.1, 1.25, 1.5, 1.75, 2.)]; print('Lecture 1, turns of m + exp(i t):', [[m, round(n, 6)] for m, n in R['winding']])
json.dump(R, open(sys.argv[1], 'w')); print('%.0f s' % (time.time() - t0))
