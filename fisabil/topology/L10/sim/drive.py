#!/usr/bin/env python3
"""Lecture 10: who carries the electron, and what haste spoils. Schroedinger's equation in time, nothing else: a full lower band, the knobs turn once round the well in the time T, and we add up what flows through a wall.
Units: hbar = 1, energies in units of the mean bridge t, times in hbar / t.
  drive.py OUT.json
    1 current and moved charge during one slow turn; the current halves when the turn takes twice as long
    2 moved charge per turn against the time T of a turn: knobs that start with a jerk, knobs that start and stop gently; share of electrons that end in the upper band
    3 the experiment of Walter et al. (2023), U = 0, with the numbers of their Table 1 (Hz) and nothing fitted"""
import json, sys
import numpy as np
out = {}; pi = np.pi
def mats(t1, t2, m, k):                                                         # matrix of one momentum and its slope along the momentum (= velocity in cells per time)
    H = np.zeros(k.shape + (2, 2), complex); H[..., 0, 0] = m; H[..., 1, 1] = -m; e = np.exp(1j * k); H[..., 1, 0] = -(t1 + t2 * e); H[..., 0, 1] = H[..., 1, 0].conj(); D = np.zeros_like(H); D[..., 1, 0] = -1j * t2 * e; D[..., 0, 1] = D[..., 1, 0].conj(); return H, D
def move(knobs, T, turns=1, nk=200, dt=.02, gentle=False, keep=0):
    k = 2 * pi * np.arange(nk) / nk; n = max(400, int(np.ceil(turns * T / dt))); h = turns * T / n; a = lambda s: 2 * pi * turns * (s - np.sin(2 * pi * s) / 2 / pi if gentle else s)      # s runs from 0 to 1
    u = np.linalg.eigh(mats(*knobs(a(0.)), k)[0])[1][..., 0]; j = lambda w, s: np.einsum('ks,ksr,kr->k', w.conj(), mats(*knobs(a(s)), k)[1], w).real.mean(); q, j0, Q, J = 0., j(u, 0.), [0.], []
    for i in range(n):                                                          # one step: the matrix of the middle of the step; the current is added up at its start, middle and end (Simpson)
        E, V = np.linalg.eigh(mats(*knobs(a((i + .5) / n)), k)[0]); c = np.einsum('ksb,ks->kb', V.conj(), u); half = np.exp(-1j * E * h / 2); w = np.einsum('ksb,kb->ks', V, half * c); u = np.einsum('ksb,kb->ks', V, half**2 * c)
        jm, j1 = j(w, (i + .5) / n), j(u, (i + 1) / n); q += h * (j0 + 4 * jm + j1) / 6; j0 = j1; Q.append(q); J.append(jm)
    V = np.linalg.eigh(mats(*knobs(a(1.)), k)[0])[1]; up = (abs(np.einsum('ks,ks->k', V[..., 1].conj(), u))**2).mean(); s = max(1, n // keep) if keep else 0; return q, up, (np.array(Q)[::s], np.array(J)[::s]) if keep else None
R = .8; circle = lambda th: (1 + R / 2 * np.cos(th), 1 - R / 2 * np.cos(th), R * np.sin(th))      # gap 2 R = 1.6 all the way

print('1  one turn, gentle start and stop')
for T in (50., 100., 200.): q, up, (Q, J) = move(circle, T, gentle=True, keep=200); print(f'   T {T:5.0f}: moved {q:.6f}   largest current {J.max():.5f}   current x T {J.max() * T:.4f}   left in the upper band {up:.1e}'); out[f'slow{int(T)}'] = [[round(v, 5) for v in Q], [round(v, 6) for v in J]]
print('2  moved charge per turn against the time of a turn')
rows = []
for T in np.geomspace(.5, 200, 28): a, ua, _ = move(circle, T); b, ub, _ = move(circle, T, gentle=True); rows.append([round(float(v), 7) for v in (T, a, ua, b, ub)])
for r in rows[::3] + rows[-1:]: print('   T %8.3f   jerk: moved %+.5f, upper %.4f    gentle: moved %+.6f, upper %.2e' % tuple(r))
out['speed'] = rows

print('3  the experiment: Table 1 of the article in Hz, no free number')
table = lambda th: (lambda t, D, d: (t + d, t - d, D))(*(np.array([625 + 340 * np.sin(2 * th + pi / 2), 1750 * np.sin(th), 900 * np.sin(th + pi / 2)]) / 625.))
seen = [(.7309, .09526, .06584), (1.462, .5759, .07721), (3.654, .8194, .08012), (9.136, .9162, .07422), (36.54, .9522, .03455)]
rows = []
for T in np.geomspace(.5, 60, 100): rows.append([round(float(T), 4), round(move(table, T, 2, nk=120, dt=.01)[0] / 2, 5)])
for T, e, s in seen: q, up, _ = move(table, T, 2, nk=120, dt=.01); print(f'   T {T:7.3f} hbar/t: computed {q / 2:.3f}   measured {e:.3f} +- {s:.3f}   left in the upper band {up:.3f}')
g = [np.diff(np.linalg.eigvalsh(mats(*table(th), 2 * pi * np.arange(400) / 400)[0])).min() for th in np.linspace(0, 2 * pi, 181)]; print(f'   gap between {min(g) * 625 / 1750:.2f} and {max(g) * 625 / 1750:.2f} times the largest site offset (article: 1.8 to 2.0)')
out['zurich'] = rows; out['seen'] = seen
if len(sys.argv) > 1: json.dump(out, open(sys.argv[1], 'w'), separators=(',', ':'))
