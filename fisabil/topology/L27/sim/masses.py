"""masses.py OUT.json [DMAX] : the whole periodic table by brute force.

For each symmetry class and each number of directions d the program
  1. searches for the smallest matrices with H(k) = k_1 G_1 + ... + k_d G_d + m G_0, all G anticommuting, that obey the symmetries of the class (an exhaustive search among products of
     Pauli matrices, from the smallest size upwards);
  2. puts n copies side by side and draws random allowed masses: a random Hermitian matrix is sent through the filters "anticommutes with every G_j" and "obeys T, C, S";
  3. asks how many separate pieces the allowed masses form when the gap must stay open: two masses are joined when the straight line between them has no zero eigenvalue, or when a chain of
     such lines through other random masses joins them.
The pieces for 1, 2, 3 copies are the answer: 2, 3, 4 -> the copies add up (integer); 2, 2, 2 -> only odd or even counts (yes or no); 1, 1, 1 -> no protection.
The program does not contain the periodic table, no homotopy group and no winding number.
"""
import json
import sys
import numpy as np
from classes import CLASSES, mat, conj, anti

WORDS = {q: [''.join('IXYZ'[(i >> 2 * j) & 3] for j in range(q)) for i in range(4 ** q)] for q in range(6)}


def smallest(cl, d):
    """smallest Pauli words (G_0, [G_1 ... G_d], U_T, U_C, S) of class cl in d directions"""
    t2, c2, s = CLASSES[cl]
    for q in range(6):
        W = WORDS[q]
        UT = [None] if not t2 else ['I' * q] if t2 > 0 else (['Y' + 'I' * (q - 1)] if q else [])
        for ut in UT:
            UC = [None] if not c2 else [w for w in W if conj(w) == c2]
            if c2 and not t2:                       # C alone: its matrix can be brought to a standard form
                UC = ['I' * q] if c2 > 0 else (['Y' + 'I' * (q - 1)] if q else [])
            for uc in UC:
                SS = [None] if (t2 or c2 or not s) else W[1:2] + [w for w in W[1:] if w.count('I') == q - 1][:3]
                for ss in SS:
                    def sign(u, w): return conj(w) * (-1 if anti(u, w) else 1)
                    ok = lambda w, et, ec: (ut is None or sign(ut, w) == et) and (uc is None or sign(uc, w) == ec) and (ss is None or anti(ss, w))
                    if t2 and c2:                   # S = T C must anticommute with every G; this follows from the two conditions
                        pass
                    Gs = [w for w in W if ok(w, -1, 1)]; Ms = [w for w in W if ok(w, 1, -1)]
                    A = {w: [v for v in Gs if anti(v, w)] for w in set(Gs + Ms)}

                    def grow(chosen, cand):
                        if len(chosen) == d + 1:
                            return chosen
                        if len(cand) < d + 1 - len(chosen):
                            return None
                        for i, w in enumerate(cand):
                            r = grow(chosen + [w], [v for v in cand[i + 1:] if anti(v, w)])
                            if r:
                                return r
                        return None
                    for m in Ms:
                        r = grow([m], A[m])
                        if r:
                            return dict(q=q, G0=r[0], G=r[1:], UT=ut, UC=uc, S=ss)
    return None


def filters(model, n):
    """list of maps X -> X' whose average with the identity keeps only the allowed masses of n copies"""
    e = np.eye(n); B = lambda w: np.kron(mat(w), e); F = []
    for w in model['G']:
        F.append(lambda X, g=B(w): -g @ X @ g)
    if model['UT'] is not None:
        F.append(lambda X, u=B(model['UT']): u @ X.conj() @ u.conj().T)
    if model['UC'] is not None:
        F.append(lambda X, u=B(model['UC']): -u @ X.conj() @ u.conj().T)
    if model['S'] is not None:
        F.append(lambda X, s=B(model['S']): -s @ X @ s)
    return F


def draw(model, n, rng, mix=1.):
    N = 2 ** model['q'] * n; X = rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N)); X = X + X.conj().T
    for f in filters(model, n):
        X = (X + f(X)) / 2
    return X / np.linalg.norm(X, 2)


def sample(model, n, rng):
    """a random allowed mass; every second time each copy first chooses its own mass and the copies are then mixed a little"""
    if n == 1 or rng.random() < .5:
        return draw(model, n, rng)
    N = 2 ** model['q']; X = np.zeros((N * n, N * n), complex)
    for c in range(n):
        p = np.zeros((n, n)); p[c, c] = 1; X += np.kron(draw(model, 1, rng), p)
    return X + .15 * draw(model, n, rng)


def open_line(A, B):
    """does the gap stay open on the straight line from A to B?  (1-t)A + tB is singular exactly when A^-1 B has a negative real eigenvalue"""
    e = np.linalg.eigvals(np.linalg.solve(A, B)); return not np.any((e.real < 0) & (np.abs(e.imag) < 1e-7 * np.abs(e)))


def pieces(model, n, rng, points=160, calm=70):
    """number of separate pieces of the gapped allowed masses of n copies"""
    groups = []; last = 0
    for i in range(points):
        X = sample(model, n, rng); e = np.abs(np.linalg.eigvalsh(X)).min()
        if e < .02:
            continue
        hit = [g for g in groups if any(open_line(X, Y) for Y in g[-12:])]
        if len(hit) != 1:
            last = i
        new = [X] + [Y for g in hit for Y in g]; groups = [g for g in groups if not any(g is h for h in hit)] + [new]
        if i - last > calm and i > 60:
            break
    return len(groups)


def number_of_masses(model, rng):
    """how many independent allowed masses has a single copy?"""
    V = np.array([np.concatenate([x.real.ravel(), x.imag.ravel()]) for x in (draw(model, 1, rng) for _ in range(12))]); return int(np.linalg.matrix_rank(V, tol=1e-8))


if __name__ == '__main__':
    out = sys.argv[1]; dmax = int(sys.argv[2]) if len(sys.argv) > 2 else 7; part = sys.argv[3].split(',') if len(sys.argv) > 3 else list(CLASSES); R = {}
    for cl in part:
        for d in range(dmax + 1):
            rng = np.random.default_rng(1000 * list(CLASSES).index(cl) + d); m = smallest(cl, d); k = number_of_masses(m, rng); p = [pieces(m, n, rng) for n in (1, 2, 3)]
            R[f'{cl},{d}'] = dict(size=2 ** m['q'], model=m, masses=k, pieces=p); print(cl, d, 'size', 2 ** m['q'], 'masses', k, 'pieces', p, m['G0'], m['G'], flush=True)
    json.dump(R, open(out, 'w'))
