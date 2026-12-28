"""zero.py OUT.json [SAMPLES] : how near does the lowest level of a random system come to zero energy?

For each of the ten classes a Hermitian matrix is filled with random numbers and then made to obey the symmetries of the class, nothing else:
  H -> (H + T H T^-1)/2,   H -> (H - C H C^-1)/2,   H -> (H - S H S^-1)/2.
E_1 is the distance of the nearest level from zero (in units of its median). If n numbers have to vanish together before a level can touch zero, the share of systems with E_1 < e grows as e^n.
The program measures n: with x = E_1 below a cut e_c, the most likely exponent is 1 / mean(ln(e_c / x)).
It also keeps the levels of one system of each class for the picture of the compass.
"""
import json
import sys
import numpy as np
from classes import CLASSES, mat

iY = 1j * mat('Y')
UT = {'AI': mat('I'), 'BDI': mat('I'), 'DIII': iY, 'AII': iY, 'CII': np.kron(iY, mat('I')), 'CI': mat('X')}
UC = {'BDI': mat('X'), 'D': mat('X'), 'DIII': mat('X'), 'CII': np.kron(iY, mat('Z')), 'C': iY, 'CI': iY}


def draw(cl, M, n, rng):
    """n random matrices of class cl; the matrices of the symmetries act on 1, 2 or 4 states, repeated M times"""
    t2, c2, s = CLASSES[cl]; b = len(UT.get(cl, UC.get(cl, mat('I')))); N = b * M
    H = rng.normal(size=(n, N, N)) + 1j * rng.normal(size=(n, N, N)); H = (H + H.conj().transpose(0, 2, 1)) / 2; one = np.eye(M)
    if t2:
        U = np.kron(UT[cl], one); assert np.allclose(U @ U.conj(), t2 * np.eye(N)); H = (H + U @ H.conj() @ U.conj().T) / 2
    if c2:
        U = np.kron(UC[cl], one); assert np.allclose(U @ U.conj(), c2 * np.eye(N)); H = (H - U @ H.conj() @ U.conj().T) / 2
    if cl == 'AIII':
        U = np.kron(mat('Z'), one); H = (H - U @ H @ U) / 2
    return H


if __name__ == '__main__':
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 400000; R = {}; rng = np.random.default_rng(27)
    for cl in CLASSES:
        b = len(UT.get(cl, UC.get(cl, mat('I')))); M = {1: 8, 2: 4, 4: 2}[b]; low = []
        for _ in range(0, n, 20000):
            E = np.linalg.eigvalsh(draw(cl, M, 20000, rng)); low.append(np.abs(E).min(1))
        x = np.sort(np.concatenate(low)); x /= np.median(x); f = {}
        for share in (.01, .03):
            k = int(share * len(x)); f[share] = 1 / np.mean(np.log(x[k] / x[:k]))
        k = int(.01 * len(x)); grid = np.array([.05, .1, .2, .3, .5, .7, 1.]); one = np.linalg.eigvalsh(draw(cl, 6 if b < 4 else 3, 1, rng))[0]
        R[cl] = dict(n=round(float(f[.01]), 3), error=round(float(f[.01] / np.sqrt(k)), 3), n3=round(float(f[.03]), 3), e=grid.tolist(), share=[float(np.searchsorted(x, g) / len(x)) for g in grid], levels=[round(float(v), 4) for v in one])
        print(cl.ljust(5), 'numbers that must vanish:', R[cl]['n'], '+-', R[cl]['error'], ' cut at 3 per cent:', R[cl]['n3'], flush=True)
    json.dump(R, open(sys.argv[1], 'w'))
