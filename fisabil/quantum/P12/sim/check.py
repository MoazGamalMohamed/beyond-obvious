"""check.py OUT.json : the ten answers of the twelfth problem session, checked by programs that do not use the laws of the solutions.
   1  turn       the same rotation on all nine qubits of a board (512 amplitudes), then every check is measured: how far did the protected state turn?
   2  readout    a million joint measurements; every readout of a check is wrong at random; majority of three
   3  cnot       the CNOT by three measurements on the amplitudes of three qubits, for the results +, -, -, with every possible correction
   4  distil     all 32768 patterns of errors on fifteen magic states, once and twice
   5  machines   two published machines: qubits x days and qubits x rounds, counted from the numbers printed in the papers
   6  event      copies of a bit with an event on twenty of them: errors thrown at random, the smallest number of copies that is enough
   7  codes      the checks of the code of 144 qubits and of a board of side 12, reduced to independent ones
   8  race       the smallest problem for which the quantum machine wins, found by trying
   9  wave       the circuit with one wave on all 11^6 solutions, then the score of what is measured
  10  boxes      superposition and mixture of twelve qubits: agreement, product of the X results, fidelity
The last entry, table, holds our results beside these. Fixed seeds: a second run gives the same numbers. Needs numpy only (2.0 or newer)."""
import itertools, json, sys, time
from multiprocessing import Pool
import numpy as np
R = {}; RNG = np.random.default_rng; T8 = np.exp(.25j * np.pi)


def squares(R_, C):                                                            # the checks of a board: (kind, qubits); blue (X) on top and bottom, orange (Z) left and right
    out = []
    for r in range(-1, R_):
        for c in range(-1, C):
            q = [a * C + b for a in (r, r + 1) for b in (c, c + 1) if 0 <= a < R_ and 0 <= b < C]; kind = 'X' if (r + c) % 2 == 0 else 'Z'
            if len(q) == 4 or (len(q) == 2 and ((r in (-1, R_ - 1)) and kind == 'X' or (c in (-1, C - 1)) and kind == 'Z')): out.append((kind, q))
    return out


def op(v, n, kind, q):                                                         # X or Z on the qubits q
    i = np.arange(2 ** n); m = sum(1 << (n - 1 - j) for j in q); return v[i ^ m] if kind == 'X' else v * (1 - 2. * (np.bitwise_count(i & m) & 1))
def project(v, n, kind, q, s): w = (v + s * op(v, n, kind, q)) / 2; return w, float(np.vdot(w, w).real)


def turn(angles=(1, 2, 3, 4, 6, 8, 12)):
    S = squares(3, 3); z = np.eye(512, dtype=complex)[0]
    for k, q in S: z = project(z, 9, k, q, 1)[0]
    z /= np.linalg.norm(z); o = op(z, 9, 'X', [0, 3, 6]); up = 9 - 2 * np.bitwise_count(np.arange(512)).astype(int); out = []
    for d in angles:
        v = np.exp(-.5j * np.radians(d) * up) * (z + o) / np.sqrt(2)
        for k, q in S: v = project(v, 9, k, q, 1)[0]
        out.append([d, abs(float(np.degrees(np.angle(np.vdot(o, v) / np.vdot(z, v))))), float(np.vdot(v, v).real)])
    R['turn'] = {'curve': out, 'three': out[2][1], 'six': out[4][1], 'quiet': out[2][2]}


def readout(T=10 ** 7):
    g = RNG(2); f = lambda q, r: float(((g.binomial(r, q, (T, 4)).astype(np.int8) > r / 2).sum(1) % 2).mean())
    R['readout'] = {'one': f(.01, 1), 'three': f(.01, 3), 'worse': f(.03, 3), 'curve': [[r, f(.01, r)] for r in (1, 3, 5)]}


def cnot():
    a = np.array([1, 1]) / np.sqrt(2); v = np.kron(np.kron(a, [1, 0]), [1, 0]).astype(complex); steps = []                        # control, helper, target
    for k, q, s in (('X', [1, 2], 1), ('Z', [0, 1], -1), ('X', [1], -1)): v, p = project(v, 3, k, q, s); v /= np.linalg.norm(v); steps.append(p); steps.append([round(float(x), 3) for x in v.real])
    bell = np.array([1, 0, 0, 1]) / np.sqrt(2); want = np.einsum('ab,h->ahb', bell.reshape(2, 2), np.array([1, -1]) / np.sqrt(2)).reshape(-1); fid = {}
    for x in (0, 1):
        for zz in (0, 1): w = op(v, 3, 'X', [2]) if x else v; w = op(w, 3, 'Z', [0]) if zz else w; fid['X' * x + 'Z' * zz or '1'] = float(abs(np.vdot(want, w)) ** 2)
    R['cnot'] = {'steps': steps, 'fidelity': fid}


def distil(p0=.01):
    lab = np.arange(1, 16); bits = [(lab >> b) & 1 for b in range(4)]; words = np.array([sum(c[b] * bits[b] for b in range(4)) % 2 for c in itertools.product((0, 1), repeat=4)]); words = np.vstack([words, 1 - words])
    idx = {tuple(w): i for i, w in enumerate(words)}; amp = np.conj(T8) ** words.sum(1) / np.sqrt(32); goal = np.r_[np.ones(16), np.full(16, T8)] / np.sqrt(32)
    E = ((np.arange(2 ** 15)[:, None] >> np.arange(15)) & 1).astype(np.int8); wt = E.sum(1); V = amp * (1 - 2. * ((E @ words.T.astype(np.int8)) & 1)); ok = np.ones(2 ** 15)
    for b in range(4): perm = [idx[tuple((w + bits[b]) % 2)] for w in words]; ok *= (np.real((V.conj() * V[:, perm]).sum(1)) > .5)
    bad = (1 - np.abs(V @ goal.conj()) ** 2 > .5)
    def once(p): q = p ** wt * (1 - p) ** (15. - wt) * ok; return float(q[bad].sum() / q.sum()), float(q.sum())
    p1, a1 = once(p0); p2, a2 = once(p1); R['distil'] = {'once': p1, 'twice': p2, 'accept': [a1, a2], 'cost': 15 / a1 * 15 / a2, 'wrong': [p1 * 5e10, p2 * 5e10]}


def machines():                                                                # C. Gidney, arXiv:2505.15917: qubits, seconds, round; M. Cain et al., arXiv:2603.28627
    M = {'transmons': (9.0e5, 119 * 3600, 1e-6), 'atoms': (1.02e5, 97 * 86400, 1e-3)}; o = {k: [q * s / 86400, s / r, q * s / r] for k, (q, s, r) in M.items()}; a, t = o['atoms'], o['transmons']
    R['machines'] = {**o, 'days': a[0] / t[0], 'rounds': t[2] / a[2], 'faster': 97 / 10}


def event(p=.05, g=1e-3, hit=20, T=4 * 10 ** 6):
    r = RNG(6); out = []
    for d in range(21, 46, 2):
        w = r.binomial(hit, .5, T) + r.binomial(d - hit, p, T); a = float((w > d / 2).mean()); w0 = r.binomial(d, p, T); out.append([d, a, float((w0 > d / 2).mean()) + g * a])
        if d == 37: mean, spread, hist = float(w.mean()), float(w.std()), np.bincount(w, minlength=26)[:26] / T
    R['event'] = {'curve': out, 'need': next(d for d, _, e in out if e < 1e-6), 'mean': mean, 'spread': spread, 'hist': hist.tolist()}


def rank(M):                                                                   # with 1 + 1 = 0
    rows = [int(''.join(map(str, r)), 2) for r in M]; k = 0
    while rows:
        a = rows.pop()
        if a: k += 1; low = a & -a; rows = [b ^ a if b & low else b for b in rows]
    return k
def codes(l=12, m=6):
    x, y = np.kron(np.roll(np.eye(l, dtype=int), 1, 1), np.eye(m, dtype=int)), np.kron(np.eye(l, dtype=int), np.roll(np.eye(m, dtype=int), 1, 1)); P = np.linalg.matrix_power
    A, B = (P(x, 3) + y + P(y, 2)) % 2, (P(y, 3) + x + P(x, 2)) % 2; HX, HZ = np.hstack([A, B]), np.hstack([B.T, A.T]); assert not ((HX @ HZ.T) % 2).any()
    S = squares(12, 12); mat = lambda k: np.array([[int(j in q) for j in range(144)] for kk, q in S if kk == k]); new = [len(HX) + len(HZ), 144 - rank(HX) - rank(HZ)]; board = [len(S), 144 - rank(mat('X')) - rank(mat('Z'))]
    R['codes'] = {'new': new, 'board': board, 'boards': new[1] * (144 + board[0]), 'one': 144 + new[0], 'ratio': new[1] * (144 + board[0]) / (144 + new[0])}


def race(tq=.03, tc=1e-7):
    def first(root, cpus):                                                     # smallest N with ceil(N^(1/root)) tq < N tc / cpus, by doubling and halving
        wins = lambda n: np.ceil(n ** (1 / root)) * tq < n * tc / cpus
        a, b = 1., 2.
        while not wins(b): a, b = b, 2 * b
        for _ in range(200): c = (a + b) / 2; a, b = (a, c) if wins(c) else (c, b)
        return float(np.ceil(b ** (1 / root)) * tq)
    R['race'] = {'root2': first(2, 1), 'root2million': first(2, 1e6), 'root4': first(4, 1), 'root4million': first(4, 1e6)}


def wave(p=11, n=6, r=5, seed=7):
    g = RNG(seed); m = p - 1; F = np.array([g.permutation(p)[:r] for _ in range(m)]); ok = np.zeros((m, p)); ok[np.arange(m)[:, None], F] = 1; N = p ** n; X = np.indices((p,) * n).reshape(n, -1); score = np.zeros(N, int)
    for i in range(m): score += ok[i][sum(X[j] * pow(i + 1, j, p) for j in range(n)) % p].astype(int)
    f = ok - r / p; f /= np.linalg.norm(f, axis=1)[:, None]; amp = np.zeros(N, complex); amp[0] = np.sqrt(.5)                    # half the weight on the constant state
    for i in range(m):                                                         # the waves of point i: one place for every y, so that "which wave" can be read off and erased
        for y in range(1, p): k = 0; [k := k * p + y * pow(i + 1, j, p) % p for j in range(n)]; assert amp[k] == 0; amp[k] = np.sqrt(.5 / m) * sum(f[i, v] * np.exp(2j * np.pi * v * y / p) for v in range(p)) / np.sqrt(p)
    P = np.abs(np.fft.fftn(amp.reshape((p,) * n), norm='ortho').reshape(-1)) ** 2; R['wave'] = {'random': float(score.mean()), 'score': float(P @ score), 'sum': float(P.sum()), 'hist': [np.bincount(score, minlength=m + 1).tolist(), np.bincount(score, P, m + 1).tolist()]}
    R['wave']['hist'][0] = (np.array(R['wave']['hist'][0]) / N).tolist()


def boxes(n=12, T=20000):
    g = RNG(10); N = 2 ** n; cat = np.zeros(N); cat[[0, -1]] = np.sqrt(.5); H = lambda v: [v := (np.stack([v.reshape(2 ** j, 2, -1)[:, 0] + v.reshape(2 ** j, 2, -1)[:, 1], v.reshape(2 ** j, 2, -1)[:, 0] - v.reshape(2 ** j, 2, -1)[:, 1]], 1) / np.sqrt(2)).reshape(-1) for j in range(n)][-1]
    par = 1 - 2 * (np.bitwise_count(np.arange(N)) & 1).astype(int); e0, e1 = np.eye(N)[0], np.eye(N)[-1]; draw = lambda v, k: g.choice(N, k, p=v ** 2 / (v ** 2).sum()); c = g.random(T) < .5
    zc = draw(cat, T); zm = np.where(c, 0, N - 1); xc = par[draw(H(cat), T)]; xm = np.where(c, par[draw(H(e0), T)], par[draw(H(e1), T)]); agree = lambda z: float(np.isin(z, (0, N - 1)).mean())
    R['boxes'] = {'agree': [agree(zc), agree(zm)], 'product': [float(xc.mean()), float(xm.mean())], 'fidelity': [float((cat @ cat) ** 2), float(.5 * (cat @ e0) ** 2 + .5 * (cat @ e1) ** 2)], 'draws': xm[:40].tolist()}


JOBS = (turn, readout, cnot, distil, machines, event, codes, race, wave, boxes)
def work(k): t = time.time(); JOBS[k](); return R, time.time() - t


if __name__ == '__main__':
    with Pool(4) as q:
        for k, (r, t) in enumerate(q.imap(work, range(len(JOBS)), 1)): R.update({JOBS[k].__name__: r[JOBS[k].__name__]}); print('%-9s %.1f s' % (JOBS[k].__name__, t), flush=True)
    A, B, C, D, M, V, K, G, W, X = (R[f.__name__] for f in JOBS); year = 365.25 * 86400
    R['table'] = {'turn': [[.0165, .132], [A['three'], A['six']]], 'readout': [[.04, .0012, .01], [B['one'], B['three'], B['worse']]], 'cnot': [[1, 0], [C['fidelity']['XZ'], C['fidelity']['1']]], 'distil': [[3.5e-5, 1.5e-12, 260], [D['once'], D['twice'], D['cost']]], 'machines': [[2.2, 450], [M['days'], M['rounds']]],
        'event': [[37], [V['need']]], 'codes': [[3444, 288], [K['boards'], K['one']]], 'race': [[2.5, 285, 2, 200], [G['root2'] / 3600, G['root2million'] / year, G['root4'], G['root4million']]], 'wave': [[6.17], [W['score']]], 'boxes': [[1, 0, .5], [X['product'][0], X['product'][1], X['fidelity'][1]]]}
    [print(k, v) for k, v in R['table'].items()]; json.dump(R, open(sys.argv[1], 'w'), default=int)
