#!/usr/bin/env python3
"""Lecture 9: where do two extra electrons go in polyacetylene? Carbon atoms on springs with the numbers of Su, Schrieffer and Heeger (1979): bridge T - ALPHA (u_(j+1) - u_j), spring K/2 (u_(j+1) - u_j)^2.
  plastic.py OUT.json    a ring of N atoms relaxes with N electrons (pairs), then with N + 2 electrons, from the pattern of pairs with a little noise. Nobody tells it to build walls."""
import json, sys
import numpy as np
from scipy.optimize import minimize
T, ALPHA, K = 2.5, 4.1, 21.                                                    # bridge (eV), change of the bridge per angstrom, spring (eV per square angstrom): polyacetylene, as in Lecture 8 (Su, Schrieffer, Heeger 1980)
def energy(u, ne):
    n = len(u); s = np.roll(u, -1) - u; t = T - ALPHA * s; H = np.zeros((n, n)); j = np.arange(n); H[j, (j + 1) % n] = H[(j + 1) % n, j] = -t
    E, V = np.linalg.eigh(H); f = np.zeros(n); f[:ne // 2] = 2; g = 2 * ALPHA * ((V * np.roll(V, -1, 0)) * f).sum(1) + K * s; return (E * f).sum() + K / 2 * (s**2).sum(), np.roll(g, 1) - g, E, V
def relax(u, ne, film=None):
    r = minimize(lambda x: energy(x, ne)[:2], u, jac=True, method='L-BFGS-B', callback=(lambda x: film.append(x.copy())) if film is not None else None, options={'maxiter': 6000, 'maxfun': 9000, 'ftol': 1e-15, 'gtol': 1e-8}); return r.x - r.x.mean(), r.fun, r.nit
if __name__ == '__main__':
    N = 200; j = np.arange(N); rng = np.random.default_rng(79); out = {}
    u0, E0, _ = relax(.04 * (-1.)**j, N); ev = energy(u0, N)[2]; gap = ev[N // 2] - ev[N // 2 - 1]; print(f'pairs: u = {np.abs(u0).mean():.4f} Angstrom, gap {gap:.3f} eV')
    g = energy(u0, N + 2)[0] - E0; print(f'two electrons put into the upper band, atoms held still: {g:.3f} eV')
    film = [u0]; u1, E1, it = relax(u0 + .002 * rng.normal(size=N), N + 2, film); s = (-1.)**j * u1; ev1, V1 = energy(u1, N + 2)[2:]; mid = np.where(abs(ev1) < .25 * gap)[0]; f = np.convolve(np.r_[s[-2:], s, s[:2]], np.ones(5) / 5, 'valid'); c = np.where(np.sign(f) != np.sign(np.roll(f, 1)))[0]
    print(f'atoms free to move: {E1 - E0:.3f} eV after {it} steps, so {1 - (E1 - E0) / g:.0%} less energy; the pattern changes sign at the atoms {c.tolist()}; levels near the middle of the gap: {np.round(ev1[mid], 3)}')
    print(f'one wall costs {(E1 - E0) / 2:.3f} eV; long-wall formula 2/pi x half gap = {2 / np.pi * gap / 2:.3f} eV')
    if len(c):
        x = np.arange(-40, 41); y = np.roll(s, 40 - c[0])[:81]; y = y * np.sign(y[-1]); l = min(np.linspace(2, 30, 281), key=lambda l: ((y - np.abs(u0).mean() * np.tanh((x + .5) / l))**2).sum()); print(f'shape of a wall: tanh with width {l:.1f} atoms')
        q = 2 * (V1[:, :N // 2 + 1]**2).sum(1) - 1; q = np.convolve(np.r_[q[-1], q, q[0]], [.25, .5, .25], 'valid'); w = np.arange(-25, 26); print('extra electrons around each wall:', [round(float(q[(k + w) % N].sum()), 2) for k in c])
        out = {'s': [round(float(v), 4) for v in s], 'q': [round(float(v), 4) for v in q], 'levels': [round(float(e), 3) for e in ev1], 'pairs': [round(float(e), 3) for e in ev], 'cost': [round(float(g), 3), round(float(E1 - E0), 3)], 'width': round(float(l), 1)}
    if len(c):                                                                  # about 25 pictures of the way down: smoothed pattern of the pairs, energy above the ring of pairs, the two levels nearest to the middle
        P = [x - x.mean() for x in film]; e = [energy(x, N + 2) for x in P]; k = np.unique(np.r_[0, np.geomspace(1, len(P) - 1, 30).round().astype(int)]); shift = 60 - c[0]
        out['film'] = [dict(s=[round(float(v), 4) for v in np.roll(np.convolve(np.r_[(-1.)**j[-1:] * P[i][-1:], (-1.)**j * P[i], P[i][:1]], [.25, .5, .25], 'valid'), shift)], e=round(float(e[i][0] - E0), 3), lv=[round(float(v), 3) for v in e[i][2][N // 2 - 1:N // 2 + 1]]) for i in k]; print(len(k), 'pictures of the way down')
    if len(sys.argv) > 1: json.dump(out, open(sys.argv[1], 'w'), separators=(',', ':'))
