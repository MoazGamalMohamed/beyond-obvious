"""square.py OUT.json : which power of the amplitude can be a probability? A search, without any theorem.

Suppose that the probability of an outcome is |amplitude|^p. The states are then the pairs of complex numbers (a, b) with |a|^p + |b|^p = 1.
We look for a beam splitter: a 2 x 2 matrix of complex numbers that sends state 0 = (1, 0) into two amplitudes of the same length.
For every matrix the error is the largest distance of the sum of the two probabilities from 1, over all the states (a, b).
For every power p the program starts from many random matrices and makes the error as small as it can. Nothing in it says that the matrix has to be unitary, or that p = 2 is special."""
import json, sys, time
from multiprocessing import Pool
import numpy as np
from scipy.optimize import minimize

POWERS = np.round(np.concatenate([np.arange(1, 1.8, .1), np.arange(1.8, 2.2001, .05), np.arange(2.3, 4.01, .1)]), 3)
STARTS = 8


def states(p, m=24, f=32):
    """states on a grid: share t of the first probability, and the relative phase"""
    t = (1 - np.cos(np.linspace(0, np.pi, m))) / 2; ph = np.arange(f) * 2 * np.pi / f; t, ph = np.meshgrid(t, ph, indexing='ij'); return t.ravel() ** (1 / p), (1 - t.ravel()) ** (1 / p) * np.exp(1j * ph.ravel())


def matrix(v):
    """seven real numbers -> a complex matrix whose first column has two entries of the same length"""
    return np.array([[v[0] * np.exp(1j * v[1]), v[3] + 1j * v[4]], [v[0] * np.exp(1j * v[2]), v[5] + 1j * v[6]]])


def excess(v, p, a, b): M = matrix(v); return abs(M[0, 0] * a + M[0, 1] * b) ** p + abs(M[1, 0] * a + M[1, 1] * b) ** p - 1


def search(job):
    p, seed = job; rng = np.random.default_rng(seed); a, b = states(p); v = np.concatenate([[rng.uniform(.4, 1)], rng.uniform(0, 2 * np.pi, 2), rng.normal(0, .7, 4)]); first = abs(excess(v, p, a, b)).max()
    for q in (2, 6, 20): v = minimize(lambda w: np.mean(abs(excess(w, p, a, b)) ** q) ** (1 / q), v, method='BFGS', options={'maxiter': 400}).x                      # a smooth measure first, closer and closer to the largest distance
    r = minimize(lambda w: abs(excess(w, p, a, b)).max(), v, method='Nelder-Mead', options={'maxiter': 3000, 'xatol': 1e-7, 'fatol': 1e-9}); A, B = states(p, 61, 96); return float(p), float(first), float(abs(excess(r.x, p, A, B)).max()), r.x.tolist()


if __name__ == '__main__':
    t0 = time.time(); out = sys.argv[1]; jobs = [(p, 100 * i + k) for i, p in enumerate(POWERS) for k in range(STARTS)]
    with Pool(4) as pool: R = pool.map(search, jobs, chunksize=2)
    best = {float(p): min((r for r in R if r[0] == p), key=lambda r: r[2]) for p in POWERS}; M = matrix(best[2.0][3])
    res = {'p': [float(p) for p in POWERS], 'best': [best[float(p)][2] for p in POWERS], 'first': [[r[1] for r in R if r[0] == p] for p in POWERS], 'ends': [[r[2] for r in R if r[0] == p] for p in POWERS], 'unitary': float(abs(M.conj().T @ M - np.eye(2)).max())}
    json.dump(res, open(out, 'w')); print('%.0f s, %d searches' % (time.time() - t0, len(jobs)))
    for p in POWERS: print('p %.2f   smallest error %.6f' % (p, best[float(p)][2]))
    print('the matrix found for p = 2 is unitary up to', res['unitary']); i = int(np.argmin(res['best'])); assert res['p'][i] == 2.0 and res['best'][i] < 1e-4 and min(b for p, b in zip(res['p'], res['best']) if p != 2.0) > 5e-3
