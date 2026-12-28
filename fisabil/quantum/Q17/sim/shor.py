"""shor.py OUT.json : the whole algorithm, played by a program that is never told the period.
The state of the counting register and of the number register is followed amplitude after amplitude: every x gets its remainder a^x mod N by repeated multiplication,
the number register is measured (one random remainder), and the Fourier transform of the inputs that are left gives the probabilities of the results.
Then the ordinary part: continued fraction, test, greatest common divisor."""
import json, math, sys
import numpy as np
R = {}


def euclid(a, b):
    while b: a, b = b, a % b
    return a


def powers(a, N, M):
    out = np.empty(M, np.int64); v = 1
    for x in range(M): out[x] = v; v = v * a % N
    return out


def powers_fast(a, N, M):                                                                               # the same list, by doubling: a^(x + 2^k) = a^x a^(2^k)
    out = np.ones(1, np.int64); s = a % N
    while len(out) < M: out = np.concatenate([out, out * s % N]); s = s * s % N
    return out[:M]


def result(a, N, t, rng):
    """one run of the quantum computer: a number m between 0 and 2^t - 1"""
    f = powers_fast(a, N, 1 << t); y = f[rng.integers(len(f))]; psi = (f == y) / math.sqrt((f == y).sum()); P = abs(np.fft.fft(psi)) ** 2 / len(psi)
    return int(rng.choice(len(P), p=P / P.sum()))


def fractions(m, M):
    """the continued fraction of m/M: the list of its shortened fractions"""
    q, out = [], []; a, b = m, M; h0, h1, k0, k1 = 0, 1, 1, 0
    while b: c, r = divmod(a, b); h0, h1, k0, k1 = h1, c * h1 + h0, k1, c * k1 + k0; q.append(c); out.append((h1, k1)); a, b = b, r
    return q, out


def factor(N, rng, tmax=99):
    """the recipe of the lecture; returns the factors, the number of runs of the quantum computer, the number of bases, and whether a lucky guess did it"""
    t = min(tmax, math.ceil(math.log2(N * N))); runs = bases = 0
    while True:
        a = int(rng.integers(2, N - 1)); g = euclid(a, N)
        if g > 1: continue                                                                              # a lucky guess is thrown away here: we want to see the quantum part
        bases += 1; r = 1
        for _ in range(12):                                                                             # denominators are collected: their least common multiple grows to the period
            runs += 1; m = result(a, N, t, rng); k = [k for h, k in fractions(m, 1 << t)[1] if k < N][-1]; r = r * k // euclid(r, k)
            if r < N and pow(a, r, N) == 1: break
            if r >= N: r = 1
        else: continue
        if r % 2 == 0 and pow(a, r // 2, N) != N - 1: p = euclid(pow(a, r // 2, N) - 1, N); return sorted((p, N // p)), runs, bases


def main():
    rng = np.random.default_rng(17); assert (powers(7, 15, 64) == powers_fast(7, 15, 64)).all()
    primes = [p for p in range(3, 100) if all(p % d for d in range(2, p))]; S = [(p * q, p, q) for i, p in enumerate(primes) for q in primes[i + 1:] if p * q < 300]
    runs, bases, wrong = [], [], 0
    for N, p, q in S:
        for _ in range(12): f, r, b = factor(N, rng); runs.append(r); bases.append(b); wrong += f != [p, q]
    R['all'] = {'numbers': len(S), 'largest': max(S)[0], 'games': len(runs), 'wrong': wrong, 'runs': float(np.mean(runs)), 'bases': float(np.mean(bases)), 'within4': float(np.mean(np.array(runs) <= 4)), 'hist': np.bincount(runs, minlength=16)[:16].tolist()}
    for key, a, N, t in (('p15', 7, 15, 3), ('p21', 2, 21, 9)):
        f = powers(a, N, 1 << t); P = sum(abs(np.fft.fft(f == y)) ** 2 for y in set(f.tolist())) / 4 ** t; R[key] = {'P': P.tolist(), 'list': f[:16].tolist()}
    R['cf'] = {str(m): fractions(m, 512) for m in (85, 171, 256, 341, 427)}
    json.dump(R, open(sys.argv[1], 'w')); print({k: v for k, v in R['all'].items()}); P = np.array(R['p21']['P']); print([(int(i), round(float(P[i]), 4)) for i in np.argsort(-P)[:12]]); print(R['cf']); print(np.round(R['p15']['P'], 4))


if __name__ == '__main__': main()
