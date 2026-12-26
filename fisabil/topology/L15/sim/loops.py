"""loops.py OUT.json: the state is carried once round a loop on the doughnut of momenta. Which phase does it bring home?

The state of every point is taken from the bridges (the lower ladder), and only the overlaps of neighbours on the loop are used: gamma = - arg of their product (Lecture 6).
1. loops    round the first tip, round the second, round both, round neither. Theory: half of the solid angle that the state arrow sees: pi, pi, 0, 0 (all modulo 2 pi).
2. raised   the first atom raised by m, the second lowered. Theory: gamma = pi (1 - m / E) with E = sqrt((v q)^2 + m^2).
3. turns    how often h turns round zero on the four sides of every tile of the whole doughnut. Theory: +1 at one tip, -1 at the other, 0 elsewhere, 0 in the sum, for any strengths of the bridges."""
import json, sys
from math import pi, sqrt
import numpy as np
from honey import TIP, V, h, steps


def state(k, m=0.):
    z = h(*steps(k)); e = np.sqrt(np.abs(z)**2 + m * m); a = np.stack([m - e, -z], -1); return a / np.linalg.norm(a, axis=-1, keepdims=True)                # lower ladder of ((m, -h*), (-h, -m))


def carried(k, m=0.): u = state(k, m); return float(-np.angle(np.prod(np.einsum('ij,ij->i', u.conj(), np.roll(u, -1, 0)))))


circle = lambda c, r, n=720: np.asarray(c) + r * np.stack([np.cos(np.arange(n) * 2 * pi / n), np.sin(np.arange(n) * 2 * pi / n)], -1)
if __name__ == '__main__':
    R = {}; K = TIP; second = np.array([2 * pi / (3 * sqrt(3)), 2 * pi / 3])                                                    # a corner of the hexagon next to the first tip: it is the second tip, seen from the next field of the map
    mid = (K + second) / 2; R['loops'] = dict(first=carried(circle(K, .4)), second=carried(circle(-K, .4)), both=carried(circle(mid, 1.05)), none=carried(circle([0, 0], .8))); print({k: round(v / pi, 6) for k, v in R['loops'].items()}, 'x pi'); print('|h| at the two tips: %.1e %.1e' % (abs(h(*steps(K))), abs(h(*steps(second)))))
    R['raised'] = []
    for q in (.02, .05, .1, .2):
        for m in (.02, .1): g = carried(circle(K, q), m) % (2 * pi); f = pi * (1 - m / sqrt((V * q)**2 + m * m)); R['raised'].append([q, m, g, f]); print('q = %.2f, m = %.2f: gamma = %.4f pi, theory %.4f pi' % (q, m, g / pi, f / pi))
    N = 300; k = (np.arange(N) + .37) * 2 * pi / N; R['turns'] = []; rng = np.random.default_rng(1)
    for i in range(6):
        t = (1., 1., 1.) if i == 0 else tuple(rng.uniform(.6, 1.4, 3)); z = h(k[:, None], k[None], t); d = lambda a, b: np.angle(b / a); r, u = np.roll(z, -1, 0), np.roll(z, -1, 1); ru = np.roll(r, -1, 1)
        w = np.round((d(z, r) + d(r, ru) + d(ru, u) + d(u, z)) / (2 * pi)).astype(int); R['turns'].append(dict(t=t, plus=int((w > 0).sum()), minus=int((w < 0).sum()), total=int(w.sum()))); print('bridges %.2f %.2f %.2f: tiles with a turn +1: %d, -1: %d, sum over the doughnut %d' % (*t, (w > 0).sum(), (w < 0).sum(), w.sum()))
    json.dump(R, open(sys.argv[1], 'w'))
