"""pictures.py OUT.json: lines and maps for the figures of the notes, from the three bridges alone. Every energy and state is found by diagonalizing the matrix of one house, ((m, -h*), (-h, -m)).

1. path     the energies along the way  centre of the cake -> first tip -> middle of a side -> centre,  for equal atoms and for m = 0.2 t.
2. warp     energy over v q in 72 directions round the first tip. Theory: 1 - (q b / 4) cos(3 theta) to first order in q.
3. arrows   the state arrow (the averages of the three Pauli matrices) of the upper ladder on a circle round each tip.
4. turning  the direction of h on a fine net of the cake, and the tiles round which h turns.
5. density  the curvature of the lower ladder on a line through each tip, from the phases of small tiles, for three values of m. Theory: (v)^2 m / 2 E^3 at the first tip, the opposite at the second."""
import json, sys, time
from math import pi, sqrt
import numpy as np
from honey import TIP, V, h, steps

t0 = time.time(); R = {}; S = (np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]))


def house(k, m=0.):
    z = h(*steps(k)); H = np.zeros(z.shape + (2, 2), complex); H[..., 0, 0] = m; H[..., 1, 1] = -m; H[..., 1, 0] = -z; H[..., 0, 1] = -np.conj(z); return H


# 1. path
G, K, M = np.zeros(2), TIP, np.array([pi / sqrt(3), pi / 3]); way, at, R['path'] = [], 0., []
for a, b, n in ((G, K, 80), (K, M, 40), (M, G, 70)):
    for u in np.arange(n) / n: way.append((at + u * np.linalg.norm(b - a), *(a + u * (b - a))))
    at += np.linalg.norm(b - a)
way.append((at, 0., 0.)); way = np.array(way)
for m in (0., .2): e = np.linalg.eigvalsh(house(way[:, 1:], m)); R['path'].append(dict(m=m, s=way[:, 0].tolist(), low=e[:, 0].tolist(), up=e[:, 1].tolist()))
R['corners'] = [0., float(np.linalg.norm(K)), float(np.linalg.norm(K) + np.linalg.norm(M - K)), float(at)]; print('energies at the four corners:', [round(float(np.linalg.eigvalsh(house(p))[1]), 4) for p in (G, K, M, G)], 'expected 3, 0, 1, 3')
# 2. warp
th = np.arange(72) * pi / 36; u = np.stack([np.cos(th), np.sin(th)], -1); R['warp'] = dict(theta=th.tolist())
for q in (.1, .3): e = np.linalg.eigvalsh(house(TIP + q * u))[:, 1] / (V * q); R['warp'][str(q)] = e.tolist(); print('q = %.1f / b: largest difference from 1 - (q / 4) cos 3 theta: %.4f' % (q, np.abs(e - 1 + q / 4 * np.cos(3 * th)).max()))
# 3. arrows
R['arrows'] = {}
for name, tip in (('first', TIP), ('second', -TIP)):
    v = np.linalg.eigh(house(tip + .02 * u[::6]))[1][..., 1]; R['arrows'][name] = [[float(np.real(np.vdot(c, s @ c))) for s in S] for c in v]
    a = np.unwrap([np.arctan2(y, x) for x, y, _ in R['arrows'][name] + R['arrows'][name][:1]]); print(name, 'tip: the arrow makes %+.3f turns while q makes one; largest third component %.1e' % ((a[-1] - a[0]) / 2 / pi, max(abs(r[2]) for r in R['arrows'][name])))
# 4. turning
N = 72; k = -pi + 2 * pi * (np.arange(N + 1)) / N; z = h(k[:, None], k[None]); step = lambda a, b: np.angle(b / a); w = step(z[:-1, :-1], z[1:, :-1]) + step(z[1:, :-1], z[1:, 1:]) + step(z[1:, 1:], z[:-1, 1:]) + step(z[:-1, 1:], z[:-1, :-1]); w = np.rint(w / 2 / pi).astype(int)
R['turning'] = dict(N=N, angle=np.round(np.angle(z[:-1, :-1]), 4).tolist(), tiles=[[float(k[i] + pi / N), float(k[j] + pi / N), int(w[i, j])] for i, j in np.argwhere(w)]); print('tiles with a turn of h (k1, k2, turns):', [[round(v, 3) for v in t] for t in R['turning']['tiles']])
# 5. density
R['density'] = []
for m in (.1, .2, .4):
    d = .004; q = np.linspace(-.45, .45, 61)
    for name, tip in (('first', TIP), ('second', -TIP)):
        C = np.stack([tip + np.stack([q + sx * d / 2, 0 * q + sy * d / 2], -1) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]); s = np.linalg.eigh(house(C, m))[1][..., 0]; p = np.prod([np.einsum('ij,ij->i', s[i].conj(), s[(i + 1) % 4]) for i in range(4)], 0)
        R['density'].append(dict(m=m, tip=name, q=q.tolist(), F=(-np.angle(p) / d**2).tolist()))
    f = V * V * m / (2 * (V * V * q * q + m * m)**1.5); print('m = %.1f t: curvature at the first tip %.4f, formula v^2 / 2 m^2 = %.4f; second tip %.4f' % (m, R['density'][-2]['F'][30], f[30], R['density'][-1]['F'][30]))
json.dump(R, open(sys.argv[1], 'w')); print('%.1f s' % (time.time() - t0))
