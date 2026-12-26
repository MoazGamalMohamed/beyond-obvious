#!/usr/bin/env python3
"""Lecture 9: is half a charge a number or only an average, and what happens when the guard sleeps.
  charge.py OUT.json    chain of atoms j with bridges -(1 - (-1)^j d(j)), d = d0 tanh(j/l), one electron species, lower half of the levels full
    1 charge in a smooth window round the wall and its fluctuation: <(dQ)^2> = Tr f C f (1 - C), C the matrix of <c_i^+ c_j>
    2 the same window in a chain without a wall
    3 atoms of two kinds, energies +m and -m: charge of the wall against atan(2 d0/m)/pi = the angle between the arrows (m, 2 d0) and (m, -2 d0) over a full turn (Goldstone, Wilczek 1981)
    4 second atoms of another element: where do the two end levels go"""
import json, sys
import numpy as np
out = {}
def chain(n, d0, l, m=0., wall=True):
    x = np.arange(n) - (n - 1) / 2; b = (x[:-1] + x[1:]) / 2; d = d0 * np.tanh(b / l) if wall else np.full(n - 1, d0)
    t = 1 - (-1.)**np.arange(n - 1) * d; H = -np.diag(t, 1) - np.diag(t, -1); H[np.arange(n), np.arange(n)] = m * (-1.)**np.arange(n); return x, H
def half(H, fill): E, V = np.linalg.eigh(H); W = V[:, :fill]; return E, V, W @ W.T
def window(x, L, w): return .5 * (np.tanh((x + L) / w) - np.tanh((x - L) / w))
def measure(C, f): return (f * (np.diag(C) - .5)).sum(), (f * f * np.diag(C)).sum() - ((f[:, None] * C * f[None])*C).sum()

n = 1601; d0 = .2; l = 1 / d0
x, H = chain(n, d0, l); E, V, C = half(H, (n - 1) // 2); print('1  wall in the middle, levels round zero', np.round(E[(n - 1) // 2 - 1:(n - 1) // 2 + 2], 4))
x0, H0 = chain(n - 1, d0, l, wall=False); E0, V0, C0 = half(H0, (n - 1) // 2); print('   chain without a wall, levels round zero', np.round(E0[(n - 1) // 2 - 1:(n - 1) // 2 + 1], 4))
rows = []
for w in (1, 3, 10, 30, 80):
    q, v = measure(C, window(x, 400, w)); q0, v0 = measure(C0, window(x0, 400, w)); rows.append([w, round(q, 4), round(v**.5, 4), round(q0, 4), round(v0**.5, 4)])
    print(f'   edge of the window {w:3d} atoms: charge {q:+.4f}, spread {v**.5:.4f}      without a wall: {q0:+.4f}, spread {v0**.5:.4f}')
out['window'] = rows
print('3  two kinds of atoms, +m and -m')
d0 = .05; l = 1 / d0; n = 1601; g = []
for m in (0., .0125, .025, .05, .1, .2):
    x, H = chain(n, d0, l, m); E, V = np.linalg.eigh(H); k = (n - 1) // 2; W = V[:, :k]; q = (window(x, 400, 60) * ((W * W).sum(1) - .5 + 0 * x)).sum()
    x1, H1 = chain(n - 1, d0, l, m, wall=False); W1 = np.linalg.eigh(H1)[1][:, :k]; back = (W1 * W1).sum(1); dn = back[k // 1] - .5                    # the two kinds of atoms hold a little more and a little less
    q -= (window(x, 400, 60) * dn * (1 if (k % 2 == 0) else -1) * (-1.)**np.arange(n)).sum()
    th = -np.arctan2(2 * d0, m) / np.pi; g.append([m, round(q, 4), round(th, 4)]); print(f'   m = {m:6.4f}: charge {q:+.4f}   -atan(2 d0/m)/pi = {th:+.4f}   nearest levels', np.round(E[k - 1:k + 2], 4))
out['guard'] = g
print('4  second atoms of another element')
N = 30; t1, t2 = .5, 1.
for e in (0., .3, .6):
    H = np.zeros((2 * N, 2 * N)); i = np.arange(N); H[2 * i, 2 * i + 1] = H[2 * i + 1, 2 * i] = -t1; j = i[:-1]; H[2 * j + 1, 2 * j + 2] = H[2 * j + 2, 2 * j + 1] = -t2; H[2 * i + 1, 2 * i + 1] = e
    E, V = np.linalg.eigh(H); L = np.argmax((V[:6]**2).sum(0)); R = np.argmax((V[-6:]**2).sum(0)); print(f'   energy of the second atoms {e}: left end level {E[L]:+.6f}, right end level {E[R]:+.6f}, gap from {E[N - 2]:+.3f} to {E[N + 1]:+.3f}')
print('5  the numbers of the experiment (Meier, An, Gadway 2016), D/t = 0.38')
r = (1 - .38) / (1 + .38); print('   r', round(r, 3), ' end:', np.round((1 - r * r) * r**(2 * np.arange(4)), 3), ' wall:', np.round((1 - r * r) / (1 + r * r) * r**(2 * np.arange(3)), 3))
for a, name in ((0, 'end'), (10, 'wall')):
    t = np.array([(1 - .38 if (j - a) % 2 == 0 else 1.38) if j >= a else (1 - .38 if (a - 1 - j) % 2 == 0 else 1.38) for j in range(20)]); H = -np.diag(t, 1) - np.diag(t, -1); E, V = np.linalg.eigh(H); z = np.argmin(abs(E)); p = V[:, z]**2; print('   21 atoms,', name, f'{E[z]:+.1e}', np.round(p[a:a + 6], 3))
if len(sys.argv) > 1: json.dump(out, open(sys.argv[1], 'w'))
