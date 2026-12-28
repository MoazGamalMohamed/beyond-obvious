"""check.py OUT.json : the ten answers of the fourth problem session, checked by programs that do not use the formulas of the solutions.
   1  gates          40 random rotations round z were written with H, S and T by the program pygridsynth (rotations.json); here every word is multiplied out with 40 digits, its error is measured and its T gates are counted
   2  controlled S   the five gates are applied to each of the four basis states
   3  magic states   preparations that fail 86 times in 100, tried again and again; batches of 10 and of 46
   4  mixture        qubits are drawn by lot, 3/4 in |0> and 1/4 in |+>, and measured in every direction of the x-z plane
   5  four matrices  hermitian? any negative eigenvalue? pure?
   6  lost qubit     (|000> + |111>)/sqrt2, all three measured, the third one ignored; then sorted by the third one
   7  collisions     one particle after the other turns a little, by an angle that depends on the qubit, and is counted out
   8  imprecise |->  Deutsch's circuit with a balanced function, the second qubit prepared 10 degrees beside |->
   9  two bits       the circuit of Deutsch and Jozsa, amplitude after amplitude
  10  looks          a balanced function of 30 bits, 21 random inputs, a hundred million times
The last entry, table, holds our ten results beside these.
Everything is drawn with fixed seeds, so that a second run gives the same numbers."""
import itertools, json, math, os, sys, time
import numpy as np, mpmath as mp

R = {}; t0 = time.time(); h = 2 ** -.5; Id = np.eye(2); X = np.array([[0, 1], [1, 0]]); Z = np.diag([1, -1]); H = h * np.array([[1, 1], [1, -1]])


def on(psi, U, k): return np.moveaxis(np.tensordot(U, psi, (1, k)), 0, k)


def flip(psi, c, t):
    """controlled NOT"""
    out = psi.copy(); s = [slice(None)] * psi.ndim; s[c] = 1; out[tuple(s)] = np.flip(psi[tuple(s)], t - (c < t)); return out


def draw(psi, n, rng): p = np.abs(psi.ravel()) ** 2; i = rng.choice(p.size, n, p=p / p.sum()); return np.stack(np.unravel_index(i, psi.shape), 1)


def gates():
    mp.mp.dps = 40; s = mp.sqrt(2); w = mp.expjpi(mp.mpf(1) / 4); G = {'H': mp.matrix([[1 / s, 1 / s], [1 / s, -1 / s]]), 'T': mp.matrix([[1, 0], [0, w]]), 'S': mp.matrix([[1, 0], [0, 1j]]), 'X': mp.matrix([[0, 1], [1, 0]]), 'W': w * mp.eye(2), 'I': mp.eye(2)}; n, e = [], []
    for th, word in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rotations.json')))['words']:
        U = mp.eye(2); a = mp.mpf(str(th)) / 2
        for g in word: U = U * G[g]
        D = U * mp.matrix([[mp.expj(a), 0], [0, mp.expj(-a)]]); c = abs(D[0, 0] + D[1, 1]) / 2; e.append(float(mp.sqrt(2 * (1 - c)))); n.append(word.count('T'))      # distance of the two turns, without the common phase
    rng = np.random.default_rng(1); k = []; x = 2 * math.acos(math.cos(math.pi / 8) ** 2)                                                  # repetition only: how many times must the turn of H T be repeated to come 0.0001 near a random angle?
    for t in rng.uniform(0, 2 * math.pi, 200): d = np.abs((np.arange(1, 200001) * x - t + math.pi) % (2 * math.pi) - math.pi) / 2; k.append(int(np.argmax(d < 1e-4)) + 1)
    R['gates'] = {'T': n, 'mean': float(np.mean(n)), 'largest_error': max(e), 'repeat_times_error': float(np.mean(k)) * 1e-4}


def controlled_s():
    t = np.exp(1j * math.pi / 4); T, Ti = np.diag([1, t]), np.diag([1, 1 / t]); out = {}
    for a, b in itertools.product((0, 1), repeat=2): s = np.zeros((2, 2), complex); s[a, b] = 1; s = on(on(s, T, 0), T, 1); s = flip(s, 0, 1); s = on(s, Ti, 1); s = flip(s, 0, 1); out[f'{a}{b}'] = [float(np.degrees(np.angle(s[a, b]))), float(abs(s[a, b]))]
    R['controlled_s'] = out


def magic():
    rng = np.random.default_rng(3); n = 20000; tries = rng.geometric(.14, (n, 80)).sum(1); f = lambda m: float(np.mean((rng.random((10 ** 6, m)) >= .14).all(1))) if m < 20 else float(np.mean(rng.binomial(m, .14, 10 ** 7) == 0))
    R['magic'] = {'tries': float(tries.mean()), 'spread': float(tries.std()), 'fail10': f(10), 'fail46': f(46), 'all80': float(np.mean((rng.binomial(46, .14, (n * 5, 80)) > 0).all(1))), 'some': tries[:400].tolist()}


def mixture():
    rng = np.random.default_rng(4); n = 200000; r = []
    for d in range(0, 181, 5):
        a = math.radians(d) / 2; m = np.array([math.cos(a), math.sin(a)]); p = [abs(m @ np.array([1, 0])) ** 2, abs(m @ np.array([h, h])) ** 2]; plus = rng.random(n) < .25; r.append([d, float(np.mean(rng.random(n) < np.where(plus, p[1], p[0])))])
    b = max(r, key=lambda v: v[1]); R['mixture'] = {'curve': r, 'best': b, 'z': r[0][1]}


def matrices():
    L = [.5 * np.array([[1, -1j], [1j, 1]]), .5 * np.array([[1, 1j], [1j, 1]]), np.array([[.6, .5], [.5, .4]]), np.array([[.6, .2], [.2, .4]])]; r = []
    for m in L: herm = bool(np.allclose(m, m.conj().T)); e = np.linalg.eigvals(m); ok = herm and e.real.min() > -1e-12; r.append({'hermitian': herm, 'smallest': float(e.real.min()), 'state': ok, 'pure': bool(ok and abs(np.trace(m @ m) - 1) < 1e-9)})
    R['matrices'] = r


def lost():
    rng = np.random.default_rng(6); n = 200000; g = np.zeros((2, 2, 2)); g[0, 0, 0] = g[1, 1, 1] = h; b = h * np.eye(2); sg = lambda q: 1 - 2 * q
    z = sg(draw(g, n, rng)); q = g
    for k in range(3): q = on(q, H, k)
    x = sg(draw(q, n, rng)); v = b
    for k in range(2): v = on(v, H, k)
    y = sg(draw(v, n, rng)); R['lost'] = {'zz': float((z[:, 0] * z[:, 1]).mean()), 'xx': float((x[:, 0] * x[:, 1]).mean()), 'bell_zz': float((lambda u: (u[:, 0] * u[:, 1]).mean())(sg(draw(b, n, rng)))), 'bell_xx': float((y[:, 0] * y[:, 1]).mean()), 'xx_if_plus': float((x[:, 0] * x[:, 1])[x[:, 2] > 0].mean()), 'xx_if_minus': float((x[:, 0] * x[:, 1])[x[:, 2] < 0].mean())}


def collisions():
    rho = np.full((2, 2), .5); a = math.acos(.99); r = [[0, 1.]]                         # a particle that begins in |0> stays, or turns by the angle a: the two states have the product 0.99
    for n in range(1, 301):
        q = np.zeros((2, 2, 2, 2)); g = [np.array([1., 0]), np.array([math.cos(a), math.sin(a)])]
        for i, j in itertools.product((0, 1), repeat=2): q[i, :, j, :] = rho[i, j] * np.outer(g[i], g[j])
        rho = np.einsum('iaja->ij', q); r.append([n, float(2 * rho[0, 1])])
        if n == 100: pur = float(np.trace(rho @ rho))
    R['collisions'] = {'curve': r, 'first_below': next(n for n, c in r if c < math.exp(-1)), 'at100': r[100][1], 'purity100': pur}


def imprecise():
    rng = np.random.default_rng(8); r = []
    for d in (0, 5, 10, 20, 30, 45, 60, 90):
        a = math.radians(-90 + d) / 2; two = np.array([math.cos(a), math.sin(a)]); res = []                                    # minus lies at -90 degrees in the x-z plane, |0> at 0 degrees
        for f in ('x', '1'):
            s = np.multiply.outer(np.array([h, h]), two); s = flip(s, 0, 1) if f == 'x' else on(s, X, 1); s = on(s, H, 0); res.append(float(np.mean(draw(s, 4 * 10 ** 6, rng)[:, 0] == 0)))
        r.append([d, *res])
    R['imprecise'] = r


def two_bits():
    out = {}
    for name, f in (('sum', lambda a, b: a ^ b), ('product', lambda a, b: a & b)):
        s = np.zeros((2, 2, 2)); s[0, 0] = [h, -h]; s = on(on(s, H, 0), H, 1); q = s.copy()
        for a, b in itertools.product((0, 1), repeat=2): q[a, b] = s[a, b][::-1] if f(a, b) else s[a, b]
        q = on(on(q, H, 0), H, 1); out[name] = {f'{a}{b}': float(np.sum(q[a, b] ** 2)) for a, b in itertools.product((0, 1), repeat=2)}
    R['two_bits'] = out


def looks():
    rng = np.random.default_rng(10); bad = 0; n = 10 ** 8; part = 10 ** 6; f = lambda x: (x ^ x >> 7 ^ x >> 19) & 1                            # balanced on 30 bits, because the lowest bit enters alone
    left = n
    for _ in range(n // part):                                                                                                  # only the runs whose values are still equal go on
        v = f(rng.integers(0, 1 << 30, part)); k = 1
        while len(v) and k < 21: u = f(rng.integers(0, 1 << 30, len(v))); v = v[u == v]; k += 1
        bad += len(v)
    R['looks'] = {'runs': n, 'wrong': bad, 'share': bad / n, 'certain': 2 ** 29 + 1, 'minutes': (2 ** 29 + 1) / 1e6 / 60}


for f in (gates, controlled_s, magic, mixture, matrices, lost, collisions, imprecise, two_bits, looks): f(); print('%-12s %5.1f s' % (f.__name__, time.time() - t0), str({k: v for k, v in list(R.values())[-1].items() if k not in ('T', 'some', 'curve')} if isinstance(list(R.values())[-1], dict) else list(R.values())[-1])[:520], flush=True)
R['f'] = ''.join(map(str, np.random.default_rng(12).permutation([0, 1] * 512)))                                              # a random balanced function of ten bits, only for the drawings
R['table'] = {'gates': [70, R['gates']['mean']], 'controlled_s': [90, R['controlled_s']['11'][0]], 'magic': [80 / .14, R['magic']['tries']], 'mixture': [.5 + math.hypot(1, 3) / 8, R['mixture']['best'][1]], 'matrices': [[1, 4], [i + 1 for i, m in enumerate(R['matrices']) if m['state']]], 'lost': [0, R['lost']['xx']], 'collisions': [.99 ** 100, R['collisions']['at100']],
              'imprecise': [500 * (1 - math.cos(math.radians(10))), 1000 * R['imprecise'][2][1]], 'two_bits': [[1, .25], [R['two_bits']['sum']['11'], R['two_bits']['product']['11']]], 'looks': [2 ** -20, R['looks']['share']]}   # our result, then what the computer found
print(json.dumps(R['table'], default=float)); json.dump(R, open(sys.argv[1], 'w'), default=float)
