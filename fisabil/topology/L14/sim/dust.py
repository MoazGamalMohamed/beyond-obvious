"""dust.py OUT.json : what is left of the allowed energies when the big house grows without end.

The electron of the sheet can be followed along the diagonals of the houses instead of the columns. From every diagonal two bridges lead to the next one, one to the right and one upwards, and the two arrows add up:
the sheet becomes a chain without heights whose bridges are b_d = 2 t cos(pi phi d + theta). Where the two arrows cancel the chain is nearly cut. For phi = p/q the chain closes after q diagonals. Output:
  rings   for some fractions: (1) the largest difference between the band edges of the closed chain and those of Harper's equation; (2) total width of the bands from the closed chain
          with the smallest bridge as it is and with its sign changed; the bound 8 t sin(pi / 2q) proved in the notes, and the width from Harper's equation
  seen    phi = 55/144, 144/377, 377/987 (they approach the irrational (3 - sqrt 5)/2): number of gaps wider than a given width, and the exponent of its growth
Energies in units of t."""
import json, sys, time
from math import pi, sin, sqrt
import numpy as np
from butterfly import bands


def ring(p, q, sign):
    """chain of the diagonals at the angle where the energies reach the edges of the bands; sign = +1 or -1 on its weakest bridge"""
    d = np.arange(q); b = 2 * np.cos(pi * p * d / q + pi / (2 * q) + (0 if q % 2 == 0 else pi / 2)); w = np.argmin(abs(b)); b[w] *= sign; H = np.zeros((q, q))
    for j in range(q): H[j, (j + 1) % q] -= b[j]; H[(j + 1) % q, j] -= b[j]
    return np.linalg.eigvalsh(H), abs(b[w])


if __name__ == '__main__':
    t0 = time.time(); R = dict(rings=[], seen=[])
    for p, q in ((1, 3), (2, 5), (3, 8), (5, 13), (8, 21), (21, 55), (55, 144)):
        A, B = ring(p, q, 1), ring(p, q, -1); lo, hi = np.minimum(A[0], B[0]), np.maximum(A[0], B[0]); H = bands(p, q); d = max(abs(lo - H[:, 0]).max(), abs(hi - H[:, 1]).max())
        R['rings'].append([p, q, float(d), float((hi - lo).sum()), 8 * sin(pi / 2 / q), float((H[:, 1] - H[:, 0]).sum())]); print('phi = %d/%d: chain of the diagonals against Harper %.1e, width %.4f, bound %.4f, bound times q %.3f (4 pi = %.3f)' % (p, q, d, (hi - lo).sum(), 8 * sin(pi / 2 / q), 8 * q * sin(pi / 2 / q), 4 * pi))
    for p, q in ((55, 144), (144, 377), (377, 987)):
        H = bands(p, q); g = np.sort(H[1:, 0] - H[:-1, 1])[::-1]; g = g[g > 1e-9]; cut = np.geomspace(2, 2e-5, 26); N = [(int((g > c).sum())) for c in cut]
        R['seen'].append(dict(p=p, q=q, cut=cut.tolist(), N=N))
    s = R['seen'][-1]; x, y = np.log(np.array(s['cut'])), np.log(np.array(s['N'], float).clip(.1)); m = (np.array(s['cut']) < .3) & (np.array(s['cut']) > 3e-4); R['power'] = float(np.polyfit(x[m], y[m], 1)[0])
    R['few'] = [[c, int((g > c).sum())] for c in (1., .1, .01, .001)]; print('phi = 377/987: gaps wider than', ', '.join('%g t: %d' % tuple(f) for f in R['few']), '; number grows like (width)^%.2f' % R['power']); json.dump(R, open(sys.argv[1], 'w')); print('%.0f s' % (time.time() - t0))
