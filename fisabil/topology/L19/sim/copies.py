"""copies.py OUT.json [quick]: the two copies of the sheet, counted one by one.

map     Chern number of the lower band for the electrons with the arrow up and for those with the arrow down, from the small turns round the tiles of the momentum torus (Lecture 7), against m.
        Theory: C_up = + 1 and C_down = - 1 for |m| < 3 sqrt(3) s2, both 0 beyond, and the sum is 0 everywhere.
turned  the same count for the two lower bands together when the bridges turn the arrow (s > 0): up and down can no longer be counted apart, the sum stays 0.
tips    the gap at the tips K and K' for each arrow.   Theory: 2 |m + 3 sqrt(3) s2| and 2 |m - 3 sqrt(3) s2|, exchanged for the other arrow.
push    Hall's experiment without a magnet, in real time: a tube with both kinds of electrons, one flux quantum through it (as in Lecture 16).  The electrons are followed with Schroedinger's equation and counted by their arrow.
        Theory: one electron with the arrow up crosses to one border, one with the arrow down to the other border.  Charge that crosses: 0.  With turning bridges the difference is no whole number any more, the charge is still 0."""
import json, sys, time, numpy as np
from math import pi, sqrt
from sheet import atoms, cell, matrix, trim
Q = 'quick' in sys.argv; out = {}; s2 = .1; EDGE = 3 * sqrt(3) * s2; t0 = time.time(); say = lambda *a: print(*a, flush=True)


def chern(H):
    """H: matrices on a grid (n, n, d, d) of momenta; the lower half of the bands is full.  Sum of the turns round all tiles, divided by a whole turn"""
    u = np.linalg.eigh(H)[1][..., :H.shape[-1] // 2]; step = lambda a, ax: np.linalg.det(np.swapaxes(a.conj(), -1, -2) @ np.roll(a, -1, ax)); a, b = step(u, 0), step(u, 1); return float(-np.angle(a * np.roll(b, -1, 0) * np.roll(a, -1, 1).conj() * b.conj()).sum() / (2 * pi))


n = 30 if Q else 60; k = (np.arange(n) + .5) * 2 * pi / n; K1, K2 = np.meshgrid(k, k, indexing='ij'); M = np.linspace(-1.9, 1.9, 20 if Q else 39) * EDGE; up, down, both = [], [], []
for m in M: H = cell(K1, K2, s2, 0., m); up.append(chern(H[..., ::2, ::2])); down.append(chern(H[..., 1::2, 1::2])); both.append(chern(cell(K1, K2, s2, .15, m)))
theory = np.where(abs(M) < EDGE, 1, 0); out['map'] = dict(m=(M / EDGE).round(4).tolist(), up=np.round(up, 6).tolist(), down=np.round(down, 6).tolist(), turned=np.round(both, 6).tolist())
say('Chern numbers against m: up wrong at %d of %d values, down wrong at %d, largest distance from a whole number %.0e, largest sum %.0e, with turning bridges %.0e' % ((np.round(up) != theory).sum(), len(M), (np.round(down) != -theory).sum(), abs(np.array(up) - np.round(up)).max(), abs(np.array(up) + down).max(), abs(np.array(both)).max()))
tip = {'K': (2 * pi / 3, -2 * pi / 3), "K'": (-2 * pi / 3, 2 * pi / 3)}; out['tips'] = []
for m in (0., .5 * EDGE, 1.5 * EDGE):
    for name, sign in (('K', 1), ("K'", -1)):
        H = cell(*tip[name], s2, 0., m); g = [float(np.diff(np.linalg.eigvalsh(H[a::2, a::2]))[0]) for a in (0, 1)]; th = [2 * abs(m + sign * EDGE), 2 * abs(m - sign * EDGE)]; out['tips'].append([m / EDGE, name, g[0], th[0], g[1], th[1]])
say('gaps at the tips, largest distance from the formula %.0e' % max(max(abs(r[2] - r[3]), abs(r[4] - r[5])) for r in out['tips']))

NX, NY, DT, T = (24, 16, .5, 120.) if Q else (48, 24, .3, 240.)


def push(m, s, frames=48):
    """tube of NX houses round, NY rows; hbar dq/dtau = push until q has grown by one step 2 pi / (NX a): one flux quantum.  Crank-Nicolson keeps the norm exactly"""
    wrap = (True, False); keep = trim(1, NY, wrap=wrap); y = np.repeat(atoms(1, NY)[1][keep], 2); arrow = np.tile([1, -1], len(y) // 2); turn = 2 * pi / (NX * sqrt(3)); steps = int(round(T / DT)); upper = y > (y.min() + y.max()) / 2; u = sqrt(3) / 2; levels = np.unique(np.round(y, 3))
    at = lambda q: matrix(1, NY, s2, s, m, wrap=wrap, keep=keep, extra=lambda a, b, dx, dy: -q * dx).toarray(); ks = [2 * pi * l / 5 / u for l in range(5)]; H5 = [at(q) for q in ks]; P5 = {j: sum(H * np.exp(1j * q * j * u) for H, q in zip(H5, ks)) / 5 for j in range(-2, 3)}; assert np.allclose(sum(P5[j] * np.exp(-1j * .7 * j * u) for j in P5), at(.7))
    k0 = (np.arange(NX) + .12) * turn; ham = lambda q: sum(P5[j][None] * np.exp(-1j * (k0 + q) * j * u)[:, None, None] for j in P5); e, v = np.linalg.eigh(ham(0.)); full = v * (e < 0)[:, None, :]; r0 = (abs(full)**2).sum((0, 2)); one = np.eye(len(y))[None]; film, count = [], []
    for i in range(steps + 1):
        if i % (steps // frames) == 0: r = (abs(full)**2).sum((0, 2)) - r0; film.append([[float(r[(abs(y - w) < .01) & (arrow == a)].sum()) for w in levels] for a in (1, -1)]); count.append([i / steps] + [float(r[upper & (arrow == a)].sum()) for a in (1, -1)])
        if i < steps: H = ham(turn * (i + .5) / steps); full = np.linalg.solve(one + .5j * DT * H, full - .5j * DT * (H @ full))
    norm = (abs(full)**2).sum(1)[e < 0]; return dict(m=m / EDGE, s=s, electrons=int((e < 0).sum()), rows=levels.tolist(), film=np.round(film, 4).tolist(), count=np.round(count, 5).tolist(), up=count[-1][1], down=count[-1][2], norm=float(abs(norm - 1).max()))


out['push'] = [push(0., 0.), push(1.6 * EDGE, 0.), push(0., .15)]
for o in out['push']: say('push, m/edge = %.1f, s = %.2f: %d electrons; crossed to the upper half: arrow up %+.4f, arrow down %+.4f, together %+.1e; norm kept to %.0e' % (o['m'], o['s'], o['electrons'], o['up'], o['down'], o['up'] + o['down'], o['norm']))
json.dump(out, open(sys.argv[1], 'w'), separators=(',', ':')); say('%.0f s' % (time.time() - t0))
