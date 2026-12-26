"""zoom.py OUT.json : the butterfly inside the butterfly.

The whole picture lies between the fluxes 0/1 and 1/1, with its centre at 1/2. Between 1/3 and 2/5 there is a small copy of it, centre 3/8, round the energy zero. The map
    p / q  ->  (p + q) / (2 p + 3 q)
carries 0/1, 1/2, 1/1 to 1/3, 3/8, 2/5. Used again and again it gives copies inside copies: 4/11, 11/30, 7/19 and so on; they shrink to phi* = (sqrt(3) - 1) / 2.
Nothing of this map is used in the calculation of the energies: we take the fluxes that it names, diagonalise Harper's matrix for each, and look at what comes out.
Output: for the levels 1, 2, 3 the band edges of the copy, its window in flux and energy, and the factors by which flux and energy shrink from level to level
(flux: (2 + sqrt(3))^2 = 13.93 for deep copies). Energies in units of t."""
import json, sys, time
from math import gcd, pi, sqrt
import numpy as np
from butterfly import bands, fractions

DEEP = {1: 36, 2: 21, 3: 8}                                         # level: largest q of the fractions of the first picture that are carried there


def carry(p, q, n):
    for _ in range(n): p, q = p + q, 2 * p + 3 * q
    return p, q


def middle(p, q):
    """half width of the band round the energy zero (odd q)"""
    b = bands(p, q)[q // 2]; return float(b[1] - b[0]) / 2


if __name__ == '__main__':
    t0 = time.time(); star = (sqrt(3) - 1) / 2; R = dict(star=star, levels=[]); prev = (0., 1., 4.)
    for n, Q in DEEP.items():
        a, c, b = carry(0, 1, n), carry(1, 2, n), carry(1, 1, n); h = max(middle(*a), middle(*b)); rows = []
        for p, q in fractions(Q):
            P, S = carry(p, q, n); e = bands(P, S); e = e[(e[:, 1] > -1.35 * h) & (e[:, 0] < 1.35 * h)]; rows.append([P, S, e.round(7).ravel().tolist()])
        R['levels'].append(dict(n=n, ends=[a, c, b], half=[middle(*a), middle(*b)], h=h, rows=rows)); w = b[0] / b[1] - a[0] / a[1]
        print('level %d: from %d/%d over %d/%d to %d/%d, %d rows, largest matrix %d; half width of the middle band at the two ends %.6f %.6f; flux shrinks %.3f, energy %.3f times; %.0f s' % (n, *a, *c, *b, len(rows), max(r[1] for r in rows), *R['levels'][-1]['half'], (prev[1] - prev[0]) / w, prev[2] / h, time.time() - t0), flush=True)
        prev = (a[0] / a[1], b[0] / b[1], h)
    print('expected for deep copies: flux %.3f' % (2 + sqrt(3))**2); json.dump(R, open(sys.argv[1], 'w'))
