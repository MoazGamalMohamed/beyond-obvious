"""simon.py: a function of n bits gives every value exactly twice, at x and at x + s (addition bit by bit, without carry). Find s.
(1) The quantum computer: for a random function, given as a table, the list of all 2^n * 2^n amplitudes is followed through Hadamard gates, ONE use of the function and Hadamard gates again; one outcome is drawn. Uses are counted until the equations collected leave only one number s.
(2) The ordinary computer looks at random inputs until two of them give the same value.
(3) The same as (1), but every bit of the outcome is flipped with a small probability; the number s is taken that agrees with most outcomes.
Nothing here knows that the outcomes obey z.s = 0, or how many uses are expected."""
import json, sys
import numpy as np
rng = np.random.default_rng(14); R = {}


def table(n):
    N = 2 ** n; s = int(rng.integers(1, N)); x = np.arange(N); first = x < (x ^ s); v = np.empty(N, int); v[first] = rng.permutation(N)[:N // 2]; v[~first] = v[x[~first] ^ s]; return s, v


def hadamards(a, n):                                                          # on the first n qubits of an array (2^n, m)
    m = a.shape[1]; a = a.reshape((2,) * n + (m,))
    for k in range(n): u, v = np.take(a, 0, k), np.take(a, 1, k); a = np.stack([u + v, u - v], k) / 2 ** .5
    return a.reshape(-1, m)


def outcomes(v, n):
    """probabilities of the 2^n outcomes of the first register after one use of the function"""
    N = 2 ** n; a = np.zeros((N, N)); a[0, 0] = 1; a = hadamards(a, n); b = np.zeros((N, N)); b[np.arange(N), v] = a[:, 0]; return (hadamards(b, n) ** 2).sum(1)      # |x>|0> -> |x>|f(x)>


odd = lambda a: np.array([bin(int(i)).count('1') & 1 for i in np.atleast_1d(a)])
def uses(v, n):
    """uses of the function until one candidate for s is left; the candidates are found by trying every number"""
    p = outcomes(v, n); left = np.arange(1, 2 ** n); k = 0
    while len(left) > 1: z = int(rng.choice(2 ** n, p=p / p.sum())); left = left[odd(left & z) == 0]; k += 1
    return k, int(left[0])


def looks(n):                                                                 # pairs only matter: x and x + s have the same value
    s = int(rng.integers(1, 2 ** n)); seen = set(); k = 0
    while True:
        x = int(rng.integers(0, 2 ** n))
        if x in seen: continue
        k += 1
        if x ^ s in seen: return k
        seen.add(x)


R['quantum'] = []
for n in range(2, 11):
    m = 400 if n < 9 else 60; K, ok = [], 0
    for _ in range(m): s, v = table(n); k, g = uses(v, n); K.append(k); ok += g == s
    R['quantum'].append([n, float(np.mean(K)), float(np.std(K) / m ** .5), ok / m])
print('quantum', R['quantum'])
R['ordinary'] = [[n, float(np.mean(L := [looks(n) for _ in range(2000 if n < 15 else 300)])), float(np.std(L) / len(L) ** .5)] for n in range(2, 21, 2)]; print('ordinary', R['ordinary'])
s, v = 0b110, np.array([5, 2, 7, 0, 7, 0, 5, 2]); assert all(v[x] == v[x ^ s] for x in range(8)); R['example'] = {'s': s, 'f': v.tolist(), 'P': outcomes(v, 3).tolist()}; print(R['example'])
R['noise'] = []; n = 8; w = np.array([odd(np.arange(2 ** n) & z) for z in range(2 ** n)])                   # w[z][c] = 1 if the outcome z speaks against the candidate c
for e in (0, .01, .02, .05, .1):
    row = []
    for m in (8, 12, 16, 24, 32, 48, 64):
        ok = 0
        for _ in range(300): s, v = table(n); p = outcomes(v, n); z = rng.choice(2 ** n, m, p=p / p.sum()); z = z ^ (rng.random((m, n)) < e) @ (1 << np.arange(n)); bad = w[z].sum(0)[1:]; b = np.flatnonzero(bad == bad.min()) + 1; ok += (rng.choice(b) == s)
        row.append([m, ok / 300])
    R['noise'].append([e, row]); print(e, row)
json.dump(R, open(sys.argv[1], 'w'))
