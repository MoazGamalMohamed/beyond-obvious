"""gaps.py BUTTERFLY.json OUT.json : two whole numbers for every gap of the butterfly, found in three ways that do not know of each other.

A gap over r full bands at phi = p/q holds n = r / q electrons in every house. Claim: n = C phi + s with whole C (Hall conductance in e^2 / h) and s, or r = p C + q s.
  tiles   C as the sum of the turns of the states round small tiles of the doughnut of angles (Fukui, Hatsugai, Suzuki 2005): needs the states, knows nothing of the rule
  rule    the only solution of r = p C + q s with |C| < q / 2
  seats   a closed sheet of N x N houses with M flux quanta through it: how many levels lie under the gap when M grows by one? needs the energies only
Output: the table of all gaps with q <= QT, the staircases of the seats, and the gaps of the whole picture (for the drawing): phi, n, C, s, lower and upper edge."""
import json, sys, time
from math import gcd, pi
import numpy as np

QT, QD = 11, 47


def rule(p, q, r):
    """whole C with r = p C + q s, |C| < q / 2 (None in the middle of an even q, where the gap is closed)"""
    C = r * pow(p, -1, q) % q if q > 1 else 0; C = C - q if 2 * C > q else C; return None if 2 * abs(C) == q else (C, (r - p * C) // q)


def tiles(p, q, n=None):
    """Hall number of the r lowest bands together, r = 1 ... q - 1"""
    a = max(6, 48 // q); b = max(6 * q, 24); kx = 2 * pi / q * np.arange(a) / a; ky = 2 * pi * np.arange(b) / b; m = np.arange(q); H = np.zeros((a, b, q, q), complex)
    H[:, :, m, m] = 2 * np.cos(2 * pi * p * m / q + ky[None, :, None])
    for j in range(q):                                              # the angle kx on every bridge: the matrix is the same after 2 pi / q up to clocks on the houses
        i = (j + 1) % q; f = np.exp(-1j * kx)[:, None]; H[:, :, i, j] += f; H[:, :, j, i] += f.conj()
    U = np.linalg.eigh(-H)[1]; D = np.exp(-2j * pi / q * m)         # -H: the lowest energies first (E = - t eps)
    X = np.concatenate([U[1:], (D[None, :, None] * U[0])[None]]); Y = np.roll(U, -1, 1); XY = np.roll(X, -1, 1); C = []
    for r in range(1, q):
        d = lambda A, B: np.linalg.det(A[..., :r].conj().swapaxes(-1, -2) @ B[..., :r]); C.append(float(-np.angle(d(U, X) * d(X, XY) * d(XY, Y) * d(Y, U)).sum() / 2 / pi))     # sign as in Lecture 7: curvature of A = i <u|du>
    return C


def sheet(N, M):
    """levels of a closed sheet of N x N houses with M flux quanta through it (energies in units of t)"""
    f = M / N**2; H = np.zeros((N * N, N * N), complex); x, y = np.divmod(np.arange(N * N), N)
    up = x * N + (y + 1) % N; H[up, np.arange(N * N)] += -np.exp(-2j * pi * f * x); side = (x + 1) % N * N + y; H[side, np.arange(N * N)] += -np.where(x == N - 1, np.exp(2j * pi * f * N * y), 1.)
    return np.linalg.eigvalsh(H + H.conj().T)


if __name__ == '__main__':
    t0 = time.time(); B = json.load(open(sys.argv[1])); R = dict(table=[], seats=[], gaps=[]); worst = 0.; bad = 0
    for q in range(2, QT + 1):
        for p in range(1, q):
            if gcd(p, q) > 1: continue
            T = tiles(p, q)
            for r in range(1, q):
                if 2 * r == q: continue
                C = rule(p, q, r); worst = max(worst, abs(T[r - 1] - round(T[r - 1]))); bad += round(T[r - 1]) != C[0]; R['table'].append([p, q, r, round(T[r - 1]), *C])
    print('%d gaps with q <= %d: tiles against rule, %d differences (tiles are whole to %.0e)   %.0f s' % (len(R['table']), QT, bad, worst, time.time() - t0), flush=True)
    for N, M0, n0, name in ((24, 192, 192, 'phi = 1/3, n = 1/3'), (24, 192, 384, 'phi = 1/3, n = 2/3'), (25, 125, 250, 'phi = 1/5, n = 2/5')):
        E0 = sheet(N, M0); mu = (E0[n0 - 1] + E0[n0]) / 2; L = [int((sheet(N, M0 + k) < mu).sum()) for k in range(-3, 7)]; R['seats'].append(dict(N=N, M0=M0, name=name, mu=float(mu), gap=float(E0[n0] - E0[n0 - 1]), count=L)); print(name, 'seats under the gap when one flux quantum after the other goes in:', L, '  %.0f s' % (time.time() - t0), flush=True)
    for p, q, e in B['rows']:
        b = np.array(e).reshape(-1, 2)
        for r in range(1, q):
            C = rule(p, q, r)
            if C and b[r, 0] - b[r - 1, 1] > 2e-3: R['gaps'].append([p, q, r, *C, b[r - 1, 1], b[r, 0]])
    print(len(R['gaps']), 'gaps for the drawing; largest |C| %d' % max(abs(g[3]) for g in R['gaps'])); json.dump(R, open(sys.argv[2], 'w')); print('%.0f s' % (time.time() - t0))
