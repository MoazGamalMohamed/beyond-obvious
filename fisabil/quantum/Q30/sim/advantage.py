"""advantage.py: random circuits, how we check them, and what they cost an ordinary computer.
   python advantage.py OUT.json [part ...]     parts: speckle depth noise shots cut paths wall
Qubits stand on a grid. A cycle = one random gate on every qubit (a quarter turn about X, Y or X+Y, never the same twice), then CZ on one of four sets of neighbours."""
import json, sys, time
import numpy as np

W = np.array([[0, np.exp(-.25j * np.pi)], [np.exp(.25j * np.pi), 0]]); X = np.array([[0, 1], [1, 0]], complex); Y = np.array([[0, -1j], [1j, 0]]); Z = np.diag([1., -1]).astype(complex); I = np.eye(2, dtype=complex)
TURN = [(I - 1j * P) / np.sqrt(2) for P in (X, Y, W)]                              # quarter turns


def pattern(R, C, k):                                                              # the neighbours that meet in cycle k
    q = lambda r, c: r * C + c; S = []
    A = [[(q(r, c), q(r, c + 1)) for r in range(R) for c in range(C - 1) if (r + c) % 2 == s] for s in (0, 1)]
    B = [[(q(r, c), q(r + 1, c)) for r in range(R - 1) for c in range(C) if (r + c) % 2 == s] for s in (0, 1)]
    return [A[0], B[0], A[1], B[1]][k % 4]


def circuit(R, C, d, rng):                                                         # [(gates on one qubit, pairs), ...] and a last layer of gates
    old = -np.ones(R * C, int); out = []
    for k in range(d + 1):
        g = rng.integers(0, 3, R * C)
        while (g == old).any(): m = g == old; g[m] = rng.integers(0, 3, m.sum())
        old = g; out.append((g, pattern(R, C, k) if k < d else []))
    return out


def one(v, U, j, n):                                                               # U on qubit j; v may carry a first axis of many states
    s = v.shape; w = v.reshape(-1, 2, 2 ** (n - 1 - j)); return np.einsum('ab,ibk->iak', U, w).reshape(s)


def signs(n): return 1. - 2 * ((np.arange(2 ** n)[:, None] >> (n - 1 - np.arange(n))) & 1)


def czs(pairs, b):                                                                 # all CZ of a cycle as one diagonal
    d = np.ones(len(b))
    for i, j in pairs: d = d * np.where((b[:, i] < 0) & (b[:, j] < 0), -1, 1)
    return d


def run(cir, n, b, v=None, err=None):
    """The state after the circuit. err(k, v) may disturb the states after cycle k."""
    if v is None: v = np.zeros(2 ** n, complex); v[0] = 1
    for k, (g, pairs) in enumerate(cir):
        for j in range(n): v = one(v, TURN[g[j]], j, n)
        if pairs: v = v * czs(pairs, b)
        if err: v = err(k, v, pairs)
    return v


def pauli(v, j, w, n): return one(v, (I, X, Y, Z)[w], j, n)


def speckle():
    """How often a string has probability x/N, for sixteen qubits; and one small pattern before and after a single error."""
    n = 16; b = signs(n); rng = np.random.default_rng(1); x = np.concatenate([2 ** n * abs(run(circuit(4, 4, 16, rng), n, b)) ** 2 for _ in range(6)])
    e = np.linspace(0, 8, 33); h = np.histogram(x, e)[0] / len(x) / (e[1] - e[0])
    m = 9; bb = signs(m); r = np.random.default_rng(5); cir = circuit(3, 3, 12, r); p = abs(run(cir, m, bb)) ** 2
    def hit(k0, j, w): return abs(run(cir, m, bb, err=lambda k, v, _: pauli(v, j, w, m) if k == k0 else v)) ** 2
    q = hit(4, 4, 1); N = 2 ** m
    corr = []                                                                      # what is left of the pattern when one gate fails t cycles before the end
    for t in range(0, 13):
        a = [(N * p @ hit(12 - t, j, w) - 1) / (N * p @ p - 1) for j in range(m) for w in (1, 2, 3)]; corr.append([t, float(np.mean(a))])
    return {'hist': np.c_[(e[1:] + e[:-1]) / 2, h].tolist(), 'tail': [[float(t), float((x > t).mean())] for t in range(0, 11)], 'mean2': float((x ** 2).mean()), 'mean3': float((x ** 3).mean()),
            'pattern': (N * p).tolist(), 'broken': (N * q).tolist(), 'score': [float(N * p @ p - 1), float(N * p @ q - 1)], 'after': corr}


def depth():
    """Mean of x^2 with the depth: 2^n for one certain string, 2 for speckle."""
    out = {}
    for R, C in ((2, 3), (3, 3), (3, 4), (4, 4)):
        n = R * C; b = signs(n); row = np.zeros(17); T = 6 if n > 12 else 20
        for s in range(T):
            cir = circuit(R, C, 16, np.random.default_rng(100 + s)); v = np.zeros(2 ** n, complex); v[0] = 1
            for k, (g, pairs) in enumerate(cir):
                for j in range(n): v = one(v, TURN[g[j]], j, n)
                row[k] += 2 ** n * (abs(v) ** 4).sum() / T                         # k cycles, then the last gates
                if pairs: v = v * czs(pairs, b)
        out[str(n)] = [[k, float(r)] for k, r in enumerate(row)]
    return out


def noisy(e):
    """Twelve qubits. After every CZ a random pair of Pauli matrices strikes with probability e. Fidelity, score and (1-e)^G."""
    R, C = 3, 4; n = 12; b = signs(n); N = 2 ** n; T = 160; row = []
    for d in (4, 8, 12, 16, 20, 24):
        F = S = 0; G = 0; K = 3
        for s in range(K):
            rng = np.random.default_rng(1000 * d + s); cir = circuit(R, C, d, rng); G = sum(len(p) for _, p in cir); psi = run(cir, n, b); p = abs(psi) ** 2
            def err(k, v, pairs):
                for i, j in pairs:
                    for t in np.nonzero(rng.random(T) < e)[0]: w = rng.integers(1, 16); v[t] = pauli(pauli(v[t], i, w & 3, n), j, w >> 2, n)
                return v
            v0 = np.zeros((T, N), complex); v0[:, 0] = 1; V = run(cir, n, b, v0, err)
            F += (abs(V @ psi.conj()) ** 2).mean() / K; S += (N * (abs(V) ** 2 @ p).mean() - 1) / (N * p @ p - 1) / K
        row.append([d, G, float(F), float(S), (1 - e) ** G])
    return row


def noise():
    from multiprocessing import Pool
    with Pool(3) as P: return dict(zip(('0.003', '0.01', '0.03'), P.map(noisy, (.003, .01, .03))))


def shots():
    """The score of M strings from a machine of fidelity F, many times: its mean and its spread."""
    n = 12; b = signs(n); rng = np.random.default_rng(3); p = abs(run(circuit(3, 4, 20, rng), n, b)) ** 2; N = 2 ** n; out = []; F = .05; q = F * p + (1 - F) / N
    for M in (100, 1000, 10000, 100000):
        s = [N * p[rng.choice(N, M, p=q)].mean() - 1 for _ in range(400 if M < 1e5 else 100)]; out.append([M, float(np.mean(s)), float(np.std(s)), 1 / np.sqrt(M)])
    return {'F': F, 'rows': out, 'full': float(N * p @ p - 1)}


def cut():
    """Twelve qubits cut into two halves of six. CZ = (0 on the left: nothing) + (1 on the left: Z on the right), so K cut gates give 2^K products. We add only a part of them."""
    n = 12; b6 = signs(6); out = []; full = None; b = signs(n)
    for s in range(3):
        rng = np.random.default_rng(40 + s); cir = circuit(3, 4, 12, rng); L = [0, 1, 4, 5, 8, 9]; Rr = [2, 3, 6, 7, 10, 11]; pos = {q: i for i, q in enumerate(L)} | {q: i for i, q in enumerate(Rr)}
        A = np.zeros((1, 64), complex); A[0, 0] = 1; B = A.copy(); K = 0
        for g, pairs in cir:
            for q in L: A = one(A, TURN[g[q]], pos[q], 6)
            for q in Rr: B = one(B, TURN[g[q]], pos[q], 6)
            A = A * czs([(pos[i], pos[j]) for i, j in pairs if i in L and j in L], b6); B = B * czs([(pos[i], pos[j]) for i, j in pairs if i in Rr and j in Rr], b6)
            for i, j in pairs:
                if (i in L) != (j in L):
                    a = b6[:, pos[i]]; A = np.concatenate([A * (a > 0), A * (a < 0)]); B = np.concatenate([B, B * b6[:, pos[j]]]); K += 1
        psi = A.T @ B                                                              # the exact state, left index times right index
        test = run(cir, n, b).reshape((2,) * 12).transpose(L + Rr).reshape(64, 64); full = max(full or 0, float(abs(psi - test).max()))
        for f in (1 / 256, 1 / 64, 1 / 16, 1 / 8, 1 / 4, 1 / 2, 1):
            m = max(1, round(f * 2 ** K)); a = []
            for _ in range(8): c = rng.choice(2 ** K, m, replace=False); part = A[c].T @ B[c]; a.append(abs(np.vdot(psi, part)) ** 2 / np.vdot(part, part).real)
            out.append([K, f, float(np.mean(a))])
    fs = sorted({r[1] for r in out}); return {'cuts': K, 'error': full, 'rows': [[f, float(np.mean([r[2] for r in out if r[1] == f]))] for f in fs]}


def paths():
    """One amplitude in two ways: the whole table, or all the paths one after another with almost no memory."""
    n = 6; b = signs(n); out = []
    for d in (1, 2, 3):
        cir = circuit(2, 3, d, np.random.default_rng(d)); psi = run(cir, n, b); count = [0]
        def amp(k, y):                                                             # amplitude of the string y after the gates of cycle k; one string in the hand at a time
            g = cir[k][0]; s = 0
            if k == 0: count[0] += 1; r = 1; [r := r * TURN[g[j]][y >> (n - 1 - j) & 1, 0] for j in range(n)]; return r
            dz = czs(cir[k - 1][1], b)
            for x in range(2 ** n):
                r = 1.
                for j in range(n): r = r * TURN[g[j]][y >> (n - 1 - j) & 1, x >> (n - 1 - j) & 1]
                s += r * dz[x] * amp(k - 1, x)
            return s
        if d < 3: a = amp(d, 5); out.append([d, count[0], float(abs(a - psi[5]))])
    return out


def wall():
    """Seconds of this program for one cycle, and memory, with every new qubit."""
    out = []
    for n in range(14, 23):
        v = np.zeros(2 ** n, complex); v[0] = 1; r = []
        for _ in range(3):
            t = time.perf_counter()
            for j in range(n): v = one(v, TURN[j % 3], j, n)
            r.append(time.perf_counter() - t)
        out.append([n, min(r), 16 * 2 ** n])
    return out


if __name__ == '__main__':
    path = sys.argv[1]; parts = sys.argv[2:] or ['speckle', 'depth', 'noise', 'shots', 'cut', 'paths', 'wall']
    try: R = json.load(open(path))
    except OSError: R = {}
    for p in parts: t = time.time(); R[p] = globals()[p](); print('%-8s %.1f s' % (p, time.time() - t), flush=True)
    json.dump(R, open(path, 'w'), default=float)
