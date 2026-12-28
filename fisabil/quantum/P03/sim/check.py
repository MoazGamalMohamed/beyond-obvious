"""check.py OUT.json : the ten answers of the third problem session, checked by programs that do not use the formulas of the solutions.
   1  copier         H on the first, CNOT, H on both, for the inputs +, -, 0 and 1: every outcome drawn by lot; is each output the state that went in?
   2  wrong pair     teleportation with the pair (|01> - |10>)/sqrt2: which correction brings an unknown state back, for each outcome of the Bell measurement? All four corrections are tried
   3  noise          pairs that are perfect in a share V of the runs and random otherwise: a Bell measurement counts how often the pair is right, then random states are teleported through such pairs
   4  network        six parts of 100 km, each photon arrives with probability 0.01; a part that has succeeded waits in a memory. How many rounds?
   5  one key twice  two pictures with the same key: the sum of the two encrypted pictures against the sum of the pictures
   6  two directions sender and receiver choose z nine times out of ten, the eavesdropper always measures in z, photon after photon
   7  length         patterns of errors are counted one by one (logarithm of the number of patterns); a sample of 10 000 bits is drawn again and again
   8  exchange       CNOT, Toffoli, CNOT on every one of the 8 inputs, and on a superposition
   9  comparison     the gate of problem 8 with a control qubit in |+>, every outcome drawn by lot, for two states with a chosen angle between them
  10  long computation  126 gates, each fails with probability 0.021; 100 qubits that each carry a weak trace of the path
Everything is drawn with fixed seeds, so that a second run gives the same numbers."""
import itertools, json, math, sys, time
import numpy as np

R = {}; t0 = time.time(); h = 2 ** -.5; Id = np.eye(2); X = np.array([[0, 1], [1, 0]]); Z = np.diag([1, -1]); H = h * np.array([[1, 1], [1, -1]])


def on(psi, U, k): return np.moveaxis(np.tensordot(U, psi, (1, k)), 0, k)


def flip(psi, controls, target):
    """NOT on the target where every control is 1"""
    out = psi.copy(); s = [slice(None)] * psi.ndim
    for c in controls: s[c] = 1
    a = target - sum(c < target for c in controls); out[tuple(s)] = np.flip(psi[tuple(s)], a); return out


def draw(psi, n, rng): p = np.abs(psi.ravel()) ** 2; i = rng.choice(p.size, n, p=p / p.sum()); return np.stack(np.unravel_index(i, psi.shape), 1)


def product(*v):
    out = np.array(1. + 0j)
    for x in v: out = np.multiply.outer(out, x)
    return out


def state(rng): v = rng.normal(size=2) + 1j * rng.normal(size=2); return v / np.linalg.norm(v)


def copier():
    rng = np.random.default_rng(1); zero = np.array([1., 0]); r = {}
    for name, v, back in (('plus', h * np.array([1, 1]), H), ('minus', h * np.array([1, -1]), Z @ X @ H @ Id), ('zero', zero, Id), ('one', np.array([0., 1]), X)):
        s = product(v, zero); s = on(s, H, 0); s = flip(s, [0], 1); s = on(on(s, H, 0), H, 1)
        if name == 'zero': r['table'] = np.round(s.real, 6).tolist()
        U = np.array([v, [-v[1], v[0]]]); o = draw(on(on(s, U, 0), U, 1), 100000, rng); r[name] = [float(np.mean(o[:, 0] == 0)), float(np.mean(o[:, 1] == 0))]         # share of runs in which each output is found in the state that went in
    R['copier'] = r


def wrong_pair():
    rng = np.random.default_rng(2); pair = h * np.array([[0, 1], [-1, 0]]); fix = {'I': Id, 'X': X, 'Z': Z, 'XZ': Z @ X}; out = {}; P = {}
    for a, b in itertools.product((0, 1), repeat=2):
        worst = {k: 1. for k in fix}; p = []
        for _ in range(200):
            v = state(rng); s = np.multiply.outer(v, pair); s = flip(s, [0], 1); s = on(s, H, 0); q = s[a, b]; p.append(np.linalg.norm(q) ** 2); q = q / np.linalg.norm(q)
            for k, U in fix.items(): worst[k] = min(worst[k], float(abs(np.vdot(v, U @ q)) ** 2))
        out[f'{a}{b}'] = [k for k in fix if worst[k] > 1 - 1e-9]; P[f'{a}{b}'] = float(np.mean(p))
    R['wrong_pair'] = {'fix': out, 'P': P}


def teleport(V, n, rng):
    """average share of runs in which the teleported qubit is found in the unknown state; the pair is perfect with probability V, otherwise two random bits"""
    good = 0
    for _ in range(n):
        v = state(rng)
        if rng.random() < V: s = np.multiply.outer(v, h * np.eye(2))
        else: k = np.zeros((2, 2)); k[rng.integers(2), rng.integers(2)] = 1; s = np.multiply.outer(v, k)
        s = on(flip(s, [0], 1), H, 0); p = (np.abs(s) ** 2).sum(2).ravel(); i = rng.choice(4, p=p / p.sum()); a, b = divmod(i, 2); q = s[a, b] / np.linalg.norm(s[a, b])
        if b: q = X @ q
        if a: q = Z @ q
        good += rng.random() < abs(np.vdot(v, q)) ** 2
    return good / n


def noise():
    rng = np.random.default_rng(3); r = {'V': [], 'F': [], 'pair': []}
    for V in (0, .2, 1 / 3, .5, 2 / 3, .8267, 1):
        n = 40000; k = rng.random(n) < V; s = on(flip(h * np.eye(2), [0], 1), H, 0); good = int(np.sum(draw(s, int(k.sum()), rng).sum(1) == 0)); m = n - int(k.sum())
        for i, j in itertools.product((0, 1), repeat=2): e = np.zeros((2, 2)); e[i, j] = 1; good += int(np.sum(draw(on(flip(e, [0], 1), H, 0), m // 4, rng).sum(1) == 0))
        r['V'].append(V); r['pair'].append(good / (int(k.sum()) + 4 * (m // 4))); r['F'].append(teleport(V, 20000, rng))
    R['noise'] = r


def network():
    rng = np.random.default_rng(4); r = {'parts': [], 'rounds': [], 'direct': 10 ** (-.02 * 600)}; g = lambda m, n, p=.01: rng.geometric(p, (n, m)).max(1)
    for m in range(1, 11): r['parts'].append(m); r['rounds'].append(float(g(m, 100000).mean()))
    r['order'] = np.sort(rng.geometric(.01, (100000, 6)), 1).mean(0).tolist(); q = rng.random((400000, 3)) < .1; r['no_memory'] = float(1 / np.mean(q.all(1)))      # a small case without memory: three parts, probability 0.1, all in the same round
    R['network'] = r


def pictures():
    """two pictures of 24 x 24 squares: a satellite and a key"""
    n = 24; y, x = np.mgrid[:n, :n]; a = ((abs(x - 11.5) < 3) & (abs(y - 11.5) < 4)) | ((abs(y - 11.5) < 2.6) & (abs(x - 11.5) > 4) & (abs(x - 11.5) < 11)) | ((abs(x - 11.5) < 1) & (y > 3) & (y < 8)); d = np.hypot(x - 6.5, y - 11.5)
    b = ((d < 5.6) & (d > 2.6)) | ((abs(y - 11.5) < 1.1) & (x > 11) & (x < 23)) | ((y > 11) & (y < 17) & ((x == 17) | (x == 18) | (x == 21) | (x == 22))); return a.astype(int), b.astype(int)


def twice():
    rng = np.random.default_rng(5); a, b = pictures(); k = rng.integers(0, 2, a.shape); c, d = a ^ k, b ^ k; R['twice'] = {'a': a.tolist(), 'b': b.tolist(), 'k': k.tolist(), 'c': c.tolist(), 'd': d.tolist(), 'wrong': int(np.sum((c ^ d) != (a ^ b))), 'ones': [float(c.mean()), float(d.mean())]}


def directions():
    rng = np.random.default_rng(6); n = 10 ** 7; bit = rng.integers(0, 2, n); A, B = rng.random(n) >= .9, rng.random(n) >= .9                                  # False = z, True = x
    e = np.where(A, rng.integers(0, 2, n), bit)                                                                                                            # she measures in z: right if the photon was prepared in z, drawn by lot if in x
    b = np.where(B, rng.integers(0, 2, n), e); keep = A == B; bad = bit != b; z, x = keep & ~A, keep & A                                                      # her new photon has a sure outcome only in z
    R['directions'] = {'kept': float(keep.mean()), 'Q': float(bad[keep].mean()), 'Qz': float(bad[z].mean()), 'Qx': float(bad[x].mean()), 'she_z': float((e == bit)[z].mean()), 'share_x': float(x.sum() / keep.sum())}


def length():
    rng = np.random.default_rng(7); N = 10 ** 6; count = lambda q: (math.lgamma(N + 1) - math.lgamma(N * q + 1) - math.lgamma(N * (1 - q) + 1)) / math.log(2) / N; s = rng.binomial(1, .05, (2000, 10000)).mean(1); r = {'h05': count(.05), 'spread': float(s.std()), 'curve': []}
    r['h06'] = count(.06); r['key'] = 1 - 2 * r['h05']; r['key_safe'] = 1 - 2 * r['h06']
    for q in np.arange(0, .1201, .01): r['curve'].append([float(q), 1 - 2 * count(float(q))])
    R['length'] = r


def fredkin(s, a, b, c): return flip(flip(flip(s, [c], b), [a, b], c), [c], b)


def exchange():
    rng = np.random.default_rng(8); ok = 0
    for i in itertools.product((0, 1), repeat=3): e = np.zeros((2, 2, 2)); e[i] = 1; j = tuple(int(v[0]) for v in np.nonzero(fredkin(e, 0, 1, 2))); ok += j == ((1, i[2], i[1]) if i[0] else i)
    u, v = state(rng), state(rng); s = fredkin(product(h * np.array([1, 1]), u, v), 0, 1, 2); R['exchange'] = {'right': ok, 'superposition': float(np.max(np.abs(s - h * (product([1, 0], u, v) + product([0, 1], v, u)))))}


def comparison():
    rng = np.random.default_rng(9); r = {'angle': [], 'overlap2': [], 'P1': []}; n = 100000
    for d in list(range(0, 181, 15)) + [2 * math.degrees(math.acos(.8 ** .5))]:
        a = math.radians(d) / 2; u, v = np.array([1., 0]), np.array([math.cos(a), math.sin(a)]); W = np.linalg.qr(rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2)))[0]; u, v = W @ u, W @ v          # the same turn for both: nothing depends on where they are
        s = on(fredkin(product(h * np.array([1, 1]), u, v), 0, 1, 2), H, 0); r['angle'].append(d); r['overlap2'].append(math.cos(a) ** 2); r['P1'].append(float(draw(s, n, rng)[:, 0].mean()))
    g = rng.geometric(r['P1'][-1], 10 ** 6); r['hidden20'] = float(np.mean(g > 20)); r['hidden66'] = float(np.mean(g > 66)); R['comparison'] = r


def long_run():
    rng = np.random.default_rng(10); n = 10 ** 6; ok = lambda e, m: float(np.mean(rng.binomial(m, e, n) == 0)); r = {'ok126': ok(.021, 126), 'ok10': ok(.021, 10), 'ok_better': ok(8.4e-4, 126), 'curve': [[m, ok(.021, m)] for m in (1, 10, 22, 46, 70, 94, 126, 190, 254)], 'V': []}
    # the visibility of one qubit that leaves a trace of 0.1 rad on each of m others; path after path (|0> leaves them, |1> turns them), one trace after the other is counted out
    for m in (0, 10, 20, 40, 60, 80, 100, 150, 200):
        rho = np.array([[.5, .5], [.5, .5]])
        for _ in range(m):
            q = np.zeros((2, 2, 2, 2)); g = [np.array([1., 0]), np.array([math.cos(.1), math.sin(.1)])]
            for i, j in itertools.product((0, 1), repeat=2): q[i, :, j, :] = rho[i, j] * np.outer(g[i], g[j])
            rho = np.einsum('iaja->ij', q)
        t = (H @ rho @ H); r['V'].append([m, float(t[0, 0] - t[1, 1])])
    R['long_run'] = r


for f in (copier, wrong_pair, noise, network, twice, directions, length, exchange, comparison, long_run): f(); print('%-11s %5.1f s' % (f.__name__, time.time() - t0), str({k: v for k, v in list(R.values())[-1].items() if k not in 'abcdk'})[:420], flush=True)
R['table'] = {'copier': [.5, R['copier']['zero'][0]], 'corrections': [4, sum(v == [w] for v, w in zip(R['wrong_pair']['fix'].values(), ('XZ', 'Z', 'X', 'I')))], 'noise': [(1 + R['noise']['V'][5]) / 2, R['noise']['F'][5]], 'network': [sum(100 / k for k in range(1, 7)), R['network']['rounds'][5]], 'pictures': [0, R['twice']['wrong']],
              'directions': [[.82, .01 * .5 / .82], [R['directions']['kept'], R['directions']['Q']]], 'spread': [(.05 * .95 / 1e4) ** .5, R['length']['spread']], 'exchange': [8, R['exchange']['right']], 'comparison': [.1, R['comparison']['P1'][-1]], 'long_run': [.979 ** 126, R['long_run']['ok126']]}   # our result, then what the computer found
json.dump(R, open(sys.argv[1], 'w'), default=float); print(json.dumps(R['table'], default=float))
