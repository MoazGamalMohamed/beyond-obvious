"""rooms.py OUT.json : the first column of the table (no directions at all): a small system whose parameters change at random.

A(t) = cos(t) A_1 + sin(t) A_2 + ... is a slow random walk among the matrices that obey the symmetries of a class. The program follows the levels and writes down every moment at which a level
touches zero. For class A (nothing), class D (particle-hole, C^2 = +1) and class DIII (T^2 = -1 and C^2 = +1).
Checks: class A: the number of levels below zero changes by one at every touch; class D: the sign of the Pfaffian changes at every touch; class DIII: no touch, and the smallest distance from zero.
"""
import json
import sys
import numpy as np


def walk(draw, n, rng, times, modes=5):
    c = [(draw(rng), draw(rng), k, rng.uniform(0, 2 * np.pi)) for k in range(1, modes + 1)]
    return lambda t: sum((a * np.cos(k * t + f) + b * np.sin(k * t + f)) / np.sqrt(k) for a, b, k, f in c)


def pfaffian(A):
    """Pfaffian of a real antisymmetric matrix by elimination (Parlett and Reid)"""
    A = A.copy(); n = len(A); p = 1.
    for k in range(0, n - 1, 2):
        j = k + 1 + int(np.argmax(np.abs(A[k + 1:, k])))
        if j != k + 1:
            A[[k + 1, j]] = A[[j, k + 1]]; A[:, [k + 1, j]] = A[:, [j, k + 1]]; p = -p
        p *= A[k, k + 1]
        if k + 2 < n:
            t = A[k, k + 2:] / A[k, k + 1]; A[k + 2:, k + 2:] += np.outer(A[k + 1, k + 2:], t) - np.outer(t, A[k + 1, k + 2:])
    return p


def classA(n):
    def d(r):
        X = r.normal(size=(n, n)) + 1j * r.normal(size=(n, n)); return (X + X.conj().T) / 2
    return d


def classD(n):
    def d(r):
        X = r.normal(size=(n, n)); return 1j * (X - X.T) / 2
    return d


def classDIII(n):
    """H = [[0, h], [h^+, 0]] with h^T = -h"""
    def d(r):
        X = r.normal(size=(n, n)) + 1j * r.normal(size=(n, n)); h = (X - X.T) / 2; Z = np.zeros((n, n)); return np.block([[Z, h], [h.conj().T, Z]])
    return d


if __name__ == '__main__':
    R = {}; T = np.linspace(0, 2 * np.pi, 2401)
    for name, draw, n, seed in (('A', classA(6), 6, 5), ('D', classD(8), 8, 2), ('DIII', classDIII(4), 8, 3)):
        rng = np.random.default_rng(seed); f = walk(draw, n, rng, T); H = [f(t) for t in T]; E = np.array([np.linalg.eigvalsh(h) for h in H]); below = (E < 0).sum(1)
        if name == 'A':
            mark = below; touch = np.nonzero(np.diff(mark))[0]; step = sorted(set(np.abs(np.diff(mark))[touch].tolist()))
        elif name == 'D':
            mark = np.array([np.sign(pfaffian((h / 1j).real)) for h in H]).astype(int); touch = np.nonzero(np.diff(mark))[0]; step = ['sign']
        else:
            mark = below; touch = np.nonzero(np.diff(mark))[0]; step = []
        low = np.abs(E).min(1); mins = [i for i in range(1, len(T) - 1) if low[i] < low[i - 1] and low[i] <= low[i + 1]]
        near = [i for i in mins if low[i] < .02]                     # touches seen in the levels themselves
        print(name, 'touches', len(touch), 'seen in the levels', len(near), 'steps', step, 'values', sorted(set(mark.tolist())), 'closest approach', round(float(low.min()), 4))
        R[name] = dict(E=np.round(E[::4], 4).tolist(), mark=mark[::4].tolist(), touch=np.round(T[touch], 4).tolist(), low=float(low.min()), seen=len(near))
    R['t'] = np.round(T[::4], 4).tolist(); json.dump(R, open(sys.argv[1], 'w'))
