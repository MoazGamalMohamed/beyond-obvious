"""check.py OUT.json : the ten answers of the seventh problem session, checked by programs that do not use the laws of the solutions.
   1  guess      eight drawers: some are opened, then one of the others is guessed; 400 000 random games
   2  sixteen    all amplitudes of 16 drawers, gate after gate (Hadamard on every qubit, sign changes)
   3  share      32 drawers, the keys in a quarter, a half, three quarters of them; then the same with as many empty drawers more
   4  unknown    1024 drawers: random numbers of steps, a measurement, a new start after every failure; 40 000 games
   5  promise    one key, k uses, all amplitudes for N = 64 ... 16384: the success with k = N^(1/2)/100 and 2 % of it; the case 10^12 with the two different amplitudes that exist
   6  counting   256 drawers, 16 keys, phase estimation with 4 and with 7 counting qubits, all amplitudes
   7  poll       random polls of 1000 and of 250 000 people
   8  walk       four steps of the quantum walk, all amplitudes; the coin by counting all 16 paths
   9  maze       the random walker as a chain of columns, solved as linear equations; the quantum particle on every column
  10  sure       eight drawers and one more qubit, all 16 amplitudes; the turn of the qubit is found by trying, not from 18 degrees
The last entry, table, holds our ten results beside these. Fixed seeds: a second run gives the same numbers."""
import itertools, json, sys, time
import numpy as np

R = {}; t0 = time.time(); S2 = 2 ** -.5


def had(a):
    """Hadamard on every qubit"""
    a = a.copy(); n = a.size.bit_length() - 1
    for q in range(n): b = a.reshape(2 ** q, 2, -1); a = np.stack([b[:, 0] + b[:, 1], b[:, 0] - b[:, 1]], 1).reshape(-1) * S2
    return a


def search(N, keys, k):
    """probability of a key after 0 ... k steps, gate after gate"""
    a = np.zeros(N); a[0] = 1; a = had(a); P = [float((a[keys] ** 2).sum())]
    for _ in range(k): a[keys] *= -1; a = had(a); a[1:] *= -1; a = had(a); P.append(float((a[keys] ** 2).sum()))
    return P, a


def guess():
    rng = np.random.default_rng(1); G = 400000; key = rng.integers(0, 8, G); order = np.argsort(rng.random((G, 8)), 1)
    R['guess'] = [float((order[:, :q + 1] == key[:, None]).any(1).mean()) for q in range(8)]          # q opened, the next one is the guess


def sixteen():
    P, _ = search(16, [5], 6); _, a = search(16, [5], 1); R['sixteen'] = {'P': P, 'wanted': float(a[5] * 4), 'empty': float(a[0] * 4), 'best': int(np.argmax(P[:5]))}


def share():
    R['share'] = {'32': [[M / 32, search(32, list(range(M)), 1)[0][1]] for M in range(1, 32)], '64': [[M / 32, search(64, list(range(M)), 1)[0][1]] for M in range(1, 32)]}


def unknown():
    rng = np.random.default_rng(4); out = []
    for M in (1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377):
        P = np.array(search(1024, list(range(M)), 31)[0]); G = 40000; steps = np.zeros(G); left = np.arange(G)
        first = None
        while left.size:
            j = rng.integers(0, 32, left.size); steps[left] += j; ok = rng.random(left.size) < P[j]
            if first is None: first = float(ok.mean())
            left = left[~ok]
        out.append([M, float(P.mean()), first, float(steps.mean())])
    R['unknown'] = {'curve': search(1024, [77], 40)[0], 'games': out}


def promise():
    big = []
    for n in (12, 14, 16):
        N = 2 ** n; k = 2 ** (n // 2 - 4); big.append([N, k, search(N, [N // 3], k)[0][k]])
    N, k = 10 ** 12, 10 ** 4; x = y = 1e-6                                              # one wanted amplitude x, and N - 1 equal ones y
    for _ in range(k): x = -x; m = (x + (N - 1) * y) / N; x, y = 2 * m - x, 2 * m - y
    k9 = 0; u = v = 1e-6
    while u * u < .99: u = -u; m = (u + (N - 1) * v) / N; u, v = 2 * m - u, 2 * m - v; k9 += 1
    R['promise'] = {'small': big, 'P': x * x, 'uses99': k9}


def counting():
    R['counting'] = {}
    f = np.ones(256); f[np.random.default_rng(6).choice(256, 16, replace=False)] = -1
    for t in (4, 7):
        T = 2 ** t; a = np.full(256, 1 / 16); X = np.zeros((T, 256))
        for x in range(T): X[x] = a / T ** .5; a = f * a; a = 2 * a.mean() - a
        p = (abs(np.fft.fft(X, axis=0) / T ** .5) ** 2).sum(1); m = np.arange(T); e = 256 * np.sin(np.pi * m / T) ** 2; h = m <= T // 2; q = p[h] + np.where((m[h] > 0) & (m[h] < T // 2), p[(-m[h]) % T], 0)
        s = np.argsort(-q)[:2]; R['counting'][str(t)] = {'best': [[float(e[i]), float(q[i]), int(i)] for i in s], 'all': [[float(u), float(v)] for u, v in zip(e[h], q)]}


def poll():
    rng = np.random.default_rng(7); R['poll'] = [[int(T), float(rng.binomial(T, .5, 20000).std() / T)] for T in (100, 1000, 3160, 10000, 31600, 100000, 250000, 1000000)]
    E = []; Ms = np.random.default_rng(8).integers(400, 624, 40)
    for t in range(6, 13):                                                              # 1024 drawers, about half of them with a key: the error of the estimate that 8 of 10 runs keep, mean of 40 lists
        T = 2 ** t; e8 = []
        for M in Ms:
            x, y = M ** .5 / 32, (1024 - M) ** .5 / 32; X = np.zeros((T, 2)); u, v = x, y        # all keys share one amplitude and all empty drawers another one
            for j in range(T): X[j] = u, v; u = -u; m = u * x + v * y; u, v = 2 * m * x - u, 2 * m * y - v
            p = (abs(np.fft.fft(X, axis=0) / T) ** 2).sum(1); e = abs(np.sin(np.pi * np.arange(T) / T) ** 2 - M / 1024); s = np.argsort(e); e8.append(e[s][np.searchsorted(np.cumsum(p[s]), .8)])
        E.append([T, float(np.mean(e8))])
    R['pollq'] = E


def walk(n=4, start=(1, 0)):
    a = {(0, 0): start[0], (1, 0): start[1]}
    for _ in range(n):
        b = {}
        for (d, x), v in a.items(): b[0, x + 1] = b.get((0, x + 1), 0) + v * S2; b[1, x - 1] = b.get((1, x - 1), 0) + v * S2 * (1 - 2 * d)
        a = b
    return {x: sum(abs(a.get((d, x), 0)) ** 2 for d in (0, 1)) for x in range(-n, n + 1, 2)}


def walks():
    c = {x: 0 for x in range(-4, 5, 2)}
    for s in itertools.product((1, -1), repeat=4): c[sum(s)] += 1 / 16
    q, e = walk(), walk(4, (S2, 1j * S2)); R['walk'] = {'x': list(c), 'quantum': [float(q[x]) for x in c], 'coin': list(c.values()), 'balanced': [float(e[x]) for x in c], 'mean': float(sum(x * p for x, p in q.items()))}


def maze():
    def reach(n):
        """probability to come from column n+1 to the exit before column n; unknowns: the columns n+1 ... 2n"""
        A = np.zeros((n, n)); b = np.zeros(n)
        for i in range(n):
            A[i, i] = 1
            if i > 0: A[i, i - 1] = -2 / 3
            if i < n - 1: A[i, i + 1] = -1 / 3
            else: b[i] = 1 / 3
        return np.linalg.solve(A, b)
    def time_(n):
        C = 2 * n + 2; H = np.diag([1.] * (C - 1), 1); H[n, n + 1] = 2 ** .5; H += H.T; e, v = np.linalg.eigh(H); t = np.arange(0, 1.5 * n + 6, .02); p = abs((v[-1] * v[0] * np.exp(-1j * np.outer(t, e))).sum(1)) ** 2; return float(t[p.argmax()]), float(p.max())
    R['maze'] = {'cols3': [0, *map(float, reach(3)), 1], 'reach': [[n, float(reach(n)[0])] for n in range(1, 31)], 'time': [[n, *time_(n)] for n in range(2, 31)]}


def sure():
    def run(c, k=2):
        a = np.zeros(16); a[:8] = (1 - c * c) ** .5 / 8 ** .5; a[8:] = c / 8 ** .5; s = a.copy(); P = [a[8 + 5] ** 2]
        for _ in range(k): a[8 + 5] *= -1; a = 2 * s * (s @ a) - a; P.append(float(a[8 + 5] ** 2))
        return P
    c = np.linspace(0, 1, 4001); P = np.array([run(x) for x in c]); i = int(P[:, 2].argmax()); one = float(P[:, 1].max()); R['sure'] = {'c2': float(c[i] ** 2), 'best': float(P[i, 2]), 'P': P[i].tolist(), 'plain': run(1.), 'one': one, 'curve': [[float(c[j] ** 2), float(P[j, 1]), float(P[j, 2])] for j in range(0, 4001, 100)]}


for f in (guess, sixteen, share, unknown, promise, counting, poll, walks, maze, sure): f(); print('%5.1f s  %s' % (time.time() - t0, f.__name__), flush=True)
s32 = dict(map(tuple, R['share']['32'])); s64 = dict(map(tuple, R['share']['64'])); g1 = R['unknown']['games'][0]; c4, c7 = R['counting']['4']['best'], R['counting']['7']['best']; po = dict(map(tuple, R['poll'])); r = dict(map(tuple, R['maze']['reach'])); q = lambda x: float(np.sin(x) ** 2)
R['table'] = {'guess': [[4 / 8, 6 / 8, 7 / 8], [R['guess'][i] for i in (3, 5, 6)]], 'sixteen': [[11 / 4, 121 / 256, 3], [R['sixteen']['wanted'], R['sixteen']['P'][1], R['sixteen']['best']]], 'share': [[1, .5, 0, q(3 * np.arcsin((3 / 8) ** .5))], [s32[.25], s32[.5], s32[.75], s64[.75]]],
              'unknown': [[.5 - np.sin(128 * np.arcsin(1 / 32)) / 128 / np.sin(2 * np.arcsin(1 / 32)), 15.5 / .595], [g1[2], g1[3]]], 'promise': [[4e-4, np.pi / 4 * 1e6], [R['promise']['P'], R['promise']['uses99']]], 'counting': [[256 * q(np.pi / 16), 256 * q(np.pi / 8), 256 * q(10 * np.pi / 128)], [c4[0][0], c4[1][0], c7[0][0]]],
              'poll': [[.5 / 1000 ** .5, 1e-3], [po[1000], po[250000]]], 'walk': [[1 / 16, 2 / 16, 2 / 16, 10 / 16, 1 / 16], R['walk']['quantum']], 'maze': [[1 / 15, 1 / (2 ** 31 - 1)], [r[3], r[30]]], 'sure': [[8 * q(np.pi / 10), 1], [R['sure']['c2'], R['sure']['best']]]}
R['f'] = ''.join(map(str, np.random.default_rng(12).permutation([0, 1] * 512)))            # a random balanced function, only for the drawings borrowed from an earlier lecture
json.dump(R, open(sys.argv[1], 'w')); print('%.1f s' % (time.time() - t0)); [print(k, np.round(np.array(a, float), 6).tolist(), np.round(np.array(b, float), 6).tolist()) for k, (a, b) in R['table'].items()]
