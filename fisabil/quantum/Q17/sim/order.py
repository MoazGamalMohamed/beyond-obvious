"""order.py OUT.json : three tests with ordinary arithmetic.
   good    for every product of two different odd primes below 2000: how many bases a give the factors, counted base by base, the period by repeated multiplication
   length  the period of random bases for random products of n bits, n up to 44: the steps of an ordinary search, against the 2n multiplications of the quantum circuit
   grid    how fine the counting register must be: every fraction s/r with r < N, rounded to the nearest m / 2^t, then read back with the continued fraction"""
import json, math, sys
import numpy as np
from shor import euclid, fractions
R = {}; rng = np.random.default_rng(5)
sieve = np.ones(1 << 16, bool); sieve[:2] = 0
for i in range(2, 256):
    if sieve[i]: sieve[i * i::i] = 0
PR = np.flatnonzero(sieve)


def good(N):
    """all bases at the same time: multiply until the first 1 comes back"""
    a = np.array([x for x in range(1, N) if math.gcd(x, N) == 1]); v = a.copy(); r = np.zeros(len(a), int); k = 1; r[v == 1] = 1; half = [np.ones(len(a), np.int64), a.copy()]
    while (r == 0).any():
        k += 1; v = v * a % N; half.append(v.copy()); r[(v == 1) & (r == 0)] = k
    h = np.array(half); even = r % 2 == 0; x = h[r // 2, np.arange(len(a))]; ok = even & (x != N - 1); g = np.gcd(x - 1, N); assert ((g[ok] > 1) & (g[ok] < N)).all(); return ok.mean(), (~even).mean(), (even & (x == N - 1)).mean(), len(a)


odd = [int(p) for p in PR if 2 < p < 700]; S = sorted((p * q, p, q) for i, p in enumerate(odd) for q in odd[i + 1:] if p * q < 2000); G = np.array([good(N)[:3] for N, _, _ in S])
R['good'] = {'numbers': len(S), 'least': float(G[:, 0].min()), 'where': S[int(G[:, 0].argmin())][0], 'mean': float(G[:, 0].mean()), 'curve': [[N, float(g)] for (N, _, _), g in zip(S, G[:, 0])], 'f15': good(15)[0], 'f21': good(21)[0]}


def period(a, p, q):
    """the period for large numbers: start from (p-1)(q-1), whose power is 1, and divide prime factors out as long as the power stays 1 (this needs p and q, which only we know)"""
    m = (p - 1) * (q - 1); N = p * q; r = m; n = m; f = set()
    for d in PR:
        d = int(d)
        if d * d > n: break
        while n % d == 0: f.add(d); n //= d
    if n > 1: f.add(n)
    for d in f:
        while r % d == 0 and pow(a, r // d, N) == 1: r //= d
    return r


L = []
for n in range(10, 33, 2):
    P = [int(p) for p in PR if 2 ** (n / 2 - 1) < p < 2 ** (n / 2)]; q = []
    for _ in range(300):
        p1, p2 = (int(x) for x in rng.choice(P, 2, replace=False)); N = p1 * p2; a = int(rng.integers(2, N))
        while math.gcd(a, N) > 1: a = int(rng.integers(2, N))
        q.append(period(a, p1, p2))
    L.append([n, float(np.median(q)), 2 * n])
R['length'] = L
D = []
for N in (15, 33, 91, 187):
    n = math.log2(N * N)
    for t in range(max(3, math.ceil(n) - 8), math.ceil(n) + 3):
        bad = tot = 0
        for r in range(2, N):
            for s in range(1, r):
                if math.gcd(s, r) == 1: m = round(s * 2 ** t / r); tot += 1; bad += not any(h * r == s * k for h, k in fractions(m, 1 << t)[1])
        D.append([N, t, t - n, bad / tot])
R['grid'] = D
json.dump(R, open(sys.argv[1], 'w')); print({k: v for k, v in R['good'].items() if k != 'curve'}); print(L); print(D)
