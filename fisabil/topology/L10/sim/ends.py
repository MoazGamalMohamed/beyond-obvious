#!/usr/bin/env python3
"""Lecture 10: the pump in a chain with two ends, and a pump whose light slides one way while the atoms go the other.
  ends.py OUT.json
    1 all energies of an open chain while the knobs turn once round the well: which level crosses the gap, and on which end it lives
    2 Schroedinger's equation for the full lower half of the open chain, one gentle turn: where the electrons are at the end
    3 a wave of heights cos(2 pi p j / q - angle) on a row of equal bridges: electrons through every wall per turn, for the lowest gap (q = 3, p = 1 and 2)"""
import json, sys
import numpy as np
out = {}; pi = np.pi; R = .8
def chain(th, N, r=R): t1, t2, m = 1 + r / 2 * np.cos(th), 1 - r / 2 * np.cos(th), r * np.sin(th); H = np.diag(m * (-1.)**np.arange(2 * N)); i = np.arange(2 * N - 1); H[i, i + 1] = H[i + 1, i] = -np.where(i % 2 == 0, t1, t2); return H
N = 24; A = np.linspace(0, 2 * pi, 121); E = []; W = []
for th in A: e, V = np.linalg.eigh(chain(th, N)); E.append(e); x = np.arange(2 * N) / (2 * N - 1); W.append((abs(V)**2 * x[:, None]).sum(0))
E, W = np.array(E), np.array(W); mid = abs(E) < 2 * R / 2 - .02; print('1  open chain of 24 cells: gap edges at +-%.2f' % R)
for a in (72, 90, 108, 126, 144, 162, 180, 198, 216, 234, 252, 270, 288): i = round(a / 3); s = [(round(e, 3), 'left' if w < .3 else 'right' if w > .7 else 'middle') for e, w in zip(E[i], W[i]) if abs(e) < R - .02]; print(f'   angle {a:3d}: levels in the gap {s}')
out['levels'] = np.round(E[:, N - 9:N + 9], 4).tolist(); out['place'] = np.round(W[:, N - 9:N + 9], 3).tolist()

print('2  the same chain, electrons in the lower half, one gentle turn')
def turn(N, T, dt=.05, steps=None, shots=8):
    n = int(T / dt); h = T / n; f = lambda s: 2 * pi * (s - np.sin(2 * pi * s) / 2 / pi); P = np.linalg.eigh(chain(0., N))[1][:, :N].astype(complex); rho = [(abs(P)**2).sum(1)]
    for i in range(n):
        e, V = np.linalg.eigh(chain(f((i + .5) / n), N)); P = V @ (np.exp(-1j * e * h)[:, None] * (V.T @ P))
        if (i + 1) % (n // shots) == 0: rho.append((abs(P)**2).sum(1))
    e, V = np.linalg.eigh(chain(0., N)); occ = (abs(V.T @ P)**2).sum(1); return np.array(rho), occ
rho, occ = turn(N, 60.); d = rho[-1] - rho[0]; print(f'   left half lost {-d[:N].sum():.4f} electrons, right half won {d[N:].sum():.4f}; electrons left in the upper band {occ[N:].sum():.4f}, holes in the lower band {N - occ[:N].sum():.4f}; upper level that is full: number {int(occ[N:].argmax())}')
out['density'] = np.round(rho, 4).tolist()

print('3  a wave of heights slides to the right over a row of equal bridges')
def moved(p, q, V=2., n=60, fill=1):
    k = 2 * pi * np.arange(n) / n; U = []
    for a in range(n):
        H = np.zeros((n, q, q), complex); j = np.arange(q); H[:, j, j] = V * np.cos(2 * pi * p * j / q - 2 * pi * a / n)
        for i in range(q - 1): H[:, i, i + 1] = H[:, i + 1, i] = -1
        H[:, q - 1, 0] += -np.exp(1j * k); H[:, 0, q - 1] += -np.exp(-1j * k); U.append(np.linalg.eigh(H)[1][..., :fill])
    U = np.array(U); det = lambda X, Y: np.linalg.det(np.einsum('...sa,...sb->...ab', X.conj(), Y)); a, b = det(U, np.roll(U, -1, 0)), det(U, np.roll(U, -1, 1))
    return (-np.angle(a * np.roll(b, -1, 0) * np.roll(a, -1, 1).conj() * b.conj())).sum() / 2 / pi
for p, q in ((1, 3), (2, 3), (2, 5), (3, 5)): print(f'   p/q = {p}/{q}: electrons per turn through every wall, lowest band full: {moved(p, q):+.3f}'); out[f'slide{p}{q}'] = round(moved(p, q), 4)
if len(sys.argv) > 1: json.dump(out, open(sys.argv[1], 'w'), separators=(',', ':'))
