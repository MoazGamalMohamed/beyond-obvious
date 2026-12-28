"""texture.py OUT.json : a hole that stays in the lower of its two layer states. At every point of the moire cell the lower state is an arrow (up: top layer, down: bottom layer).
The program follows the state round every small square, and adds the phases (the method of Lecture 7): the total is the number of flux quanta in one cell. It also counts how often the arrow covers the sphere, and gives the field in tesla."""
import json
import sys
import numpy as np
from moire import Moire

R = {'cells': []}
for deg in (2., 2.5, 3., 3.5, 3.7, 4.):
    m = Moire(deg); n = 72; a1 = np.array([np.sqrt(3) / 2, -.5]) * m.a; a2 = np.array([0, 1.]) * m.a; u = (np.arange(n + 1)) / n; r = u[:, None, None] * a1 + u[None, :, None] * a2
    t, b, x = m.potential(r); H = np.zeros((n + 1, n + 1, 2, 2), complex); H[..., 0, 0], H[..., 1, 1], H[..., 0, 1], H[..., 1, 0] = t, b, x, x.conj()
    e, v = np.linalg.eigh(H); s = v[..., 0]; link = lambda p, q: (p.conj() * q).sum(-1); loop = np.angle(link(s[:-1, :-1], s[1:, :-1]) * link(s[1:, :-1], s[1:, 1:]) * link(s[1:, 1:], s[:-1, 1:]) * link(s[:-1, 1:], s[:-1, :-1]))
    N = np.stack([2 * (s[..., 0].conj() * s[..., 1]).real, 2 * (s[..., 0].conj() * s[..., 1]).imag, abs(s[..., 0]) ** 2 - abs(s[..., 1]) ** 2], -1)

    def solid(p, q, w): return 2 * np.arctan2((p * np.cross(q, w)).sum(-1), 1 + (p * q).sum(-1) + (q * w).sum(-1) + (w * p).sum(-1))
    cover = (solid(N[:-1, :-1], N[1:, :-1], N[1:, 1:]) + solid(N[:-1, :-1], N[1:, 1:], N[:-1, 1:])).sum() / (4 * np.pi); flux = loop.sum() / (2 * np.pi); B = 4135.667 / m.area
    R['cells'].append(dict(deg=deg, a=m.a, area=m.area, flux=float(flux), cover=float(cover), tesla=float(B), density=1e14 / m.area)); print(f'{deg} deg: cell {m.a:.2f} nm, area {m.area:.1f} nm2, flux quanta {flux:+.4f}, arrow covers the sphere {cover:+.4f} times, mean field {B:.0f} T, one hole per cell = {1e14 / m.area:.2e} per cm2')
    if deg == 3.7:
        k = slice(None, None, 4); loc = loop / (2 * np.pi) * n * n * B; R['map'] = dict(n=N[k, k].round(3).tolist(), low=e[k, k, 0].round(2).tolist(), gap=float((e[..., 1] - e[..., 0]).min()), field=loc[k, k].round(0).tolist(), fmin=float(loc.min()), fmax=float(loc.max())); print('smallest distance of the two layer states', round(R['map']['gap'], 2), 'meV; local field from', round(loc.min()), 'to', round(loc.max()), 'T')
json.dump(R, open(sys.argv[1], 'w'))
