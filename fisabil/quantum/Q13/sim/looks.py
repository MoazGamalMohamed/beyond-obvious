"""looks.py: how many times must a function be used to learn whether all its values are equal ("constant") or half are 0 and half are 1 ("balanced")?
(1) The quantum computer: the list of all 2^n amplitudes is followed through every gate, for random functions given as tables. Counted: how often the reading is 00...0.
(2) The ordinary computer: it looks at one value after another in random order, and stops when it sees two different values or when it is certain. Counted: the number of looks; and how often it is wrong if it guesses after k looks.
(3) A function that is neither: w values of 1 among N.
No theorem of the lecture is used."""
import json, sys
import numpy as np
rng = np.random.default_rng(13); R = {}


def hadamards(a, n):
    a = a.reshape((2,) * n)
    for k in range(n): u, v = np.take(a, 0, k), np.take(a, 1, k); a = np.stack([(u + v), (u - v)], k) / 2 ** .5
    return a.ravel()


def algorithm(f, n):
    """n input qubits and one more qubit that begins in (|0> - |1>)/sqrt2; the function is used ONCE. Returned: the probabilities of the 2^n readings"""
    a = np.zeros(2 ** n); a[0] = 1; a = hadamards(a, n); s = np.stack([a, -a], 1) / 2 ** .5; x = np.arange(2 ** n); s = np.stack([s[x, f], s[x, 1 - f]], 1)      # |x, y> -> |x, y + f(x)>
    return sum(hadamards(s[:, y], n) ** 2 for y in (0, 1))


def table(n, w): f = np.zeros(2 ** n, int); f[rng.choice(2 ** n, w, replace=False)] = 1; return f


R['quantum'] = [[n, max(algorithm(table(n, 2 ** (n - 1)), n)[0] for _ in range(20)), min(algorithm(np.full(2 ** n, c), n)[0] for c in (0, 1))] for n in range(1, 11)]; print('n, largest P(0..0) for balanced, smallest for constant', [[a, round(b, 12), round(c, 12)] for a, b, c in R['quantum']])
R['looks'] = []
for n in range(1, 11):
    N = 2 ** n; L = []
    for _ in range(3000): v = table(n, N // 2)[rng.permutation(N)]; L.append(int(np.argmax(v != v[0])) + 1)
    R['looks'].append([n, float(np.mean(L)), max(L), N // 2 + 1])                                      # the last one: looks for a constant function, before it is certain
def guess(k, trials=2_000_000, part=100_000):                                  # a balanced function of 10 bits (values below 512 mean 1), k different inputs at random: how often are all values equal?
    bad = 0
    for _ in range(trials // part):
        x = rng.integers(0, 1024, (part, k)); s = np.sort(x, 1); again = (s[:, 1:] == s[:, :-1]).any(1); f = x < 512; bad += int(((f == f[:, :1]).all(1) & ~again).sum()); guess.n += int((~again).sum())
    r = bad / guess.n; guess.n = 0; return float(r)
guess.n = 0
print('looks', R['looks']); R['wrong'] = []
for k in range(1, 13): R['wrong'].append([k, guess(k)])
print('wrong', R['wrong']); n = 6; R['between'] = [[w / 2 ** n, float(np.mean([algorithm(table(n, w), n)[0] for _ in range(3)]))] for w in range(0, 65, 4)]
R['example'] = {'f': (f := table(4, 8)).tolist(), 'P': algorithm(f, 4).tolist()}; json.dump(R, open(sys.argv[1], 'w'))
