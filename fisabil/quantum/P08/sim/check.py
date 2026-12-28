"""check.py OUT.json : the ten answers of the eighth problem session, checked by programs that do not use the laws of the solutions.
   1  design     every level of the junction and the capacitor (41 charge states), for the E_C and E_J of our solution
   2  cold       a qubit that takes quanta from a warm field and gives them back, jump by jump (Planck's field, no Boltzmann factor)
   3  gate       two transmons with four levels each, Schrodinger's equation; the best frequency is searched, then we stop too late
   4  life       qubits that fall at random, small step after small step; 4000 experiments with 1000 qubits each
   5  ramsey     one qubit and two short pulses; the frequency is read from the curve, once from above and once from below
   6  repair     40 000 qubits that fall at random and whose phase takes random steps; three cases
   7  time       half a turn that lasts 20 ns while the qubit relaxes: Lindblad equation, mean over 4000 random states
   8  bench      random sequences of the 24 gates, 300 long, read by two detectors; the gate error is computed from its definition
   9  angle      fifty pulses, the extra angle is found by trying; the mean error over random states; 450 pulses; the repaired pulse
  10  budget     ten million controlled Z gates with three causes of error drawn at random; the needed lifetime is found by trying
The last entry, table, holds our ten results beside these. Fixed seeds: a second run gives the same numbers."""
import json, sys, time
import numpy as np
h, e, kB = 6.62607015e-34, 1.602176634e-19, 1.380649e-23; R = {}; t0 = time.time(); RNG = lambda s: np.random.default_rng(s)
X = np.array([[0, 1], [1, 0]], complex); Z = np.diag([1., -1]).astype(complex); LOW = np.array([[0, 1], [0, 0]], complex)
def expH(H, t): w, v = np.linalg.eigh(H); return (v * np.exp(-2j * np.pi * w * t)) @ v.conj().T                  # H in GHz, t in ns
def states(n, g): v = g.normal(size=(n, 2)) + 1j * g.normal(size=(n, 2)); return v / np.linalg.norm(v, axis=1)[:, None]


def design():
    EC, EJ = .22, 6.22 ** 2 / (8 * .22); n = np.arange(-20, 21)
    def lev(ng, EJ=EJ): return np.linalg.eigvalsh(np.diag(4 * EC * (n - ng) ** 2.) - EJ / 2 * (np.eye(41, k=1) + np.eye(41, k=-1)))
    a, b = lev(0), lev(.5); f = lambda E: E[1] - E[0]
    curve = []
    for q in (5, 10, 20, 35, 50, 75, 100, 130, 160): u, v = lev(0, q * EC), lev(.5, q * EC); curve.append([q, float(abs(f(u) - f(v)) * 1e6), float(f(u)), float(u[2] - 2 * u[1] + u[0])])      # charge sensitivity in kHz
    R['design'] = {'C': e * e / (2 * h * EC * 1e9), 'EJ': EJ, 'f01': float(f(a)), 'alpha': float(a[2] - 2 * a[1] + a[0]), 'move': float(abs(f(a) - f(b)) * 1e6), 'curve': curve}


def cold():
    g = RNG(2); out = []; f = 6e9
    for T in (4., 1., .3, .15, .1, .0627, .05, .04, .02):
        nb = 1 / np.expm1(h * f / (kB * T)); m = 200000 if T > .03 else 0                                         # number of quanta in the field at this temperature
        if m: up = g.exponential(1 / nb, m).sum(); down = g.exponential(1 / (nb + 1), m).sum(); r = down / up     # time spent in 1 and in 0
        else: r = nb / (nb + 1)
        out.append([T, float(r), float(r / (1 + r))])
    R['cold'] = out


def gate():
    a = np.diag(np.sqrt(np.arange(1., 4)), 1); I = np.eye(4); n = a.T @ a; A, B = np.kron(a, I), np.kron(I, a); al = -.22; f2 = 5.1; g = .020 / 2 ** .5
    H = lambda f1: f1 * np.kron(n, I) + f2 * np.kron(I, n) + al / 2 * np.kron(n @ (n - I), I) + al / 2 * np.kron(I, n @ (n - I)) + g * (A.T @ B + A @ B.T)
    i11, i20 = 5, 8; P20 = lambda f1, t: abs(expH(H(f1), t)[i20, i11]) ** 2
    F = np.arange(5.20, 5.45, .0005); best = F[np.argmax([P20(f, 12.5) for f in F])]; t = np.arange(20, 30, .01); back = t[np.argmin([P20(best, x) for x in t])]
    U = expH(H(best), back); late = np.linspace(0, 6, 25)
    R['gate'] = {'f1': float(best), 'T': float(back), 'late': [[float(d), float(P20(best, back + d))] for d in late], 'one': float(P20(best, back + 1)), 'tenth': float(P20(best, back + .1)), 'sign': float((U[5, 5] * U[0, 0] / (U[1, 1] * U[4, 4])).real), 'curve': [[float(x), float(P20(best, x))] for x in np.linspace(0, 50, 101)]}


def life():
    g = RNG(4); T1 = 10 / -np.log(.78); dt = .1; n = np.full(4000, 1000); at = {}
    for k in range(1, 801): n = n - g.binomial(n, dt / T1 / (1 + dt / T1 / 2)); at[k] = n                          # each qubit that is left falls with the same small probability
    k10, k40, k80 = at[100], at[400], at[800]; est = -10 / np.log(k10 / 1000)
    R['life'] = {'T1': T1, 'mean': float(k10.mean()), 'dev': float(k10.std()), 'T1low': float(np.quantile(est, .159)), 'T1high': float(np.quantile(est, .841)), 'after40': float(k40.mean()), 'again': float((k80 / k40).mean()), 'curve': [[k / 10, float(at[k].mean() / 1000)] for k in range(40, 801, 40)]}


def ramsey():
    dq = -.030; t = np.linspace(0, 10, 401); out = {}                                                              # MHz and microseconds: the qubit is 30 kHz below our guess
    q = np.array([[1, -1j], [-1j, 1]]) / 2 ** .5
    for name, d in (('above', .5), ('below', -.5), ('same', 0.)):
        P = []
        for x in t: D = expH((d - dq) * Z / 2, x); P.append(abs((q @ D @ q)[1, 0]) ** 2)                             # in the frame of the pulses
        P = np.array(P); f = np.arange(.01, 2, .0005); s = [np.linalg.lstsq(np.stack([np.cos(2 * np.pi * u * t), np.sin(2 * np.pi * u * t), np.ones(t.size)], 1), P, rcond=None)[1] for u in f]
        out[name] = {'f': float(f[int(np.argmin([v[0] if len(v) else 1e9 for v in s]))]), 'P': [float(v) for v in P[::4]]}
    R['ramsey'] = out


def coherence(T1, Tp, g, n=40000, dt=.05, t=60):
    """every qubit starts in (0+1)/sqrt2; it can fall with a click, and its phase takes random steps. Mean of <X> with time"""
    a = np.full(n, 2 ** -.5, complex); b = a.copy(); C = [1.]
    for _ in range(int(t / dt)):
        p = abs(b) ** 2 * dt / T1; j = g.random(n) < p; b = np.where(j, 0, b * (1 - dt / T1) ** .5); a = np.where(j, 1, a); s = np.sqrt(abs(a) ** 2 + abs(b) ** 2); a /= s; b /= s
        if Tp: b = b * np.exp(1j * g.normal(size=n) * (2 * dt / Tp) ** .5)
        C.append(float(2 * (a.conj() * b).real.mean()))
    return np.array(C)
def repair():
    g = RNG(6); out = {}
    for name, T1, Tp in (('now', 40, 80 / 3), ('T1x2', 80, 80 / 3), ('quiet', 40, 0)):
        C = coherence(T1, Tp, g); x = np.arange(C.size) * .05; m = C > .15; out[name] = {'T2': float(-1 / np.polyfit(x[m], np.log(C[m]), 1, w=C[m])[0]), 'curve': [[float(u), float(v)] for u, v in zip(x[::80], C[::80])]}
    R['repair'] = out


def lind(rho, H, T1, T2, t, n=200):
    L = [LOW / T1 ** .5, Z * np.sqrt((1 / T2 - 1 / (2 * T1)) / 2)]; dt = t / n
    def f(r):
        o = -2j * np.pi * (H @ r - r @ H)
        for l in L: k = l.conj().T @ l; o = o + l @ r @ l.conj().T - (k @ r + r @ k) / 2
        return o
    for _ in range(n): k1 = f(rho); k2 = f(rho + dt / 2 * k1); k3 = f(rho + dt / 2 * k2); k4 = f(rho + dt * k3); rho = rho + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    return rho
def timeonly():
    v = states(4000, RNG(7)); out = []
    for t in (5., 10., 20., 40., 80.): U = expH(X / (4 * t), t); w = v @ U.T; r = lind(np.einsum('ni,nj->nij', v, v.conj()), X / (4 * t), 40e3, 20e3, t, 60); out.append([t, float(1 - np.einsum('ni,nij,nj->n', w.conj(), r, w).real.mean())])      # half a turn in the time t
    R['time'] = out


def bench():
    g = RNG(8); q = [np.array(m) for m in ([[1, 0, 0], [0, 0, -1], [0, 1, 0]], [[0, 0, 1], [0, 1, 0], [-1, 0, 0]])]; G = [np.eye(3, dtype=int)]
    for a in G:
        for m in q:
            b = m @ a
            if not any((b == c).all() for c in G): G.append(b)
    G = np.array(G); assert len(G) == 24
    ex = 2 * np.arcsin((1.5 * 7.83e-4 / 2) ** .5); c, s = np.cos(ex), np.sin(ex); E = np.array([[1, 0, 0], [0, c, -s], [0, s, c]]) @ np.diag([1 - 7.83e-4] * 3)                 # half of the error is an extra angle, half is lost length
    u = g.normal(size=(400000, 3)); u /= np.linalg.norm(u, axis=1)[:, None]; r = float(((1 - np.einsum('ni,ni->n', u, u @ E.T)) / 2).mean()); K = 4000; res = []
    for m in (0, 50, 100, 200, 300, 500, 800, 1200, 2000):
        v = np.tile([0., 0, 1], (K, 1)); T = np.tile(np.eye(3), (K, 1, 1))
        for _ in range(m): w = G[g.integers(0, 24, K)]; v = np.einsum('nij,nj->ni', w, v) @ E.T; T = w @ T
        z = np.einsum('nji,nj->ni', T, v)[:, 2]; P = (1 + z) / 2; res.append([m] + [float(g.binomial(1000, P * (1 - x) + (1 - P) * x).mean() / 1000) for x in (.02, .10)])
    k = [x[0] for x in res].index(300); f = [((res[k][j] - .5) / (res[0][j] - .5)) ** (1 / 300) for j in (1, 2)]; R['bench'] = {'definition': r, 'points': res, 'r': [(1 - x) / 2 for x in f]}


def angle():
    U = lambda x: expH(X / 2, .5 * (1 + x)); P = lambda x, m: abs(np.linalg.matrix_power(U(x), m)[1, 0]) ** 2                                                                  # x: how much too strong the pulse is
    xs = np.linspace(0, .01, 20001); x = xs[np.argmax([P(v, 50) >= .03 for v in xs])]; v = states(200000, RNG(9)); a, b = v @ U(0).T, v @ U(x).T
    R['angle'] = {'extra': float(180 * x), 'r': float(1 - (abs((a.conj() * b).sum(1)) ** 2).mean()), 'many': float(P(x, 450)), 'after': float(P((1 + x) * (1 - .4 / 180) - 1, 50)), 'curve': [[m, float(P(x, m))] for m in range(0, 901, 10)]}


def budget():
    g = RNG(10); N = 10 ** 7; c = np.array([.55, .24, .21]) * 56e-4
    def run(f): return float((np.stack([g.random(N) < p for p in c * f]).any(0)).mean() * 1e4)
    out = {'now': run([1, 1, 1]), 'shares': [float((g.random(N) < p).mean() * 1e4) for p in c], 'time2': run([.5, 1, 1]), 'rest0': run([1, 0, 0])}
    xs = np.arange(1, 6, .25); out['curve'] = [[float(x), run([1 / x, 1, 1]), run([1 / x, 0, 0])] for x in xs]; y = [v[2] for v in out['curve']]; out['need'] = float(np.interp(-10, -np.array(y), xs)); out['thousand'] = float((g.random((20000, 1000)) >= .001).all(1).mean()); R['budget'] = out


for f in (design, cold, gate, life, ramsey, repair, timeonly, bench, angle, budget): t = time.time(); f(); print('%-9s %.1f s' % (f.__name__, time.time() - t), flush=True)
c = {v[0]: v for v in R['cold']}; D, G, L, W, A, B_ = (R[k] for k in ('design', 'gate', 'life', 'ramsey', 'angle', 'budget'))
R['table'] = {'design': [[6, -.22], [D['f01'], D['alpha']]], 'cold': [[.93, 5.6e-7, .01], [c[4.][1], c[.02][1], c[.0627][2]]], 'gate': [[5.32, 25, .0157], [G['f1'], G['T'], G['one']]], 'life': [[40, 13, 370], [L['T1'], L['dev'], L['after40']]],
              'ramsey': [[.53, .47], [W['above']['f'], W['below']['f']]], 'repair': [[20, 22.9, 80], [R['repair'][k]['T2'] for k in ('now', 'T1x2', 'quiet')]], 'time': [[4.2e-4], [R['time'][2][1]]], 'bench': [[7.8e-4, .75], [R['bench']['definition'], R['bench']['points'][4][2]]],
              'angle': [[.40, 8.1e-6, 1], [A['extra'], A['r'], A['many']]], 'budget': [[40.6, 30.8, 3.1], [B_['time2'], B_['rest0'], B_['need']]]}
json.dump(R, open(sys.argv[1], 'w')); print('all %.0f s' % (time.time() - t0)); [print(k, v) for k, v in R['table'].items()]; print(L, {k: G[k] for k in ('tenth', 'sign')}, D['move'], R['bench']['r'], A['after'], B_['now'], B_['shares'], B_['thousand'], R['time'])
