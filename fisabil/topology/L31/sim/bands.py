"""bands.py OUT.json : the lowest bands of the holes for several angles: width, distance to the next band, Chern number (phases of small squares), and the geometry: the metric g, the curvature F and how far the band is from the ideal case tr g = |F|.
The metric is found from the overlaps of neighbouring states, the curvature from their phases; no formula of the lecture is used."""
import json
import sys
import numpy as np
from moire import Moire

R = {'angle': []}
for deg in [float(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else (1.2, 1.4, 1.6, 1.8, 2., 2.2, 2.5, 3., 3.5, 4.):
    m = Moire(deg, 3.6); n = 12; E = np.zeros((n, n, 3)); u = np.empty((n + 1, n + 1), object)
    for i in range(n + 1):
        for j in range(n + 1):
            e, v = m.bands((i * m.b1 + j * m.b2) / n); u[i, j] = v
            if i < n and j < n: E[i, j] = e
    C = []; F = np.zeros((2, n, n))
    for b in (0, 1):
        for i in range(n):
            for j in range(n): p = [u[i, j][:, b], u[i + 1, j][:, b], u[i + 1, j + 1][:, b], u[i, j + 1][:, b]]; F[b, i, j] = -np.angle(np.prod([np.vdot(p[q], p[(q + 1) % 4]) for q in range(4)]))
        C.append(float(F[b].sum() / (2 * np.pi)))
    d1, d2 = m.b1 / n, m.b2 / n; J = np.linalg.inv(np.stack([[d1[0] ** 2, 2 * d1[0] * d1[1], d1[1] ** 2], [d2[0] ** 2, 2 * d2[0] * d2[1], d2[1] ** 2], [(d1 + d2)[0] ** 2, 2 * (d1 + d2)[0] * (d1 + d2)[1], (d1 + d2)[1] ** 2]])); T = np.zeros((n, n)); D = lambda x, y: 1 - abs(np.vdot(x, y)) ** 2
    for i in range(n):
        for j in range(n): x = u[i, j][:, 0]; g = J @ np.array([D(x, u[i + 1, j][:, 0]), D(x, u[i, j + 1][:, 0]), D(x, u[i + 1, j + 1][:, 0])]); T[i, j] = g[0] + g[2]
    cell = np.linalg.det(np.stack([d1, d2])); tr = float(T.sum() * cell / (2 * np.pi)); f = F[0] / cell; row = dict(deg=deg, width=float(np.ptp(E[..., 0])), gap=float(E[..., 1].min() - E[..., 0].max()), C=C, trace=tr, spread=float(f.std() / abs(f.mean()))); R['angle'].append(row); print({k: (np.round(v, 3).tolist()) for k, v in row.items()}, flush=True)
    if deg == 2.:
        path = []; pts = [np.zeros(2), m.b1 / 2, (m.b1 + m.b2) / 3, np.zeros(2)]
        for a, b in zip(pts, pts[1:]): path += [a + (b - a) * s for s in np.linspace(0, 1, 24, endpoint=False)]
        R['path'] = [m.bands(k)[0].round(3).tolist() for k in path]
json.dump(R, open(sys.argv[1], 'w'))
