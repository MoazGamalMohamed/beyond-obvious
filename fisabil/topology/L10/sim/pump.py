#!/usr/bin/env python3
"""Lecture 10: where the electrons of a full band sit, and how far they go when the two knobs make a turn round the well.
Chain of cells n with a first atom at n and a second atom at n + 1/2, bridges t1 inside the cell and t2 to the next cell, energy +m on first atoms and -m on second atoms, H = energies - (bridges).
  pump.py OUT.json
    1 centre of the packets of the lower band from the packets themselves (no phase), against the phase of the ring of momentum
    2 the ramp: centre over the plane (t1 - t2, m), followed step by step along loops round the well and beside it
    3 the same loops with different atoms and bridges in every cell (dice): total shift of all electrons through every wall, from the states of a ring
    4 upper band; two turns; turn backwards                    5 Chern number on the table (angle of the knobs, momentum) from the corners of the tiles"""
import json, sys
import numpy as np
out = {}; pi = np.pi; rng = np.random.default_rng(10)
def bloch(t1, t2, m, k):                                                        # states of one cell for every momentum k (turn from cell to cell); columns = lower, upper
    h = t1 + t2 * np.exp(1j * k); H = np.zeros(k.shape + (2, 2), complex); H[..., 0, 0] = m; H[..., 1, 1] = -m; H[..., 1, 0] = -h; H[..., 0, 1] = -h.conj(); return np.linalg.eigh(H)
def packet(t1, t2, m, N=80, band=0):                                            # the most compact packet of a full band: eigenvectors of the position inside the band, here by clocks set equal at one place
    k = 2 * pi * np.arange(N) / N; u = bloch(t1, t2, m, k)[1][..., band]; v = u.copy(); L = np.einsum('ks,ks->k', u.conj(), np.roll(u, -1, 0)); ph = np.angle(L); tot = np.angle(np.exp(1j * ph.sum()))
    a = np.concatenate([[0], np.cumsum(ph)])[:-1] - tot * np.arange(N) / N; v = u * np.exp(-1j * a)[:, None]; n = np.arange(N) - N // 2; W = np.einsum('nk,ks->ns', np.exp(1j * np.outer(n, k)), v) / N
    p = abs(W)**2; return n, p, (p.sum(1) * n).sum() + .5 * p[:, 1].sum()
def centre(t1, t2, m, N=400, band=0):                                           # house number from the phase of the ring, plus one half for the share of the second atom
    k = 2 * pi * np.arange(N) / N; u = bloch(t1, t2, m, k)[1][..., band]; g = -np.angle(np.prod(np.einsum('ks,ks->k', u.conj(), np.roll(u, -1, 0)))); return g / 2 / pi + .5 * (abs(u[:, 1])**2).mean()

print('1  centre of the packets against the phase of the ring')
for t1, t2, m in ((1., .3, 0.), (.6, .6, .5), (.3, 1., 0.), (.6, .6, -.5), (.9, .4, .7)):
    n, p, x = packet(t1, t2, m); c = centre(t1, t2, m); print(f'   t1 {t1} t2 {t2} m {m:+.1f}: packet {x % 1:.6f}   phase {c % 1:.6f}   share within one house {p[abs(n) <= 1].sum():.3f}')
def follow(f, steps=720, band=0):                                               # follow the centre along a path of the knobs, never more than half a house in a step
    x = np.array([centre(*f(2 * pi * s / steps), band=band, N=200) for s in range(steps + 1)]); d = np.diff(x); d -= np.round(d); return np.concatenate([[x[0]], x[0] + np.cumsum(d)])
T, R = 1., .8
circle = lambda th: (T + R / 2 * np.cos(th), T - R / 2 * np.cos(th), R * np.sin(th))      # t1 - t2 = R cos, m = R sin: the gap stays 2 R
x = follow(circle); print('2  circle round the well: centre at the four stations', np.round(x[::180] % 1 if 0 else x[::180], 6), ' shift', round(x[-1] - x[0], 9))
out['circle'] = [round(v, 5) for v in x[::4]]; out['share'] = [round(float((abs(bloch(*circle(2 * pi * i / 180), 2 * pi * np.arange(200) / 200)[1][:, 0, 0])**2).mean()), 5) for i in range(181)]            # share of the electron on the first atom
out['packets'] = [np.round(packet(*circle(2 * pi * i / 72), N=41)[1][20 - 4:20 + 5], 5).tolist() for i in range(73)]                              # packet of one house every 5 degrees: probability on both atoms of nine houses
out['ramp'] = {str(q): [round(v, 4) for v in follow(lambda th: (T + q / 2 * np.cos(th), T - q / 2 * np.cos(th), q * np.sin(th)), 360)[::5]] for q in (.05, .2, .4, .6, .8, 1., 1.2)}
for r in (.1, .4, 1.2, 1.9): y = follow(lambda th: (T + r / 2 * np.cos(th), T - r / 2 * np.cos(th), r * np.sin(th))); print(f'   radius {r}: stations', np.round(y[::180], 6))
y = follow(lambda th: (T + .5 + .2 * np.cos(th), T - .5 - .2 * np.cos(th), .4 * np.sin(th))); print('   loop beside the well: shift', round(y[-1] - y[0], 9), ' largest excursion', round(np.ptp(y), 3)); out['beside'] = [round(v, 5) for v in y[::4]]
y = follow(circle, band=1); print('4  upper band: shift', round(y[-1] - y[0], 9)); out['upper'] = [round(v, 5) for v in y[::4]]
y = follow(lambda th: circle(2 * th), 1440); print('   two turns:', round(y[-1] - y[0], 9)); y = follow(lambda th: circle(-th)); print('   backwards:', round(y[-1] - y[0], 9))
def chern(f, n=24, band=0):
    k = 2 * pi * np.arange(n) / n; u = np.array([bloch(*f(q), k)[1][..., band] for q in k]); a = np.einsum('qks,qks->qk', u.conj(), np.roll(u, -1, 0)); b = np.einsum('qks,qks->qk', u.conj(), np.roll(u, -1, 1))
    F = -np.angle(a * np.roll(b, -1, 0) * np.roll(a, -1, 1).conj() * b.conj()); return F.sum() / 2 / pi
print('5  Chern number from 24 x 24 tiles (angle of the knobs, momentum): lower', round(chern(circle), 9), ' upper', round(chern(circle, band=1), 9))

print('3  dice on every bridge and every atom, ring of 40 cells, and dice on the shape of the loop')
def ring(t1, t2, e): N = len(t1); H = np.diag(e).astype(float); i = np.arange(N); H[2 * i, 2 * i + 1] = H[2 * i + 1, 2 * i] = -t1; j = (2 * i + 2) % (2 * N); H[2 * i + 1, j] = H[j, 2 * i + 1] = -t2; return H
def dice(N, w, loop, steps=60):
    da, db, de = w * rng.uniform(-1, 1, N), w * rng.uniform(-1, 1, N), 2 * w * rng.uniform(-1, 1, 2 * N); pos = (np.arange(2 * N) / 2) / N; z = np.exp(2j * pi * pos); gap = 9.; ph = []
    for s in range(steps):
        t1, t2, m = loop(2 * pi * s / steps); E, V = np.linalg.eigh(ring(t1 + da, t2 + db, m * (-1.)**np.arange(2 * N) + de)); gap = min(gap, E[N] - E[N - 1]); P = V[:, :N]; ph.append(np.angle(np.linalg.det(P.T @ (z[:, None] * P))))
    d = np.diff(np.array(ph + ph[:1])); d -= 2 * pi * np.round(d / 2 / pi); return d.sum() / 2 / pi, gap, abs(d).max() / 2 / pi
res = []; ways = []
for i in range(300):
    a, b, c, s = rng.uniform(-.25, .25, 4); cx = rng.choice([0., 0., 1.3]); loop = lambda th: (T + (cx + (.8 + a * np.cos(2 * th) + b * np.sin(3 * th)) * np.cos(th)) / 2, T - (cx + (.8 + a * np.cos(2 * th) + b * np.sin(3 * th)) * np.cos(th)) / 2, (.8 + c * np.cos(2 * th) + s * np.sin(3 * th)) * np.sin(th))
    q, g, jump = dice(40, .12, loop); w = np.array([loop(2 * pi * j / 400) for j in range(401)]); an = np.unwrap(np.arctan2(w[:, 2], w[:, 0] - w[:, 1])); res.append((q, round((an[-1] - an[0]) / 2 / pi), g, jump)); ways.append(np.round(np.stack([w[::10, 0] - w[::10, 1], w[::10, 2]], 1), 3).tolist())
r = np.array(res); ok = r[:, 2] > .1; print(f'   {ok.sum()} of 300 rings keep a gap above 0.1; electrons through every wall equal the turns round the well in {int((np.round(r[ok, 0], 6) == r[ok, 1]).sum())} of them; round the well {int((r[ok, 1] == 1).sum())}, beside it {int((r[ok, 1] == 0).sum())}; smallest gap {r[ok, 2].min():.2f}, largest step {r[ok, 3].max():.2f}')
out['dice'] = [[round(float(v), 4) for v in q[:3]] for q in res]; out['ways'] = ways[:48]                    # the shapes of the first 48 loops: (t1 - t2, m) at 41 points
# the row that the board shows wound on a clock: 12 houses, every bridge and every atom its own; centres of the packets = phases of the position inside the full band, followed step by step
rg = np.random.default_rng(4); N = 12; w = .3; da, db, de = w * rg.uniform(-1, 1, N), w * rg.uniform(-1, 1, N), w * rg.uniform(-1, 1, 2 * N); z = np.exp(2j * pi * (np.arange(2 * N) / 2) / N); C = []; g0 = 9.
for s in range(73):
    t1, t2, m = circle(2 * pi * s / 72); E, V = np.linalg.eigh(ring(t1 + da, t2 + db, m * (-1.)**np.arange(2 * N) + de)); g0 = min(g0, E[N] - E[N - 1]); P = V[:, :N]; U = P.T @ (z[:, None] * P); q, _, h = np.linalg.svd(U); a = np.sort(np.angle(np.linalg.eigvals(q @ h)) / 2 / pi * N % N)
    if C: a = min((np.concatenate([a[k:], a[:k] + N]) + N * j for k in range(N) for j in (-1, 0, 1)), key=lambda v: abs(v - C[-1]).sum())
    C.append(a)
C = np.array(C); print(f'   one row of 12 houses on a clock: every packet moved {np.round(C[-1] - C[0], 3).tolist()} houses in single, together {(C[-1] - C[0]).sum() / N:.6f} turns of the sum; smallest gap {g0:.2f}')
out['mess'] = dict(b1=np.round(1 + da, 3).tolist(), b2=np.round(1 + db, 3).tolist(), e=np.round(de, 3).tolist(), x=np.round(C, 4).tolist())
if len(sys.argv) > 1: json.dump(out, open(sys.argv[1], 'w'), separators=(',', ':'))
