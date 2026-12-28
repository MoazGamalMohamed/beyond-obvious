"""problems.py OUT.json : the answers of the problems of the notes, each found a second time in another way than in the notes."""
import json
import sys
from math import gcd
import numpy as np
from edge import conductance
from moire import A0, Moire

R = {}

# 1: twist of 3 degrees
m = Moire(3.); R['cell'] = dict(a=m.a, area=m.area, tesla=4135.667 / m.area, density=2 / 3 / m.area)

# 2: graphene on boron nitride: difference of the shortest reciprocal vectors as plain vectors
def period(deg, d, a=.246):
    g = lambda s, t: 4 * np.pi / np.sqrt(3) / s * np.array([np.cos(t), np.sin(t)]); return 4 * np.pi / np.sqrt(3) / np.linalg.norm(g(a, 0) - g(a * (1 + d), np.radians(deg)))
lo, hi = 0., 3.
for _ in range(60): mid = (lo + hi) / 2; lo, hi = (mid, hi) if period(mid, .018) > 11.5 else (lo, mid)
R['graphene'] = dict(largest=period(0, .018), angle=lo)

# 3 and 4: how often the Bloch vector covers the sphere when the phase phi, or an electric field that adds u to V1 - V2, is changed
def cover(phi=None, u=0., deg=3.7, n=90):
    import moire
    old = moire.PHI; moire.PHI = old if phi is None else np.radians(phi); q = Moire(deg); a1 = np.array([np.sqrt(3) / 2, -.5]) * q.a; a2 = np.array([0, 1.]) * q.a; s = (np.arange(n + 1) + .37) / n
    t, b, x = q.potential(s[:, None, None] * a1 + s[None, :, None] * a2); moire.PHI = old; d = np.stack([x.real, -x.imag, (t - b + u) / 2], -1); size = np.linalg.norm(d, axis=-1); N = -d / size[..., None]
    solid = lambda p, q, w: 2 * np.arctan2((p * np.cross(q, w)).sum(-1), 1 + (p * q).sum(-1) + (q * w).sum(-1) + (w * p).sum(-1))
    return float((solid(N[:-1, :-1], N[1:, :-1], N[1:, 1:]) + solid(N[:-1, :-1], N[1:, 1:], N[:-1, 1:])).sum() / 4 / np.pi)
R['phase'] = {f: cover(f) for f in (-91, -45, -5, 5, 45, 91)}; lo, hi = 0., 300.
for _ in range(24): mid = (lo + hi) / 2; lo, hi = (mid, hi) if abs(cover(u=mid)) > .5 else (lo, mid)
R['field'] = dict(last_covered=lo, before=cover(u=.9 * lo), after=cover(u=1.1 * lo))

# 5: the ideal band (1, k): metric and curvature from overlaps of neighbours, sum of the curvature over a large part of the plane
def state(x, y): v = np.array([1, x - 1j * y]); return v / np.linalg.norm(v)
h = 1e-3; worst = 0
for x, y in ((0, 0), (.4, -.3), (1.2, .8)):
    p = [state(x, y), state(x + h, y), state(x + h, y + h), state(x, y + h)]; gxx = 1 - abs(np.vdot(p[0], p[1])) ** 2; gyy = 1 - abs(np.vdot(p[0], p[3])) ** 2
    F = abs(np.angle(np.vdot(p[0], p[1]) * np.vdot(p[1], p[2]) * np.vdot(p[2], p[3]) * np.vdot(p[3], p[0]))); worst = max(worst, abs((gxx + gyy) / F - 1))
r = np.tan(np.linspace(0, np.pi / 2, 400)[:-1]); w = [np.array([state(a * np.cos(t), a * np.sin(t)) for t in np.linspace(0, 2 * np.pi, 121)[:-1]]) for a in r]; total = 0
for a, b in zip(w[:-1], w[1:]):
    o = lambda p, q: (p.conj() * q).sum(-1); total += np.angle(o(a, b) * o(b, np.roll(b, -1, 0)) * o(np.roll(b, -1, 0), np.roll(a, -1, 0)) * o(np.roll(a, -1, 0), a)).sum()
R['ideal'] = dict(trace_against_curvature=float(worst), chern=float(abs(total) / 2 / np.pi))

# 7: total momentum when one flux quantum passes: count of steps until the group comes back (27 cells as a sheet with sides 9 and 3, 21 cells as a ring of 21)
R['groups'] = {'9 on 27': 9 // gcd(9, 9), '7 on 21': 21 // gcd(7, 21)}

# 9: voltage between contacts 3 and 4 when the current goes from 1 to 2: the four equations of the ring, solved directly
g = 1.5; G = np.zeros((4, 4))
for i in range(4):
    for j in ((i + 1) % 4, (i - 1) % 4): G[i, i] += g; G[i, j] -= g
V = np.linalg.pinv(G) @ np.array([1, -1, 0, 0]); R['far'] = dict(units_of_h_over_e2=float(V[3] - V[2]), ohm=float((V[3] - V[2]) * 25812.807))
R['ring'] = [conductance(1., *x) for x in (((0, 3), (1, 2)), ((0,), (1, 2)), ((0,), (1,)), ((0,), (2,)))]

# 11: cell of the Hall crystal, and the energy that the entropy ln 2 gives at 0.2 K against the repulsion
R['crystal'] = dict(area1=11.5 ** 2 * 3 ** .5 / 2, area_half=11.5 ** 2 * 3 ** .5, meV=.2 * .08617 * np.log(2), repulsion=1439.964 / 5 / 11.5)
json.dump(R, open(sys.argv[1], 'w'), indent=1); print(json.dumps(R, indent=1))
