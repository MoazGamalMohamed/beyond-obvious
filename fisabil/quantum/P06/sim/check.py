"""check.py OUT.json : the ten answers of the sixth problem session, checked by programs that do not use the laws of the solutions.
   1  gcd        every divisor is tried; the steps of Euclid's algorithm are counted for random numbers of many sizes
   2  bases      N = 15: powers one after another; both divisors are found by trying
   3  factor     N = 35: the ring of the base 2; all 24 bases are tried
   4  outcomes   N = 21, nine counting qubits: Fourier transform of the superposition of the remainders; the fraction by trying every denominator below 21
   5  waves      the multiplication by 2 as a matrix on the numbers 0 ... 15; its eigenvalues; the sum of the four waves
   6  turns      three qubits, gate after gate: Fourier transform, turns, inverse transform
   7  leftover   N = 15, a = 4, two counting qubits and one more bit: all amplitudes
   8  errors     the error that lets half of the runs pass without an error, from random numbers; it is found by halving an interval
   9  distance   the group of qubits grows step by step until the error is small enough (the law itself is borrowed)
  10  message    all 33 messages are locked and compared; the order of the locked message by multiplying
The last entry, table, holds our ten results beside these. Fixed seeds: a second run gives the same numbers."""
import json, math, sys, time
import numpy as np

R = {}; t0 = time.time(); H = 2 ** -.5 * np.array([[1, 1], [1, -1]])


def ring(a, N):
    """1, a, a^2 ... until 1 comes back"""
    L = [1]
    while (y := L[-1] * a % N) != 1: L.append(y)
    return L


def shared(u, v): return max(d for d in range(1, min(u, v) + 1) if u % d == 0 and v % d == 0)


def gcd():
    rng = np.random.default_rng(1); curve = []
    big = lambda n: int.from_bytes(rng.bytes(n // 8), 'big') | 1 << (n - 1)
    for n in (16, 32, 64, 128, 256, 512, 1024, 2048):
        most, all_ = 0, 0
        for _ in range(200):
            u, v = big(n), big(n); k = 0
            while v: u, v, k = v, u % v, k + 1
            most = max(most, k); all_ += k
        u, v, k = 1, 1, 0
        while (u + v).bit_length() <= n: u, v = u + v, u                                          # neighbours in the list of Fibonacci: the slowest pair of numbers
        while v: u, v, k = v, u % v, k + 1
        curve.append([n, all_ / 200, most, k])
    R['gcd'] = {'gcd': shared(1001, 221), 'curve': curve}


def bases():
    out = {}
    for a in (2, 4, 11, 14): L = ring(a, 15); b = L[len(L) // 2] if len(L) % 2 == 0 else 0; out[a] = {'ring': L, 'middle': b, 'factors': [shared(b - 1, 15), shared(b + 1, 15)]}
    R['bases'] = out


def factor():
    good = []
    for a in range(1, 35):
        if shared(a, 35) > 1: continue
        L = ring(a, 35); r = len(L)
        if r % 2 == 0 and {shared(L[r // 2] - 1, 35) if L[r // 2] > 1 else 1, shared(L[r // 2] + 1, 35)} == {5, 7}: good.append(a)
    share = []                                                                                     # the same for other products of two primes: how many bases succeed
    odd = [p for p in range(3, 40) if all(p % d for d in range(2, p))]
    for i, p in enumerate(odd):
        for q in odd[i + 1:]:
            N = p * q; ok = all_ = 0
            if N > 420: continue
            for a in range(1, N):
                if a % p == 0 or a % q == 0: continue
                all_ += 1; S = ring(a, N); r = len(S); ok += r % 2 == 0 and S[r // 2] != N - 1
            share.append([p, q, ok / all_])
    L = ring(2, 35); R['factor'] = {'ring': L, 'order': len(L), 'middle': L[len(L) // 2], 'good': good, 'bases': sum(shared(a, 35) == 1 for a in range(1, 35)), 'share': share}


def outcomes():
    M = 512; f = [1]
    for _ in range(M - 1): f.append(f[-1] * 2 % 21)
    P = np.zeros(M)
    for y in set(f): v = np.array([z == y for z in f], float); P += abs(np.fft.fft(v)) ** 2 / M ** 2
    den = lambda m: min((q for q in range(1, 21) if any(abs(m / M - s / q) <= .5 / M for s in range(q + 1))), default=0)
    R['outcomes'] = {'P': P.tolist(), 'den': {m: den(m) for m in (427, 171, 256)}, 'chance': {m: float(P[m]) for m in (427, 171, 256)}}


def waves():
    U = np.zeros((16, 16)); [U.__setitem__((y * 2 % 15 if y < 15 else y, y), 1) for y in range(16)]; L = [1, 2, 4, 8]; W = []
    for s in range(4): v = np.zeros(16, complex); v[L] = np.exp(-2j * math.pi * s * np.arange(4) / 4) / 2; W.append(v)
    turn = [float(np.angle(np.vdot(v, U @ v)) / 2 / math.pi % 1) for v in W]; res = max(float(abs(U @ v - np.exp(2j * math.pi * z) * v).max()) for v, z in zip(W, turn)); S = sum(W) / 2
    R['waves'] = {'turn': turn, 'error': res, 'sum': np.round(abs(S) ** 2, 12).tolist()}


def on(psi, U, k): return np.moveaxis(np.tensordot(U, psi, (1, k)), 0, k)


def turns():
    def phase(s, t, *q): i = [slice(None)] * 3; [i.__setitem__(k, 1) for k in q]; s = s.copy(); s[tuple(i)] *= np.exp(2j * math.pi * t); return s
    def fourier(s, g):                                                                          # axis 0 is the qubit k = 3 (highest bit), axis 2 the qubit k = 1
        G = [(j, k) for j in range(3) for k in range(j, 3)]
        for j, k in (G if g > 0 else reversed(G)): s = on(s, H, j) if j == k else phase(s, g / 2 ** (k - j + 1), j, k)
        return s
    out = {}
    for name, T in (('plus6', [6 / 2 ** k for k in (3, 2, 1)]), ('minus2', [-2 / 2 ** k for k in (3, 2, 1)])):
        L = []
        for b in range(8):
            s = np.zeros((2, 2, 2), complex); s[b >> 2 & 1, b >> 1 & 1, b & 1] = 1; s = fourier(s, 1)
            for ax, t in enumerate(T): s = phase(s, t, ax)
            L.append(int(np.argmax(abs(fourier(s, -1)).ravel())))
        out[name] = L
    out['turn'] = [6 / 2 ** k % 1 for k in (1, 2, 3)]; R['turns'] = out


def leftover():
    out = {}
    for name, bit in (('none', lambda x: 0), ('high', lambda x: x >> 1), ('low', lambda x: x & 1)):
        s = np.zeros((4, 16, 2), complex)
        for x in range(4): s[x, 4 ** x % 15, bit(x)] = .5
        F = np.exp(-2j * math.pi * np.outer(range(4), range(4)) / 4) / 2; out[name] = (abs(np.tensordot(F, s, (1, 0))) ** 2).sum((1, 2)).round(12).tolist()
    R['leftover'] = out


def errors():
    rng = np.random.default_rng(8); G = 12 * 1470; u = rng.random(400000); u = np.log(u); passes = lambda p: float((np.floor(u / math.log1p(-p)) >= G).mean())       # the gate that fails first
    lo, hi = 1e-6, 1e-3
    for _ in range(40): mid = math.sqrt(lo * hi); lo, hi = (mid, hi) if passes(mid) > .5 else (lo, mid)
    R['errors'] = {'G': G, 'p': lo, 'curve': [[p, passes(p)] for p in (3e-6, 1e-5, 2e-5, 4e-5, 8e-5, 1.6e-4, 4e-4)]}


def distance():
    out = {}
    for p in (1e-3, 5e-3):
        d, e = 1, 1e-2 * p / 1e-2; L = [[d, e]]
        while e > 1.0000001e-15: d += 2; e *= p / 1e-2; L.append([d, e])
        out[str(p)] = {'d': d, 'qubits': 2 * (d + 1) ** 2, 'curve': L}
    scan = []
    for p in np.logspace(-4, math.log10(6e-3), 24):
        d, e = 1, p
        while e > 1.0000001e-15: d += 2; e *= p / 1e-2
        scan.append([float(p), 2 * (d + 1) ** 2])
    out['scan'] = scan; R['distance'] = out


def message():
    lock = lambda m: m * m * m % 33; found = [m for m in range(33) if lock(m) == 31]; r = len(ring(31, 33)); f = next(k for k in range(1, 50) if 3 * k % 20 == 1); g = next(k for k in range(1, 50) if 3 * k % r == 1)
    def up(m, k):
        y = 1
        for _ in range(k): y = y * m % 33
        return y
    R['message'] = {'message': found, 'order': r, 'with_factors': [f, up(31, f)], 'with_order': [g, up(31, g)], 'all_open': all(up(lock(m), 7) == m for m in range(33))}


for f in (gcd, bases, factor, outcomes, waves, turns, leftover, errors, distance, message): f(); print('%-10s %5.1f s' % (f.__name__, time.time() - t0), str({k: v for k, v in list(R.values())[-1].items() if k not in ('curve', 'P', 'share', 'scan')})[:600], flush=True)
B, F = R['bases'], R['factor'];
R['table'] = {'gcd': [13, R['gcd']['gcd']], 'bases': [[4, 2, 2, 2], [len(B[a]['ring']) for a in (2, 4, 11, 14)]], 'factor': [[12, 18], [F['order'], len(F['good'])]], 'outcomes': [[6, 3, 2], [R['outcomes']['den'][m] for m in (427, 171, 256)]], 'waves': [[0, .25, .5, .75], R['waves']['turn']],
              'turns': [[(b - 2) % 8 for b in range(8)], R['turns']['plus6']], 'leftover': [[.5, .25, .5], [R['leftover'][k][0] for k in ('none', 'high', 'low')]], 'errors': [math.log(2) / 17640, R['errors']['p']], 'distance': [[1352, 15488], [R['distance'][k]['qubits'] for k in ('0.001', '0.005')]], 'message': [[4, 5], [R['message']['message'][0], R['message']['order']]]}
R['f'] = ''.join(map(str, np.random.default_rng(12).permutation([0, 1] * 512)))            # a random balanced function of ten bits, only for the drawings borrowed from an earlier lecture
print(json.dumps(R['table'], default=float)); json.dump(R, open(sys.argv[1], 'w'), default=float)
