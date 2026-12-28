"""hole.py OUT.json : one flux quantum more than the ground state needs, 2Q = 3 (N - 1) + 1, and a sharp tip above the north pole that pushes electrons away. How much charge is missing under the tip?
The electrons repel each other by 1/r. Far from the tip the sheet shows its own density; the charge missing is the density of the far half of the sphere times the whole area, minus N. No third is put in."""
import json
import sys
import numpy as np
from scipy.special import betainc
from sphere import coulomb, levels, occupation


def density(n, Q2, x):
    """electrons per flux quantum (density times 2 pi l^2) at cos(theta) = x, from the occupations of the orbitals"""
    from math import lgamma
    p = np.arange(Q2 + 1); b = np.exp(lgamma(Q2 + 1) - np.array([lgamma(a + 1) + lgamma(Q2 - a + 1) for a in p])); c, s = (1 + x) / 2, (1 - x) / 2; return (Q2 + 1) / Q2 * sum(n[a] * b[a] * c ** a * s ** (Q2 - a) for a in p)


if __name__ == '__main__':
    R = {'holes': [], 'x': None}; x = np.linspace(1, -1, 401); w = np.gradient(-x); R['x'] = x.tolist()
    for N in (5, 6, 7, 8, 9):
        for extra in (0, 1, 2):
            Q2 = 3 * (N - 1) + extra
            if extra == 2 and N > 7: continue
            tip = [.6 if a == Q2 else 0. for a in range(Q2 + 1)]
            if extra == 2: tip[Q2 - 1] = .6
            M2 = -N * extra if extra else 0; best = None                       # sectors around the expected one are searched too; the lowest energy decides
            for m in ([0] if extra == 0 else [M2 - 4, M2 - 2, M2, M2 + 2, M2 + 4]):
                e, _, u, B = levels(N, Q2, coulomb(Q2), 2, M2=m, one=tip, L=False)
                if best is None or e[0] < best[0]: best = (float(e[0]), m, occupation(u[:, 0], B, Q2))
            n = best[2]; r = density(n, Q2, x); far = float((r * w)[x < -.0].sum() / w[x < -.0].sum()); missing = far * Q2 - N                 # Q2 flux quanta pierce the sphere
            R['holes'].append(dict(N=N, extra=extra, M2=best[1], expected=M2, missing=missing, far=far, rho=r.round(5).tolist())); print('N', N, 'extra flux', extra, 'M', best[1] / 2, 'density far away', round(far, 4), 'missing charge', round(missing, 4))
    json.dump(R, open(sys.argv[1], 'w'))
