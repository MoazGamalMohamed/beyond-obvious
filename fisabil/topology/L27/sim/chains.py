"""chains.py OUT.json [CELLS] [NOISE] : ten noisy chains, one for every symmetry class, and the silent states at their ends.

The smallest Dirac matrices of a class in one direction (found by masses.smallest) are put on a chain:
  H(k) = sin(k) G_1 + (mu - cos k) G_0,  mu = 0.4  (between k = 0 and k = pi the mass changes its sign).
n copies of the chain are laid side by side and every site and every bond gets a random matrix that obeys T, C and S but nothing else.
The program counts the states of zero energy at one end. Nothing is assumed about how many there should be.
"""
import json
import sys
import numpy as np
from classes import CLASSES, mat
from masses import smallest

L = int(sys.argv[2]) if len(sys.argv) > 2 else 60
W = float(sys.argv[3]) if len(sys.argv) > 3 else .5
MU = .4


def symmetric_noise(m, n, L, rng):
    """random hermitian matrix that joins only neighbours and obeys the symmetries, which act site by site"""
    b = 2 ** m['q'] * n; X = np.zeros((b * L, b * L), complex); g = lambda: (rng.normal(size=(b, b)) + 1j * rng.normal(size=(b, b))) / np.sqrt(b)  # same strength for every size
    for i in range(L):
        X[b * i:b * i + b, b * i:b * i + b] = g() / 2
        if i + 1 < L:
            X[b * i:b * i + b, b * i + b:b * i + 2 * b] = g() / 2
    X = X + X.conj().T; e = np.eye(n * L)
    # order of the indices: site, copy, inner space -> the inner matrices act on the last factor
    B = lambda w: np.kron(e, mat(w))
    if m['UT'] is not None:
        u = B(m['UT']); X = (X + u @ X.conj() @ u.conj().T) / 2
    if m['UC'] is not None:
        u = B(m['UC']); X = (X - u @ X.conj() @ u.conj().T) / 2
    if m['S'] is not None:
        s = B(m['S']); X = (X - s @ X @ s) / 2
    return X


def chain(m, n, L, noise, rng):
    g0, g1 = mat(m['G0']), mat(m['G'][0]); e = np.eye(n); up = np.eye(L, k=1)
    H = np.kron(np.eye(L), np.kron(e, MU * g0)) + np.kron(up, np.kron(e, -g0 / 2 + g1 / 2j)) + np.kron(up.T, np.kron(e, -g0 / 2 - g1 / 2j))
    return H + noise * symmetric_noise(m, n, L, rng)


def count(H, b, L, eps=1e-5):
    """states with |E| < eps, and how many of them live in the left half"""
    E, V = np.linalg.eigh(H); z = np.abs(E) < eps; k = int(z.sum())
    if not k:
        return 0, float(np.sort(np.abs(E))[0]), E
    P = V[:b * (L // 2), z]; left = np.linalg.eigvalsh(P.conj().T @ P); return int(round((left > .5).sum())), float(np.abs(E[~z]).min()), E


if __name__ == '__main__':
    R = {}
    for i, cl in enumerate(CLASSES):
        m = smallest(cl, 1); R[cl] = dict(size=2 ** m['q'], left=[], gap=[], low=[])
        for n in range(1, 5):
            rng = np.random.default_rng(50 * i + n); H = chain(m, n, L, W, rng); c, g, E = count(H, 2 ** m['q'] * n, L); R[cl]['left'].append(c); R[cl]['gap'].append(g)
            R[cl]['low'].append(sorted(np.sort(np.abs(E))[:24].tolist()))
        print(cl, 'size', 2 ** m['q'], 'silent states at the left end for 1, 2, 3, 4 copies:', R[cl]['left'], ' next level', [round(x, 3) for x in R[cl]['gap']], flush=True)
    json.dump(dict(L=L, W=W, mu=MU, rows=R), open(sys.argv[1], 'w'))
