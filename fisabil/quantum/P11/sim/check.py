"""check.py OUT.json : the ten answers of the eleventh problem session, checked by programs that do not use the laws of the solutions.
   1  pair       CNOT, rotation, CNOT on the four amplitudes of two qubits; then without the last gate
   2  steps      a row of eight spins (256 amplitudes): the smallest number of steps that brings the error below 1e-4, simple and symmetric
   3  hop        an electron passes over others: exchange the electrons one by one, and the same with five Pauli matrices on 64 amplitudes
   4  budget     a million runs, every gate fails at random: after how many gates is one run of ten still clean?
   5  valley     the energy of a qubit in the field X + Z on a fine grid of angles, and the part of the wrong state in it
   6  shots      measured results +1 and -1, term by term, added up to one energy, again and again
   7  zero       two measured points with random errors, continued to zero noise, a million times
   8  score      every gate of the circuit of 2019 fails at random; then strings of a mixture are read
   9  race       Grover's steps counted for small lists (the sum over all places in every step), an ordinary search by trying
  10  spoof      a random circuit on 16 qubits (65536 amplitudes): an ideal machine, and an ordinary computer that takes the brightest of k strings
The last entry, table, holds our results beside these. Fixed seeds: a second run gives the same numbers. Needs numpy only. Less than a minute."""
import json, sys, time
from multiprocessing import Pool
import numpy as np
R = {}; RNG = np.random.default_rng
X, Y, Z, I2 = np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1., -1]).astype(complex), np.eye(2, dtype=complex)
def kron(L):
    m = np.eye(1)
    for a in L: m = np.kron(m, a)
    return m


def pair(a=.3):                                                                # a = J t
    C = np.eye(4)[[0, 1, 3, 2]]; Rz = kron([I2, np.diag(np.exp([1j * a, -1j * a]))]); U = C @ Rz @ C; V = Rz @ C; e = np.eye(4)
    R['pair'] = {k: float(np.angle(U[i, i]) / a) for k, i in (('00', 0), ('01', 1), ('10', 2), ('11', 3))}; v = V @ e[3]; R['pair']['cut'] = {'where': format(int(np.argmax(abs(v))), '02b'), 'phase': float(np.angle(v[np.argmax(abs(v))]) / a)}


def steps(N=8, goal=1e-4):
    op = lambda d: kron([d.get(j, I2) for j in range(N)]); A = sum(op({j: Z, j + 1: Z}) for j in range(N - 1)).real; C = sum(op({j: X}) for j in range(N)).real
    def ex(M, t): w, v = np.linalg.eigh(M); return (v * np.exp(1j * t * w)) @ v.conj().T
    v0 = np.eye(2 ** N)[0]; exact = ex(A + C, 1.) @ v0
    def err(m, sym):
        d = 1 / m; S = ex(C, d / 2) @ ex(A, d) @ ex(C, d / 2) if sym else ex(C, d) @ ex(A, d)
        return float(np.linalg.norm(np.linalg.matrix_power(S, m) @ v0 - exact))
    out = {'curve': {n: [[m, err(m, s)] for m in (4, 8, 16, 32, 64, 128, 256, 512, 1024)] for n, s in (('simple', 0), ('symmetric', 1))}}
    for n, s in (('simple', 0), ('symmetric', 1)):
        a, b = 1, 40000
        while b - a > 1: c = (a + b) // 2; a, b = (a, c) if err(c, s) < goal else (c, b)
        out[n] = b
    out['64'] = [err(64, 0), err(64, 1)]; R['steps'] = out


def hop():
    def swaps(L):                                                              # neighbours change places until the list is in order; every exchange gives -1
        s, L = 1, list(L)
        for _ in L:
            for i in range(len(L) - 1):
                if L[i] > L[i + 1]: L[i], L[i + 1] = L[i + 1], L[i]; s = -s
        return s
    H = .5 * (kron([I2, X, Z, Z, Z, X]) + kron([I2, Y, Z, Z, Z, Y])); vec = lambda S: np.eye(64)[int(''.join('1' if j in S else '0' for j in range(1, 7)), 2)]
    R['hop'] = {n: [swaps(L), float((vec(L) @ H @ vec(S)).real)] for n, S, L in (('235', (2, 3, 5), (6, 3, 5)), ('2345', (2, 3, 4, 5), (6, 3, 4, 5)))}
    a = .37; C = lambda c, t, n=5: kron([np.diag([1., 0]) if j == c else I2 for j in range(n)]) + kron([np.diag([0, 1.]) if j == c else X if j == t else I2 for j in range(n)])
    U = np.eye(32)
    for j in range(4): U = C(j, 4) @ U
    U = kron([I2] * 4 + [np.diag(np.exp([-1j * a, 1j * a]))]) @ U
    for j in range(3, -1, -1): U = C(j, 4) @ U
    R['hop']['gates'] = 8; R['hop']['same'] = float(abs(U - np.diag(np.exp(-1j * a * np.diag(kron([Z] * 5))))).max())


def budget(e=5e-4):
    f = np.sort(RNG(4).geometric(e, 10 ** 6) - 1); G = int(f[int(.9 * len(f))]); R['budget'] = {'G': G, 'layers100': G // 50, 'layers200': G // 100, 'curve': [[g, float((f >= g).mean())] for g in range(0, 8001, 500)]}


def valley():
    H = X + Z; th = np.linspace(0, np.pi, 180001); E = [(c * c * H[0, 0] + s * s * H[1, 1] + 2 * s * c * H[0, 1]).real for c, s in ((np.cos(th), np.sin(th)),)][0]; w, v = np.linalg.eigh(H); u = np.array([0, 1])
    R['valley'] = {'angle': float(np.degrees(th[np.argmin(E)])), 'E': float(E.min()), 'at90': float((u @ H @ u).real), 'wrong': float(abs(np.vdot(v[:, 1], u)) ** 2), 'curve': [[float(np.degrees(a)), float(b)] for a, b in zip(th[::3000], E[::3000])]}


def shots(S=36.):
    g = RNG(6); c = g.exponential(1, 1000); c *= S / c.sum(); out = {'curve': []}  # a thousand terms whose sizes add up to 36
    def spread(M, n=400): m = np.maximum(1, np.round(M * c / S)).astype(np.int64); return float(np.std([(c * (2 * g.binomial(m, .5) / m - 1)).sum() for _ in range(n)]))
    for M in (1e6, 1e7, 1e8, 1e9, 1e10, 1e11): out['curve'].append([M, spread(M)])
    out['need'] = spread(1.3e9, 4000); out['need2'] = spread(1.3e11, 4000); R['shots'] = out


def zero(s=.01):
    g = RNG(7); f = lambda a, b: (a - (b - a) / .6, a * (a / b) ** (1 / .6)); L, E = f(.54, .43); a, b = .54 + s * g.standard_normal(10 ** 6), .43 + s * g.standard_normal(10 ** 6); q = f(a, b)[1]; q2 = f(.54 + s / 5 * g.standard_normal(10 ** 6), .43 + s / 5 * g.standard_normal(10 ** 6))[1]
    R['zero'] = {'line': L, 'exp': E, 'spread': float(q.std()), 'spread25': float(q2.std()), 'some': q[:40].tolist()}


def read(a): M, F, s = a; g = RNG(1000 + s); k = g.binomial(M, F); return float((g.gamma(2, 1, k).sum() + g.exponential(1, M - k).sum()) / M - 1)    # a string of an ideal run is read with a weight of its own brightness: density x exp(-x)
def score():
    g = RNG(8); N = 4 * 10 ** 7; bad = sum(g.binomial(n, e, N).astype(np.int32) for n, e in ((1113, .0016), (430, .0062), (53, .038))); F = float((bad == 0).mean()); M = round(25 / F ** 2)
    with Pool(4) as q: res = q.map(read, [(M, F, s) for s in range(400)])
    R['score'] = {'F': F, 'M': M, 'mean': float(np.mean(res)), 'spread': float(np.std(res)), 'ratio': float(F / np.std(res))}


def race():
    out = []
    for n in (8, 10, 12, 14, 16):
        v = np.full(2 ** n, 2 ** (-n / 2)); k = 0; best = 0
        while True:
            v[3] = -v[3]; v = 2 * v.mean() - v
            if v[3] ** 2 < best: break
            best = v[3] ** 2; k += 1
        out.append([n, k, k / 2 ** (n / 2)])
    g = RNG(9); tries = float(np.mean([int(np.flatnonzero(g.permutation(4096) == 7)[0]) + 1 for _ in range(4000)]) / 4096); r = out[-1][2]; day = 86400.
    R['race'] = {'grover': out, 'tries': tries, 'years': tries * 2 ** 60 / 1e9 / day / 365.25, 'hours': r * 2 ** 30 * 1e-4 / 3600, 'minutes': tries * 2 ** 60 / 1e15 / 60}


def circuit(n=4, m=4, cycles=16, seed=10):
    g = RNG(seed); q = n * m; v = np.zeros((2,) * q, complex); v[(0,) * q] = 1; r = np.sqrt(.5); W = (X + Y) * r; root = lambda A: (I2 - 1j * A) * r; S = [root(X), root(Y), root(W)]
    for c in range(cycles):
        for j in range(q): v = np.moveaxis(np.tensordot(S[g.integers(3)], v, (1, j)), 0, j)
        for a in range(n):
            for b in range(m):
                for da, db, k in ((0, 1, 0), (1, 0, 1)):
                    if a + da < n and b + db < m and c % 4 == k + 2 * ((a + b) % 2): i = [slice(None)] * q; i[a * m + b] = 1; i[(a + da) * m + b + db] = 1; v[tuple(i)] *= -1
    p = np.abs(v.reshape(-1)) ** 2; return p / p.sum()
def spoof():
    p = circuit(); N = len(p); x = N * p; g = RNG(11); T = 400000; ideal = x[np.searchsorted(np.cumsum(p), g.random(T)).clip(0, N - 1)]; out = {'ideal': float(ideal.mean() - 1), 'k': {}}
    for k in (1, 2, 3, 4, 5, 6): b = x[g.integers(N, size=(T, k))].max(1); out['k'][k] = float(b.mean() - 1); four = b if k == 4 else (four if k > 4 else None)
    out['dark'] = [float((ideal < .5).mean()), float((four < .5).mean())]; e = np.arange(0, 8.01, .5); out['hist'] = [[float(a + .25), float(b), float(c)] for a, b, c in zip(e, np.histogram(ideal, e)[0] / T / .5, np.histogram(four, e)[0] / T / .5)]; out['tiles'] = x[:256].tolist(); R['spoof'] = out


if __name__ == '__main__':
    for f in (pair, steps, hop, budget, valley, shots, zero, score, race, spoof): t = time.time(); f(); print('%-8s %.1f s' % (f.__name__, time.time() - t), flush=True)
    P, S, H, B, V, D, Q, C, G, O = (R[k] for k in ('pair', 'steps', 'hop', 'budget', 'valley', 'shots', 'zero', 'score', 'race', 'spoof'))
    R['table'] = {'pair': [[1, -1], [P['11'], P['01']]], 'steps': [[20480, 123], [S['simple'], S['symmetric']]], 'hop': [[1, -1], [H['235'][1], H['2345'][1]]], 'budget': [[92, 46], [B['layers100'], B['layers200']]], 'valley': [[-1.414, .146], [V['E'], V['wrong']]],
        'shots': [[1e-3, 1e-4], [D['need'], D['need2']]], 'zero': [[.79, .05], [Q['exp'], Q['spread']]], 'score': [[.0015, 5], [C['F'], C['ratio']]], 'race': [[18, 23, 10], [G['years'], G['hours'], G['minutes']]], 'spoof': [[1.08, .024], [O['k'][4], O['dark'][1]]]}
    [print(k, v) for k, v in R['table'].items()]; json.dump(R, open(sys.argv[1], 'w'), default=int)
