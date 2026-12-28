"""check.py OUT.json : the ten answers of the second problem session, checked by programs that do not use the formulas of the solutions.
   1  one sign       pairs in the state with one minus sign, measured one after the other, every outcome drawn by lot; the second qubit once in z and once in x
   2  witness        a pair (sqrt3/2, 0, 0, 1/2): correlation in z and in x, and the length of the Bloch vector from three settings, all counted
   3  third setting  pairs that are one of the four Bell states, drawn by lot, with the correlations 0.3, -0.4, 0.6; a Bell measurement counts how often the pair is the wanted one
   4  coincidences   two detectors that click at random times, 39 500 times a second, for 30 s: how many clicks fall together by chance? Then the visibility with real pairs added
   5  gate           Schrödinger's equation of two electron spins in the oscillating field itself, with J = 1 MHz (no rotating frame, no Rabi formula): a slow pulse and a fast one
   6  kick back      CNOT on |+>|->, both measured in x
   7  eraser         three qubits, every outcome drawn by lot, the list of the pair sorted by the outcome of the third
   8  straight line  pairs that carry one direction, drawn by lot; every outcome is the sign of a component
   9  trials         the game with S = 2.0747 played 54 000 times, again and again; S when the directions of one station are turned by 25 degrees
  10  three stations all 64 triples of cards; how often does the best one win 49 games in a row?
Everything is drawn with fixed seeds, so that a second run gives the same numbers."""
import itertools, json, sys, time
import numpy as np

R = {}; t0 = time.time(); h = 2 ** -.5
UP = {'z': np.eye(2), 'x': np.array([[h, h], [h, -h]]), 'y': np.array([[h, -1j * h], [h, 1j * h]])}      # rows: the state of the outcome 0 and of the outcome 1, as a bra
turn = lambda deg: (lambda a: np.array([[np.cos(a), np.sin(a)], [-np.sin(a), np.cos(a)]]))(np.radians(deg) / 2)   # a direction in the plane zx, deg from z


def measure(psi, settings, n, rng):
    """n systems in the state psi (one axis for each qubit); each qubit is measured in its setting (a 2 x 2 matrix); outcomes 0 or 1, one column for each qubit"""
    for k, U in enumerate(settings): psi = np.moveaxis(np.tensordot(U, psi, (1, k)), 0, k)
    p = np.abs(psi.ravel()) ** 2; i = rng.choice(p.size, n, p=p / p.sum()); return np.stack(np.unravel_index(i, psi.shape), 1)


same = lambda o: float(np.mean(o[:, 0] == o[:, 1])); corr = lambda o: 2 * same(o) - 1; mean = lambda c: float(1 - 2 * np.mean(c))


def one_sign():
    rng = np.random.default_rng(1); s = np.array([[.5, .5], [.5, -.5]]); n = 400000; r = [mean(measure(s, [UP[a], UP['z']], n, rng)[:, 0]) for a in 'xyz']
    R['one_sign'] = {'zz': same(measure(s, [UP['z'], UP['z']], n, rng)), 'zx': same(measure(s, [UP['z'], UP['x']], n, rng)), 'C': float(np.sqrt(1 - np.dot(r, r)))}


def witness():
    rng = np.random.default_rng(2); s = np.diag([3 ** .5 / 2, .5]); n = 400000; r = [mean(measure(s, [UP[a], UP['z']], n, rng)[:, 0]) for a in 'xyz']; L = float(np.linalg.norm(r))
    R['witness'] = {'Ez': corr(measure(s, [UP['z']] * 2, n, rng)), 'Ex': corr(measure(s, [UP['x']] * 2, n, rng)), 'r': L, 'C': float(np.sqrt(1 - L * L)), 'curve': []}
    for d in range(0, 91, 6): a = np.radians(d) / 2; q = np.diag([np.cos(a), np.sin(a)]); R['witness']['curve'].append([float(np.sin(np.radians(d))), corr(measure(q, [UP['z']] * 2, 20000, rng)) + corr(measure(q, [UP['x']] * 2, 20000, rng))])


BELL = [np.array(m, float) * h for m in ([[1, 0], [0, 1]], [[1, 0], [0, -1]], [[0, 1], [1, 0]], [[0, 1], [-1, 0]])]


def third():
    rng = np.random.default_rng(3); n = 400000; w = (.575, .225, .075, .125); kind = rng.choice(4, n, p=w); out = {}        # shares of the four Bell states that give the three correlations
    for a in 'xyz': out['E' + a] = float(sum(np.sum(1 - 2 * (lambda o: o[:, 0] ^ o[:, 1])(measure(BELL[k], [UP[a], UP[a]], int(np.sum(kind == k)), rng))) for k in range(4)) / n)
    # Bell measurement: CNOT, H on the first, both in z; the wanted pair gives 0 0
    hit = 0
    for k in range(4): s = BELL[k].copy(); s[1] = s[1, ::-1].copy(); hit += int(np.sum(measure(s, [UP['x'], UP['z']], int(np.sum(kind == k)), rng).sum(1) == 0))
    out['F'] = hit / n; R['third'] = out


def chance():
    rng = np.random.default_rng(4); T, rate, win, out = 30., 39500., .55e-9, []                                                          # seconds, clicks a second, window of time in which two clicks count as a pair
    for _ in range(200):
        a = np.sort(rng.random(rng.poisson(rate * T)) * T); b = np.sort(rng.random(rng.poisson(rate * T)) * T); out.append(int(np.sum(np.searchsorted(b, a + win / 2) - np.searchsorted(b, a - win / 2))))
    A = float(np.mean(out)); f = np.linspace(0, 2 * np.pi, 13)[:-1]; vis = {}; keep = {}
    for name, N in (('all', 215.), ('half', 107.5)):                                                                     # average number of real pairs for one setting of the phase; the fringe of the real pairs has the visibility 0.955
        y = np.array([[np.sum(rng.random(rng.poisson(2 * N)) < .5 * (1 + .955 * np.cos(x))) + out[rng.integers(200)] for x in f] for _ in range(400)]).mean(0); c = 2 * abs(np.mean(y * np.exp(1j * f))); vis[name] = float(c / y.mean()); keep[name] = y.tolist()
    R['chance'] = {'A': A, 'spread': float(np.std(out)), 'V': vis, 'phase': f.tolist(), 'fringe': keep}


def gate():
    F1, F2, J, S = 18300., 18500., 1., 24; s0 = np.eye(2); sx, sy, sz = np.array([[0, 1], [1, 0]]) / 2, np.array([[0, 1j], [-1j, 0]]) / 2, np.array([[-1, 0], [0, 1]]) / 2; one, two = (lambda a: np.kron(a, s0)), (lambda a: np.kron(s0, a))
    E, W = np.linalg.eigh(F1 * one(sz) + F2 * two(sz) + J * (sum(one(a) @ two(a) for a in (sx, sy, sz)) - np.eye(4) / 4)); o = np.argsort([int(np.argmax(abs(W[:, k]))) for k in range(4)]); E, W = E[o], W[:, o]; f = E[3] - E[2]

    def drive(rabi, time, keep=0):
        n = int(round(time * S * F2)); dt = time / n; free = (W * np.exp(-2j * np.pi * E * dt)) @ W.conj().T; half = (W * np.exp(-1j * np.pi * E * dt)) @ W.conj().T; q = half @ W[:, [0, 2]].astype(complex); film = [[0., 0., 0.]]; every = max(1, n // keep) if keep else n + 1
        P = lambda q: (lambda a: [float(abs(a[1, 0]) ** 2), float(abs(a[3, 1]) ** 2)])(W.conj().T @ half.conj().T @ q)       # the second has turned: first 0, first 1
        a = 2 * np.pi * rabi * np.cos(2 * np.pi * f * (np.arange(n) + .5) * dt) * dt; C, D = np.cos(a), -1j * np.sin(a); X1, X2 = 2 * one(sx), 2 * two(sx); X12 = X1 @ X2; I4 = np.eye(4)
        for i in range(0, n, 24):                                                                                   # 24 steps are put together in one matrix
            U = I4
            for k in range(i, min(i + 24, n)): U = free @ ((C[k] ** 2 * I4 + C[k] * D[k] * (X1 + X2) + D[k] ** 2 * X12) @ U)
            q = U @ q
            if keep and (i // 24) % max(1, every // 24) == 0: film.append([min(i + 24, n) * dt, *P(q)])
        return P(q), film
    slow, fs = drive(J / 3 ** .5, 3 ** .5 / (2 * J), 40); fast, ff = drive(5., .1, 25); R['gate'] = {'slow': slow, 'fast': fast, 'film_slow': fs, 'film_fast': ff}


def kick():
    rng = np.random.default_rng(6); s = np.outer([h, h], [h, -h]); s[1] = s[1, ::-1].copy(); o = measure(s, [UP['x'], UP['x']], 100000, rng); R['kick'] = {'minus1': float(np.mean(o[:, 0])), 'minus2': float(np.mean(o[:, 1]))}


def eraser():
    rng = np.random.default_rng(7); f = np.linspace(0, 2 * np.pi, 25); out = {k: [] for k in ('all', 'yes', 'no', 'kept')}
    for x in f:
        s = np.zeros((2, 2, 2), complex); s[0, 0, 0] = h; s[1, 1, 1] = h * np.exp(1j * x); o = measure(s, [UP['x']] * 3, 20000, rng); eq = o[:, 0] == o[:, 1]; out['all'].append(float(eq.mean())); out['yes'].append(float(eq[o[:, 2] == 0].mean())); out['no'].append(float(eq[o[:, 2] == 1].mean()))
        out['kept'].append(same(measure(s, [UP['x'], UP['x'], UP['z']], 20000, rng)))
    R['eraser'] = {'phase': f.tolist(), **out}


def line():
    rng = np.random.default_rng(8); lam = rng.random(2000000) * 2 * np.pi; sg = lambda d: np.sign(np.cos(lam - np.radians(d))); E = lambda a, b: float(np.mean(sg(a) * sg(b))); th = list(range(0, 181, 15))
    R['line'] = {'theta': th, 'E': [E(0, d) for d in th], 'S': E(0, 45) + E(0, -45) + E(90, 45) - E(90, -45)}


def trials():
    rng = np.random.default_rng(9); p = .5 + 2.0747 / 8; n = 54000; won = rng.binomial(n, p, 20000) / n; R['trials'] = {'z': float(np.mean((won - .75) / np.sqrt(.75 * .25 / n))), 'n_bell': None, 'S': []}; s = BELL[0]
    for d in range(-45, 46, 5): b1, b2 = 45 + d, -45 + d; E = lambda a, b, m=40000: corr(measure(s, [turn(a), turn(b)], m, rng)); R['trials']['S'].append([d, E(0, b1) + E(0, b2) + E(90, b1) - E(90, b2)])
    m = 400000; E = lambda a, b: corr(measure(s, [turn(a), turn(b)], m, rng)); R['trials']['S25'] = E(0, 70) + E(0, -20) + E(90, 70) - E(90, -20)
    w = .25 * (4 + E(0, 45) + E(0, -45) + E(90, 45) - E(90, -45)) / 2; R['trials']['win'] = w; R['trials']['z_bell'] = float(np.mean((rng.binomial(440, w, 200000) / 440 - .75) / np.sqrt(.75 * .25 / 440)))


def three():
    rng = np.random.default_rng(10); best = 0
    for c in itertools.product((1, -1), repeat=6): x, y = c[:3], c[3:]; best = max(best, (x[0] * x[1] * x[2] == 1) + (x[0] * y[1] * y[2] == -1) + (y[0] * x[1] * y[2] == -1) + (y[0] * y[1] * x[2] == -1))
    n = 0; N = 0
    for _ in range(40): g = rng.geometric(1 - best / 4, 10 ** 7) - 1; n += int(np.sum(g >= 49)); N += len(g)
    R['three'] = {'best': best / 4, 'row49': n / N, 'found': n, 'of': N}


for f in (one_sign, witness, third, chance, gate, kick, eraser, line, trials, three): f(); print('%-10s %5.1f s' % (f.__name__, time.time() - t0), {k: v for k, v in list(R.values())[-1].items() if not isinstance(v, list) or len(v) < 4 and k != 'fringe'} if f not in (chance,) else (R['chance']['A'], R['chance']['V']), flush=True)
c, g, e = R['chance'], R['gate'], R['eraser']; V = lambda y: float(2 * abs(np.mean(np.array(y[:-1]) * np.exp(1j * np.array(e['phase'][:-1])))) / np.mean(y[:-1]))
R['table'] = {'one_sign': [[.5, 1.], [R['one_sign']['zz'], R['one_sign']['zx']]], 'witness': [1 + 3 ** .5 / 2, R['witness']['Ez'] + R['witness']['Ex']], 'third': [.575, R['third']['F']], 'chance': [25.7, c['A']], 'gate': [.96, g['fast'][0]], 'kick': [[1, 1], [R['kick']['minus1'], R['kick']['minus2']]],
              'eraser': [[0, 1.], [V(e['all']), V(e['yes'])]], 'line': [2., R['line']['S']], 'trials': [5., R['trials']['z']], 'three': [7.6e-7, R['three']['row49']]}
json.dump(R, open(sys.argv[1], 'w')); print(json.dumps(R['table']))
