"""ocean.py OUT.json : waves of a thin layer of water on a turning Earth (shallow water equations), near the equator. Three numbers at every point: u (current to the east), v (to the north), h (extra thickness).
  du/dt = f v - c dh/dx,   dv/dt = -f u - c dh/dy,   dh/dt = -c (du/dx + dv/dy).   f is the Coriolis parameter; it changes sign at the equator.
Units: c = 1 and beta = df/dy = 1, so a length is sqrt(c/beta) and a time 1/sqrt(c beta). For the Pacific c = 2.4 m/s (Kessler, McPhaden, Weickmann 1995): 324 km and 1.56 days.
1. levels: all frequencies for every k along the equator, and the branches that rise through the gap at the equator, for several profiles f(y).
2. sphere: Chern numbers of the three bands around the point k = 0, f = 0, from the phases of small patches.
3. film: a bump of warm water in the west of a closed basin, moved forward in time by the equations alone.
No solution of the equations is given to the program; the formulas of Matsuno are used only for the comparison."""
import json
import os
import sys
os.environ.setdefault('OMP_NUM_THREADS', '1'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
import numpy as np

C, BETA = 2.4, 2 * 7.292e-5 / 6.371e6; UNIT = dict(km=(C / BETA) ** .5 / 1e3, days=1 / (C * BETA) ** .5 / 86400); R = dict(unit=UNIT); print(UNIT)


def levels(f, k, L=8., n=110):
    """u, h on the points j, v between them; walls at +-L. With v -> i v the matrix is real."""
    y = np.linspace(-L, L, n); d = y[1] - y[0]; m = (y[1:] + y[:-1]) / 2; F = f(m); i = np.arange(n - 1); H = np.zeros((3 * n - 1,) * 2); H[np.arange(n), n + np.arange(n)] = k
    for s, q in ((0, -1), (1, 1)): H[2 * n + i, i + s] = -F / 2; H[2 * n + i, n + i + s] = -q / d
    H = H + H.T; e, w = np.linalg.eigh(H); p = w[:n] ** 2 + w[n:2 * n] ** 2; p[1:-1] += (w[2 * n:-1] ** 2 + w[2 * n + 1:] ** 2) / 2; return e, (p * (abs(y) < L / 2)[:, None]).sum(0), w, y


PROFILE = {'straight': lambda y: y, 'smooth step': lambda y: 2 * np.tanh(y / 2), 'steeper step': lambda y: 2 * np.tanh(y / .8), 'crooked': lambda y: 2 * np.tanh(y / 1.5) + .5 * np.sin(2.3 * y) * np.exp(-y * y / 9)}
R['count'] = {}; MID = .8
for name, f in PROFILE.items():
    E = [levels(f, k)[:2] for k in np.linspace(-4, 4, 61)]; up = down = 0
    for (a, na), (b, nb) in zip(E[:-1], E[1:]):
        here = (na + nb) / 2 > .5; up += int(((a < MID) & (b >= MID) & here).sum()); down += int(((a >= MID) & (b < MID) & here).sum())
    R['count'][name] = [up, down]; y = np.linspace(-4, 4, 41); R.setdefault('profile', {})[name] = np.round(f(y), 3).tolist()
print('branches that rise and fall through', MID, 'at the equator:', R['count'])

R['levels'] = []; worst = 0
for k in np.linspace(-3, 3, 61):
    e, near, w, y = levels(PROFILE['straight'], k, 8., 140); s = (near > .8) & (e > .004) & (e < 3.4); R['levels'].append([round(float(k), 3), [round(float(x), 4) for x in e[s]]])
    for t in ([k] if k > .35 else []) + [k / 2 + (k * k / 4 + 1) ** .5]: worst = max(worst, float(min(abs(e - t))))
R['matsuno'] = worst; print('largest distance from the two formulas of Matsuno', round(worst, 4))
e, near, w, y = levels(PROFILE['straight'], 1., 8., 140); R['shape'] = {}
for name, t in (('kelvin', 1.), ('yanai', .5 + 1.25 ** .5)):
    j = np.argmin(abs(e - t)); q = w[:, j]; n = len(y); h = q[n:2 * n]; R['shape'][name] = dict(y=y[::4].round(2).tolist(), h=(h / abs(h).max() * np.sign(h[np.argmax(abs(h))]))[::4].round(3).tolist(), v=float((q[2 * n:] ** 2).sum()))
print('share of the north-south current: Kelvin', R['shape']['kelvin']['v'], 'Yanai', R['shape']['yanai']['v'])

# 2: sphere around the crossing point
nt, nf = 24, 48; T, P = np.linspace(1e-4, np.pi - 1e-4, nt + 1), np.linspace(0, 2 * np.pi, nf + 1); V = np.zeros((nt + 1, nf + 1, 3, 3), complex)
for i, t in enumerate(T):
    for j, p in enumerate(P[:-1]):
        a, b, f = np.sin(t) * np.cos(p), np.sin(t) * np.sin(p), np.cos(t); V[i, j] = np.linalg.eigh(np.array([[0, 1j * f, a], [-1j * f, 0, b], [a, b, 0]]))[1]
V[:, -1] = V[:, 0]; ov = lambda x, z: np.einsum('ijkn,ijkn->ijn', x.conj(), z); F = np.angle(ov(V[:-1, :-1], V[1:, :-1]) * ov(V[1:, :-1], V[1:, 1:]) * ov(V[1:, 1:], V[:-1, 1:]) * ov(V[:-1, 1:], V[:-1, :-1])); R['sphere'] = (F.sum((0, 1)) / 2 / np.pi).round(6).tolist(); print('Chern numbers around the point', R['sphere'])

# 3: closed basin 15000 km by 5200 km, bump in the west; grid of u, v, h with shifted places, leapfrog-like step (u, v first, then h)
Lx, Ly, d = 46., 8., .2; nx, ny = int(Lx / d), int(2 * Ly / d); u, v, h = np.zeros((nx + 1, ny)), np.zeros((nx, ny + 1)), np.zeros((nx, ny)); x = (np.arange(nx) + .5) * d; yh = -Ly + (np.arange(ny) + .5) * d; yv = -Ly + np.arange(ny + 1) * d
h[:] = np.exp(-((x[:, None] - 9) / 2.6) ** 2 - (yh[None] / 1.1) ** 2); dt = .4 * d; film = []; track = []
for step in range(int(62 / dt) + 1):
    t = step * dt
    if step % int(round(2 / dt)) == 0: film.append(np.round(100 * h[::3, ::3]).astype(int).tolist())
    if step % int(round(1 / dt)) == 0:
        q = h[:, abs(yh) < .5].mean(1); track.append([round(t, 2), round(float(x[np.argmax(q)]), 2), round(float(q.max()), 3), round(float((u ** 2).sum() + (v ** 2).sum() + (h ** 2).sum()), 2)])
    vu = np.zeros_like(u); vu[1:-1] = (v[1:, :-1] + v[:-1, :-1] + v[1:, 1:] + v[:-1, 1:]) / 4; u[1:-1] += dt * (yh * vu[1:-1] - (h[1:] - h[:-1]) / d)
    uv = (u[:-1, :-1] + u[1:, :-1] + u[:-1, 1:] + u[1:, 1:]) / 4; v[:, 1:-1] += dt * (-yv[1:-1] * uv - (h[:, 1:] - h[:, :-1]) / d); h -= dt * ((u[1:] - u[:-1]) + (v[:, 1:] - v[:, :-1])) / d
R['film'] = dict(Lx=Lx, Ly=Ly, every=2, h=film); R['track'] = track; a, b = track[8], track[26]; R['speed'] = (b[1] - a[1]) / (b[0] - a[0]); print('speed of the crest', round(R['speed'], 3), 'c =', round(R['speed'] * C, 2), 'm/s; energy', track[0][3], '->', track[-1][3]); print(track[::4])
json.dump(R, open(sys.argv[1], 'w'), separators=(',', ':'))
