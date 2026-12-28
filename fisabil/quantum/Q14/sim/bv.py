"""bv.py: the guessing game of Pokharel and Lidar (Phys. Rev. Lett. 130, 210602, 2023): a hidden number s of n bits, the function f(x) = sum of the bits of x that s chooses, without carry.
(1) Without errors: all amplitudes are followed for random numbers s, n = 1 to 12, the function is used ONCE.
(2) The ordinary player with one use: it learns one bit of s and guesses the others.
(3) With errors: six bits, all 64 numbers s; each two-qubit gate fails with the probability e2 (then a random Pauli pair acts), each reading is wrong with the probability er. The numbers e2 = 0.0135, er = 0.0259 are the averages of the machine Montreal in Table I of the paper.
No formula of the lecture is used."""
import json, sys
import numpy as np
rng = np.random.default_rng(141); R = {}; h = 2 ** -.5; H = h * np.array([[1, 1], [1, -1]]); PA = [np.eye(2), np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])]


def on(a, U, k): return np.moveaxis(np.tensordot(U, a, (1, k)), 0, k)


def cnot(a, c, t): b = a.copy(); i = [slice(None)] * a.ndim; i[c] = 1; b[tuple(i)] = np.flip(a[tuple(i)], t - (c < t)); return b


def run(s, n, e2=0.):
    """the state after the circuit; s = list of bits; the last qubit begins in 1"""
    a = np.zeros((2,) * (n + 1), complex); a[(0,) * n + (1,)] = 1
    for k in range(n + 1): a = on(a, H, k)
    for k in range(n):
        if s[k]:
            a = cnot(a, k, n)
            if e2 and rng.random() < e2: i = int(rng.integers(1, 16)); a = on(on(a, PA[i >> 2], k), PA[i & 3], n)
    for k in range(n): a = on(a, H, k)
    return (abs(a) ** 2).sum(-1)


R['ideal'] = []
for n in range(1, 13): L = [(s := rng.integers(0, 2, n), run(s, n)[tuple(s)])[1] for _ in range(10)]; R['ideal'].append([n, float(min(L))])
print('smallest probability of the right number', R['ideal']); T = 10 ** 6; s = rng.integers(0, 64, T); g = rng.integers(0, 32, T) * 2 + (s & 1); R['ordinary'] = float(np.mean(g == s)); print('ordinary, one use:', R['ordinary'], 1 / 32)
e2, er, shots = .0135, .0259, 600; C = np.zeros((64, 64))
for j in range(64):
    b = [j >> 5 - k & 1 for k in range(6)]; clean = run(b, 6); bad = rng.random(shots) < 1 - (1 - e2) ** sum(b)                    # only runs with at least one failed gate need a new calculation
    for q in bad:
        p = clean
        if q:
            while True:                                                                                                          # a run in which at least one gate failed
                f = rng.random(sum(b)) < e2
                if f.any(): break
            a = np.zeros((2,) * 7, complex); a[(0,) * 6 + (1,)] = 1; m = 0
            for k in range(7): a = on(a, H, k)
            for k in range(6):
                if b[k]:
                    a = cnot(a, k, 6)
                    if f[m]: i = int(rng.integers(1, 16)); a = on(on(a, PA[i >> 2], k), PA[i & 3], 6)
                    m += 1
            for k in range(6): a = on(a, H, k)
            p = (abs(a) ** 2).sum(-1)
        z = int(rng.choice(64, p=p.ravel() / p.sum())); z ^= int((rng.random(6) < er) @ (1 << np.arange(6))); C[j, z] += 1
R['game'] = {'e2': e2, 'er': er, 'shots': shots, 'counts': C.astype(int).tolist(), 'mean': float(np.trace(C) / C.sum()), 'worst': float(np.diag(C).min() / shots)}; print('with errors:', R['game']['mean'], 'worst', R['game']['worst'])
json.dump(R, open(sys.argv[1], 'w'))
