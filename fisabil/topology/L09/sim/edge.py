#!/usr/bin/env python3
"""Lecture 9: who lives at the end of a chain. Bridges t1 inside a cell (first atom - second atom) and t2 through the wall to the next cell, H = -(bridges), no energy on the atoms.
  edge.py OUT.json    every formula of the lecture against a diagonalisation that does not know it:
    1 profile of the end state against (1 - r^2) r^(2n), r = t1/t2          2 splitting of the two end levels against t2 (1 - r^2) r^N
    3 dice on every bridge: is the level still at zero, and the product rule      4 random long bridges: number of end states against the winding number of h(z)
    5 a wall between the two patterns against exp(-integral)                       6 charge around the wall and around the ends"""
import json, sys
import numpy as np
rng = np.random.default_rng(9); out = {}
def chain(t1, t2):                                                              # t1[0..N-1] inside the cells, t2[0..N-2] between them; atoms a0 b0 a1 b1 ...
    N = len(t1); H = np.zeros((2 * N, 2 * N)); i = np.arange(N); H[2 * i, 2 * i + 1] = H[2 * i + 1, 2 * i] = -t1; j = np.arange(N - 1); H[2 * j + 1, 2 * j + 2] = H[2 * j + 2, 2 * j + 1] = -t2[:N - 1]; return H

N = 30
print('1  profile of the left end state, t1 = t2/2, 30 cells')
r = .5; H = chain(np.full(N, r), np.ones(N)); H[0, 0] = 1e-6; E, V = np.linalg.eigh(H); k = np.argmax(V[0]**2); p = V[:, k]**2      # a millionth on the first atom separates the two end states
print('   energy', f'{E[k]:.2e}', ' first atoms', np.round(p[0:10:2], 4), ' formula', np.round((1 - r * r) * r**(2 * np.arange(5)), 4), ' weight on second atoms', f'{p[1::2].sum():.1e}')
out['end'] = [round(float(x), 5) for x in p[:16]]
print('2  the two end levels')
for r, n in [(.5, 6), (.5, 10), (.5, 30), (.8, 20), (.9, 40)]:
    E = np.linalg.eigvalsh(chain(np.full(n, r), np.ones(n))); print(f'   r = {r}, N = {n}: E = {E[n]:.4e}   (1 - r^2) r^N = {(1 - r * r) * r**n:.4e}')
g = np.linspace(0, 2, 81); out['levels'] = {'x': [round(float(v), 3) for v in g], 'E': [[round(float(e), 4) for e in np.linalg.eigvalsh(chain(np.full(N, v), np.ones(N)))] for v in g]}

print('3  dice on every bridge')
def lowest(t1, t2):                                                             # smallest |E| from h (N x N): singular values, no rounding noise from +E and -E
    M = np.diag(t1) + np.diag(t2[:len(t1) - 1], 1); return np.linalg.svd(M, compute_uv=False)[-1]
M = 60; ok = 0; near = 0; tot = 0; pts = []
for _ in range(1500):
    a, b = rng.uniform(.2, 1.4, 2); t1, t2 = a * rng.uniform(.5, 1.5, M), b * rng.uniform(.5, 1.5, M); L = np.log(t1[:-1]).sum() - np.log(t2[:M - 1]).sum(); e = lowest(t1, t2)
    pts.append((L / M, e))
P = np.array(pts); out['cloud'] = [[round(float(a), 3), float(f'{e:.2e}')] for a, e in pts]; inside = P[:, 0] < -.12; outside = P[:, 0] > .12
print(f'   mean of ln(t1/t2) < -0.12: {inside.sum()} chains, largest |E| {P[inside, 1].max():.1e};   > 0.12: {outside.sum()} chains, smallest |E| {P[outside, 1].min():.1e}')
t1, t2 = .5 * rng.uniform(.5, 1.5, M), rng.uniform(.5, 1.5, M); a = np.cumprod(np.r_[1, -t1[:-1] / t2[:M - 1]]); a /= np.sqrt((a * a).sum())
M1 = np.diag(t1) + np.diag(t2[:M - 1], 1); U, S, W = np.linalg.svd(M1.T); lv = U[:, -1] if abs(U[0, -1]) > .1 else W[-1]
hh = chain(t1, t2); hh[0, 0] = 1e-9; Ew, Vw = np.linalg.eigh(hh); k = np.argmax(Vw[0]**2); v = Vw[::2, k]; v *= np.sign(v[0]); print('   one random chain: largest difference between the product formula and the diagonalised state', f'{np.abs(v - a).max():.1e}')
out['dice'] = {'t1': [round(float(x), 3) for x in t1[:14]], 't2': [round(float(x), 3) for x in t2[:14]], 'a': [round(float(x), 4) for x in a[:14]]}

print('4  long bridges: h(z) = sum t_m z^m, m = -2 .. 3, 400 random chains')
def big(tm, N):                                                                 # atom b_n talks to a_(n+m); returns the N x N block that acts on the first atoms
    A = np.zeros((N, N))
    for m, t in tm.items(): A += np.diag(np.full(N - abs(m), t), m)
    return A
def wn(tm):
    th = np.linspace(0, 2 * np.pi, 4001)[:-1]; h = sum(t * np.exp(1j * m * th) for m, t in tm.items()); return round(np.angle(np.roll(h, -1) / h).sum() / (2 * np.pi)), np.abs(h).min()
good = bad = roots_ok = 0; hist = {}; out['count'] = []
for _ in range(400):
    tm = {m: rng.normal() for m in range(-2, 4)}; w, gap = wn(tm)
    root = np.abs(np.roots([tm[m] for m in range(3, -3, -1)]))
    if gap < .3 or np.abs(np.log(root)).min() < .05: continue                    # a root close to the circle needs a longer chain than this one
    N4 = 260; A = big(tm, N4); U4, s, V4 = np.linalg.svd(A); small = s < 1e-5; vec = V4[small]                 # A a = 0: states on first atoms; decide the end by the weight
    U4 = U4[:, small].T; roots_ok += w == (root < 1).sum() - 2; left_a = int(round((vec[:, :N4 // 2]**2).sum())); left_b = int(round((U4[:, :N4 // 2]**2).sum())); n = left_a - left_b
    good += n == w; bad += n != w; out['count'].append([w, n]); hist[w] = hist.get(w, 0) + 1
print(f'   end states on first atoms minus on second atoms = winding number: {good} chains agree, {bad} do not; roots inside the circle minus 2 = winding number in {roots_ok}; winding numbers met: {dict(sorted(hist.items()))}')

print('5  a wall between the two patterns')
n = 201; j = np.arange(n); d0, xi = .1, 1 / .2; c = 100                                    # bridges -(1 - (-1)^j d(j)), d = d0 tanh((j - c)/l)
def wall(l, d0=d0, n=n, c=c): x = np.arange(n - 1) + .5; return 1 - (-1.)**np.arange(n - 1) * d0 * np.tanh((x - c) / l)
for l in (2., 10., 25.):
    t = wall(l); H = -np.diag(t, 1) - np.diag(t, -1); E, V = np.linalg.eigh(H); z = np.argmin(abs(E)); p = V[:, z]**2; x = j - c; f = np.cosh(x / l)**(-2 * d0 * l); f = f * (x % 2 == (1 if p[c + 1] > p[c] else 0)); f /= f.sum()
    print(f'   width {l:4.0f}: E = {E[z]:+.1e}, largest difference to cosh(x/l)^(-2 d0 l): {np.abs(p - f).max():.4f} of {p.max():.4f}')
    if l == 10.: out['wall'] = {'p': [round(float(v), 5) for v in p[c - 40:c + 41]], 'f': [round(float(v), 5) for v in f[c - 40:c + 41]], 'E': [round(float(e), 4) for e in E]}

print('6  charge: filled levels below zero, one kind of electron, against half an electron on every atom')
def lump(t, zero):                                                              # zero: is the level at zero filled?
    H = -np.diag(t, 1) - np.diag(t, -1); E, V = np.linalg.eigh(H); q = (V[:, E < -1e-6]**2).sum(1) - .5; z = np.argmin(abs(E)); return (q + (V[:, z]**2 if zero else 0)), V[:, z]**2, E
t = wall(10.); q, p, E = lump(t, False); q1, _, _ = lump(t, True); w = np.convolve(q, [.25, .5, .25], 'same')
print(f'   the chain has {n} atoms and one level at zero; empty: charge within 40 atoms of the wall {q[c - 40:c + 41].sum():+.4f}, filled: {q1[c - 40:c + 41].sum():+.4f}, largest |q + p/2| {np.abs(q + p / 2).max():.1e}')
out['charge'] = {'empty': [round(float(v), 5) for v in q[c - 40:c + 41]], 'full': [round(float(v), 5) for v in q1[c - 40:c + 41]]}
if len(sys.argv) > 1: json.dump(out, open(sys.argv[1], 'w'), separators=(',', ':'))
