"""hourglass.py OUT.json : bands that must cross because half a step is part of the symmetry (glide).

Chain with two places in a cell, half a step apart, one orbital with spin on each, twice (8 states). Glide: mirror (i s_z on the spin) followed by half a step. Time reversal T = i s_y K. All hoppings random.
On the line from k = 0 to k = pi the program sorts nothing: it looks for the smallest distance between the 2nd and 3rd levels of every group of four. Then the glide is broken and the search repeated."""
import json
import sys
import numpy as np
from scipy.optimize import minimize_scalar


def chain(rng, glide, dbl=2, reach=2):
    """h[d] = hopping by d half steps between places (matrix 2 dbl x 2 dbl); with the glide it is the same from both places and commutes with s_z; T: h real structure"""
    n = 2 * dbl; sy = np.kron(np.array([[0, -1j], [1j, 0]]), np.eye(dbl)); sz = np.kron(np.diag([1., -1]), np.eye(dbl)); out = {}
    for place in (0, 1):
        for d in range(0, 2 * reach):
            m = .6 ** d * (rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))); m = (m + sy @ m.conj() @ sy) / 2
            if glide: m = (m + sz @ m @ sz) / 2; m = out[0, d] if place else m
            out[place, d] = m if d else (m + m.conj().T) / 2
    def H(k):
        X = np.zeros((2 * n, 2 * n), complex)
        for (p, d), m in out.items():
            q = p + d; a = np.exp(1j * k * (q // 2)); i, j = p * n, (q % 2) * n; X[i:i + n, j:j + n] += m * a / (1 if d else 2); X[j:j + n, i:i + n] += m.conj().T * np.conj(a) / (1 if d else 2)
        return X
    return H


if __name__ == '__main__':
    rng = np.random.default_rng(28); R = dict(glide=[], broken=[]); K = np.linspace(0, np.pi, 121)
    for t in range(12):
        for name, g in (('glide', True), ('broken', False)):
            H = chain(rng, g); E = np.array([np.linalg.eigvalsh(H(k)) for k in K]); best = []
            for q in (0, 4):
                f = lambda k: (lambda e: e[q + 2] - e[q + 1])(np.linalg.eigvalsh(H(k))); d = E[:, q + 2] - E[:, q + 1]; c = [i for i in range(1, len(K) - 1) if d[i] <= d[i - 1] and d[i] <= d[i + 1]] or [int(d.argmin())]
                best.append(min(float(minimize_scalar(f, bounds=(K[max(i - 1, 0)], K[min(i + 1, len(K) - 1)]), method='bounded', options=dict(xatol=1e-12)).fun) for i in c))
            R[name].append(best)
            if t == 0: R[name + '_levels'] = E.tolist(); print('pairs at 0:', np.round(E[0][::2] - E[0][1::2], 9), 'at pi:', np.round(E[-1][::2] - E[-1][1::2], 9))
    R['k'] = K.tolist(); [print(n, ['%.0e' % x for y in R[n] for x in y]) for n in ('glide', 'broken')]; json.dump(R, open(sys.argv[1], 'w'))
