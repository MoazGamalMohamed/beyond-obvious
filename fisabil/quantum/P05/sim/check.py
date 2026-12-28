"""check.py OUT.json : the ten answers of the fifth problem session, checked by programs that do not use the formulas of the solutions.
   1  extra_bit    all 16 boxes (secret of three bits, extra bit): the smallest number of uses for an ordinary computer by search over every strategy; the quantum circuit, amplitude after amplitude
   2  simon        a box of four bits with the secret 1111: circuit, random results, secret by trying all fifteen candidates
   3  birthday     a million rooms with 23 persons; a box of 40 bits, random inputs until two of them are partners; 49 random conditions
   4  start        the circuit of the Fourier transform, gate after gate, on (|1> + |5>) and (|3> + |7>)
   5  no_fit       the same circuit on |1> + |3> + |4> + |6>
   6  cut          50 qubits: the gates are counted one by one; the error is measured on random inputs
   7  digits       one counting qubit, the angle 3/8, digit after digit
   8  third        the angle 1/3 with two counting qubits; angles in the worst place with ten digits and 0 ... 6 more qubits
   9  photons      photons that are lost once in a hundred passes: the error for a fixed number of passes, from counted photons
  10  x_gate       the controlled NOT between two Hadamard gates, twice in succession
The last entry, table, holds our ten results beside these.
Everything is drawn with fixed seeds, so that a second run gives the same numbers."""
import functools, itertools, json, math, sys, time
import numpy as np

R = {}; t0 = time.time(); h = 2 ** -.5; H = h * np.array([[1, 1], [1, -1]]); X = np.array([[0, 1], [1, 0]]); par = lambda v: bin(v).count('1') & 1


def on(psi, U, k): return np.moveaxis(np.tensordot(U, psi, (1, k)), 0, k)


def phase(psi, a, b, turns):
    """the term with 1 in both qubits a and b turns by an angle, in turns"""
    out = psi.astype(complex); s = [slice(None)] * psi.ndim; s[a] = s[b] = 1; out[tuple(s)] *= np.exp(2j * math.pi * turns); return out


def fourier(vec, back=False):
    """the circuit of Lecture 15: Hadamard and controlled turns, then the qubits are read in the opposite order"""
    n = int(math.log2(len(vec))); s = np.array(vec, complex).reshape((2,) * n); g = -1 if back else 1
    for i in range(n):
        s = on(s, H, i)
        for j in range(i + 1, n): s = phase(s, i, j, g / 2 ** (j - i + 1))
    return s.transpose(range(n)[::-1]).ravel()


def extra_bit():
    box = [(s, b) for s in range(8) for b in (0, 1)]

    @functools.lru_cache(None)
    def least(c):                                                                                     # the fewest uses that always end with one candidate
        if len(c) == 1: return 0
        best = 99
        for x in range(8):
            p = [tuple(q for q in c if par(q[0] & x) ^ q[1] == v) for v in (0, 1)]
            if p[0] and p[1]: best = min(best, 1 + max(map(least, p)))
        return best
    ok = []
    for s, b in box:
        q = np.full((2, 2, 2), 8 ** -.5) * np.array([(-1) ** (par(s & x) ^ b) for x in range(8)]).reshape(2, 2, 2)
        for k in range(3): q = on(q, H, k)
        ok.append(float(q.ravel()[s] ** 2))
    R['extra_bit'] = {'ordinary': least(tuple(box)), 'quantum': 2, 'least_P': min(ok)}                 # quantum: the circuit once, then the input 000


def simon():
    rng = np.random.default_rng(2); s = 15; v = iter(rng.permutation(16)); f = {}
    for x in range(16):
        if x not in f: f[x] = f[x ^ s] = int(next(v))
    P = np.zeros(16)
    for y in set(f.values()):                                                                         # the second register is measured, or not: the shares are the same
        q = np.array([.25 * (f[x] == y) for x in range(16)]).reshape((2,) * 4)
        for k in range(4): q = on(q, H, k)
        P += q.ravel() ** 2
    r = rng.choice(16, 200000, p=P / P.sum()); fit = lambda L: [c for c in range(1, 16) if all(par(c & y) == 0 for y in L)]
    R['simon'] = {'results': sorted(set(map(int, r))), 'secret': fit([12, 6, 10, 3]), 'left': [len(fit([12, 6, 10, 3][:k])) + 1 for k in range(5)], 'four_enough': float(np.mean([len(fit([int(v) for v in q])) == 1 for q in r[:80000].reshape(-1, 4)]))}


def birthday():
    rng = np.random.default_rng(3); d = np.sort(rng.integers(0, 365, (10 ** 6, 23), dtype=np.int16), 1); same = float((np.diff(d) == 0).any(1).mean())
    n = 40; s = int(rng.integers(1, 1 << n)); k = 1234600; hit = 0; runs = 400
    for _ in range(runs): x = rng.integers(0, 1 << n, k); y = np.minimum(x, x ^ s); y = np.sort(y << 1 | (x != y)); hit += bool((np.diff(y)[y[:-1] & 1 == 0] == 1).any())     # partners: the same smaller number, once as itself and once as the larger one
    small = []
    for m in (12, 16, 20, 24, 28):                                                                    # inputs until the first pair of partners, middle value of 400 runs
        q = []
        for _ in range(400): x = rng.integers(0, 1 << m, int(6 * 2 ** (m / 2))); s1 = int(rng.integers(1, 1 << m)); y = np.minimum(x, x ^ s1); o = np.argsort(y, kind='stable'); w = np.flatnonzero((np.diff(y[o]) == 0) & (x[o][1:] != x[o][:-1])); q.append(int(o[w + 1].min()) + 1 if len(w) else len(x))
        small.append([m, float(np.median(q))])
    bad = np.zeros(1, int); N = 100000; W = rng.integers(0, 1 << 39, (N, 49), dtype=np.uint64); rank = np.zeros(N, int)
    for c in range(39):                                                                               # elimination, all the runs at the same time
        b = (W >> np.uint64(c)) & np.uint64(1); has = b.any(1); p = b.argmax(1); v = W[np.arange(N), p] * has; rank += has; W ^= b * v[:, None]
    R['birthday'] = {'same_day': same, 'pairs': 23 * 22 // 2, 'partners': hit / runs, 'inputs': k, 'small': small, 'fail49': float((rank < 39).mean())}


def start():
    out = {}
    for a, b in ((1, 5), (3, 7)): v = np.zeros(8); v[a] = v[b] = h; q = fourier(v); out[f'{a}{b}'] = {'P': (abs(q) ** 2).tolist(), 'turns': [float(np.angle(z) / 2 / math.pi % 1) if abs(z) > 1e-9 else None for z in q]}
    R['start'] = out


def no_fit(): v = np.zeros(8); v[[1, 3, 4, 6]] = .5; R['no_fit'] = {'P': (abs(fourier(v)) ** 2).tolist()}


def cut():
    n, m = 50, 15; L = [(i, j) for i in range(n) for j in range(i, n)]; keep = [(i, j) for i, j in L if j - i + 1 <= m]; rng = np.random.default_rng(6); e = []
    for mm in (m, 16): 
        for nn in (50, 100):
            x = rng.integers(0, 2, (4000, nn)); lost = np.zeros((4000, nn))                             # for a number x every qubit ends alone: (|0> + turn |1>)/sqrt2; the missing part of its turn
            for i in range(nn):
                for j in range(i + mm, nn): lost[:, i] += x[:, j] / 2 ** (j - i + 1)
            c = np.prod((1 + np.exp(2j * math.pi * lost)) / 2, 1); e.append([nn, mm, float(np.sqrt(np.maximum(0, 2 - 2 * c.real)).max())])
    R['cut'] = {'all': len(L), 'kept': len(keep), 'error': e, 'curve': [[k, sum(j - i + 1 <= k for i, j in L)] for k in range(1, 51)]}


def digits(phi=3 / 8, t=3):
    rng = np.random.default_rng(7); bad = 0; uses = 0; got = None
    for _ in range(2000):
        d = []; uses = 0
        for k in range(t - 1, -1, -1):
            q = np.array([h, h], complex)
            for _ in range(2 ** k): q[1] *= np.exp(2j * math.pi * phi); uses += 1
            q[1] *= np.exp(-2j * math.pi * sum(b / 2 ** (i + 2) for i, b in enumerate(d))); d.insert(0, int(rng.random() < abs((H @ q)[1]) ** 2))
        bad += d != [0, 1, 1]; got = d
    R['digits'] = {'digits': got, 'uses': uses, 'wrong': bad}


def third():
    ph = lambda phi, t: abs(fourier(np.exp(2j * math.pi * phi * np.arange(2 ** t)) / 2 ** (t / 2), True)) ** 2; rng = np.random.default_rng(8); r = []
    for p in range(7):
        t = 10 + p; worst = 0
        for phi in [(k + .5) / 2 ** t for k in (3, 700)] + [.3 + .5 / 2 ** t + u / 2 ** t for u in np.linspace(0, 1, 9)]: d = np.abs((np.arange(2 ** t) / 2 ** t - phi + .5) % 1 - .5); worst = max(worst, float(ph(phi, t)[d >= 2. ** -10].sum()))
        r.append([p, worst])
    R['third'] = {'P': ph(1 / 3, 2).tolist(), 'fail': r, 'enough': next(p for p, w in r if w < .01) + 10}


def photons():
    rng = np.random.default_rng(9); N = 10 ** 6; phi = .0004; out = []
    for n in (1, 2, 5, 10, 20, 50, 70, 100, 140, 200, 300, 500, 1000):
        k = 4000; left = rng.binomial(N // n, .99 ** n, k); one = rng.binomial(left, .5 * (1 + math.sin(n * phi))); est = np.arcsin(np.clip(2 * one / np.maximum(1, left) - 1, -1, 1)) / n; out.append([n, float(np.sqrt(np.mean((est - phi) ** 2)))])
    a = rng.random((200000, 32)); R['photons'] = {'curve': out, 'best': min(out, key=lambda q: q[1])[0], 'left32': float((a > .01).all(1).mean()), 'left1024': .99 ** 1024, 'single': out[0][1]}


def x_gate():
    rng = np.random.default_rng(10); n = 100000; first = []; again = 0; dirs = {0: [], 1: []}

    def round_(two): q = np.zeros((2, 2)); q[0] = two; q = on(q, H, 0); q[1] = q[1] @ X; q = on(q, H, 0); p = float((q[1] ** 2).sum()); return q, p
    q, p = round_(np.array([1., 0])); r = rng.random(n) < p
    for v in (0, 1): w = q[v] / np.linalg.norm(q[v]); dirs[v] = w.tolist(); p2 = round_(w)[1]; m = int((r == v).sum()); again += int(((rng.random(m) < p2) == v).sum())
    R['x_gate'] = {'one': float(r.mean()), 'after0': dirs[0], 'after1': dirs[1], 'same_again': again / n}


for f in (extra_bit, simon, birthday, start, no_fit, cut, digits, third, photons, x_gate): f(); print('%-10s %5.1f s' % (f.__name__, time.time() - t0), str({k: v for k, v in list(R.values())[-1].items() if k != 'curve'})[:700], flush=True)
R['f'] = ''.join(map(str, np.random.default_rng(12).permutation([0, 1] * 512)))                                              # a random balanced function of ten bits, only for the drawings of Lecture 13
R['table'] = {'extra_bit': [[4, 2], [R['extra_bit']['ordinary'], R['extra_bit']['quantum']]], 'simon': [15, R['simon']['secret'][0]], 'birthday': [.507, R['birthday']['same_day']], 'start': [.25, R['start']['37']['P'][2]], 'no_fit': [(1 + (1 + 2 ** .5) ** 2) / 32, R['no_fit']['P'][3]], 'cut': [50 * 15 - 15 * 14 // 2, R['cut']['kept']],
              'digits': [[0, 1, 1], R['digits']['digits']], 'third': [15, R['third']['enough']], 'photons': [1 / math.log(1 / .99), R['photons']['best']], 'x_gate': [[.5, 1], [R['x_gate']['one'], R['x_gate']['same_again']]]}   # our result, then what the computer found
print(json.dumps(R['table'], default=float)); json.dump(R, open(sys.argv[1], 'w'), default=float)
