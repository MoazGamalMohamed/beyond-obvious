"""codes.py OUT.json : stabilizer codes with all their amplitudes. The nine-qubit code of Shor (512 complex numbers), the seven-qubit code of Steane (128) and the five-qubit code (32).
A code is only a list of its checks. The program finds the two code states by itself, makes the errors on the amplitudes, measures every check on the state (result drawn at random,
state projected), looks up the smallest error that explains the results, repairs, and compares with the start. No formula of the lecture is used.
   noise     every qubit gets X, Y or Z, each with probability p/3; how often is the stored state lost?
   single    one qubit of the nine: any rotation about any axis; or relaxation to 0 (a jump); or the qubit is taken away and a random one is put in its place
   table     Shor's code: the results of the eight checks for each of the 27 single errors
   relax     every qubit relaxes from 1 to 0 with probability g: loss, with the code and without it
   pairs     how many of the pairs of errors are repaired"""
import itertools, json, sys, time
import numpy as np
g = np.random.default_rng(25); t0 = time.time()
CODES = {'nine': 'ZZIIIIIII IZZIIIIII IIIZZIIII IIIIZZIII IIIIIIZZI IIIIIIIZZ XXXXXXIII IIIXXXXXX', 'seven': 'IIIZZZZ IZZIIZZ ZIZIZIZ IIIXXXX IXXIIXX XIXIXIX', 'five': 'XZZXI IXZZX XIXZZ ZXIXZ'}
class Code:
    def __init__(s, checks):
        s.S = checks.split(); s.n = len(s.S[0]); s.d = 2 ** s.n; i = np.arange(s.d); s.bit = [(i >> (s.n - 1 - q)) & 1 for q in range(s.n)]
        s.P = [s.pauli(c) for c in s.S]; B = []                                 # the code space: what every check leaves unchanged
        while len(B) < 2:
            v = g.normal(size=s.d) + 1j * g.normal(size=s.d)
            for p in s.P: v = (v + s.act(p, v)) / 2
            for b in B: v = v - (b.conj() @ v) * b
            if np.linalg.norm(v) > 1e-6: B.append(v / np.linalg.norm(v))
        s.B = np.array(B); s.look = {}
        for w in range(s.n + 1):                                               # smallest error for every list of results
            if len(s.look) == 2 ** len(s.S): break
            for qs in itertools.combinations(range(s.n), w):
                for k in itertools.product('XZY', repeat=w):
                    e = ['I'] * s.n
                    for q, c in zip(qs, k): e[q] = c
                    s.look.setdefault(s.results(''.join(e)), ''.join(e))
    def pauli(s, c):
        """a product of X, Y, Z as (where every amplitude goes, its factor)"""
        i = np.arange(s.d); f = np.ones(s.d, complex); j = i.copy()
        for q, k in enumerate(c):
            if k in 'XY': j = j ^ (1 << (s.n - 1 - q))
            if k == 'Z': f = f * (1 - 2 * s.bit[q])
            if k == 'Y': f = f * (1j * (1 - 2 * s.bit[q]))
        return j, f
    def act(s, p, v): j, f = p; w = np.zeros_like(v); w[..., j] = v * f; return w
    def results(s, e): return tuple(int(sum(a != 'I' and b != 'I' and a != b for a, b in zip(e, c)) % 2) for c in s.S)
    def one(s, v, U, q): v = np.moveaxis(v.reshape((len(v),) + (2,) * s.n), q + 1, -1); v = np.einsum('n...j,nij->n...i', v, U) if U.ndim == 3 else v @ U.T; return np.moveaxis(v, -1, q + 1).reshape(len(v), -1)
    def start(s, N): a = g.normal(size=(N, 2)) + 1j * g.normal(size=(N, 2)); a /= np.linalg.norm(a, axis=1)[:, None]; return a, a @ s.B
    def repair(s, v):
        """measure every check on the state, then repair"""
        out = []
        for p in s.P: w = s.act(p, v); P1 = (1 - (v.conj() * w).sum(1).real) / 2; m = g.random(len(v)) < P1; v = (v + np.where(m, -1, 1)[:, None] * w) / 2; v /= np.linalg.norm(v, axis=1)[:, None]; out.append(m)
        R = np.array(out).T.astype(int); K, inv = np.unique(R, axis=0, return_inverse=True); inv = inv.ravel()
        for k, r in enumerate(K): m = inv == k; v[m] = s.act(s.pauli(s.look[tuple(int(x) for x in r)]), v[m])
        return v, R
X = np.array([[0, 1], [1, 0]], complex); Z = np.diag([1, -1]).astype(complex); Y = 1j * X @ Z; I = np.eye(2, dtype=complex); C = {k: Code(v) for k, v in CODES.items()}; R = {'noise': {}, 'single': {}}
lost = lambda v, w: 1 - abs((v.conj() * w).sum(1)) ** 2
def noise(c, p, N):
    a, v = c.start(N); w = v.copy()
    for q in range(c.n): k = np.where(g.random(N) < p, g.integers(1, 4, N), 0); w = c.one(w, np.array([I, X, Y, Z])[k], q)
    return float((lost(v, c.repair(w)[0]) > 1e-9).mean())
P = (.005, .01, .02, .03, .05, .07, .1, .15, .2)
for k, c in C.items(): R['noise'][k] = [[p, float(np.mean([noise(c, p, 4000) for _ in range(5 if k == 'nine' else 15)]))] for p in P]; print(k, R['noise'][k], '%.0f s' % (time.time() - t0), flush=True)
c = C['nine']; N = 900
def su2(N): v = g.normal(size=(N, 4)); v /= np.linalg.norm(v, axis=1)[:, None]; return v[:, 0, None, None] * I - 1j * (v[:, 1, None, None] * X + v[:, 2, None, None] * Y + v[:, 3, None, None] * Z)
rot = []; jump = []; away = []
for q in range(9):
    a, v = c.start(N); rot.append(lost(v, c.repair(c.one(v, su2(N), q))[0]).max())
    w = c.one(v, np.array([[0, 1], [0, 0]], complex), q); w /= np.linalg.norm(w, axis=1)[:, None]; jump.append(lost(v, c.repair(w)[0]).max())
    # taken away: the old qubit is measured (whoever took it can do that) and a fresh qubit in a random state comes
    p1 = (abs(v[:, c.bit[q] == 1]) ** 2).sum(1); m = (g.random(N) < p1).astype(int); w = v * (c.bit[q][None, :] == m[:, None]); w /= np.linalg.norm(w, axis=1)[:, None]; w = c.one(w, np.array([I, X])[m], q); w = c.one(w, su2(N), q); away.append(lost(v, c.repair(w)[0]).max())
R['single'] = {'rotation': float(max(rot)), 'jump': float(max(jump)), 'away': float(max(away))}; print(R['single'])
R['table'] = []
for k in 'XZY':
    for q in range(9): a, v = c.start(4); w = c.act(c.pauli('I' * q + k + 'I' * (8 - q)), v); u, r = c.repair(w); assert (r == r[0]).all() and lost(v, u).max() < 1e-9; R['table'].append([k, q + 1, ''.join(map(str, r[0]))])
print('different lists of results', len({t[2] for t in R['table']}) + 1)
R['relax'] = []
for G in (.01, .02, .04, .07, .1, .15, .2):
    L = []; B = []
    for _ in range(4):
        a, v = c.start(4000); w = v.copy()
        for q in range(9):                                                      # one quantum trajectory: the qubit jumps from 1 to 0 with probability G * P(1), otherwise the amplitude of 1 shrinks a little
            p1 = (abs(w[:, c.bit[q] == 1]) ** 2).sum(1); j = g.random(4000) < G * p1; w = c.one(w, np.where(j[:, None, None], np.array([[0, 1], [0, 0]]), np.diag([1, (1 - G) ** .5])).astype(complex), q); w /= np.linalg.norm(w, axis=1)[:, None]
        L.append(lost(v, c.repair(w)[0]).mean()); u = a.copy(); j = g.random(4000) < G * abs(u[:, 1]) ** 2; u = np.where(j[:, None], np.stack([u[:, 1], 0 * u[:, 1]], 1), u * np.array([1, (1 - G) ** .5])); u /= np.linalg.norm(u, axis=1)[:, None]; B.append(lost(a, u).mean())
    R['relax'].append([G, float(np.mean(L)), float(np.mean(B))])
print('relax', R['relax']); R['pairs'] = {}
for k, c in C.items():
    ok = tot = 0
    for q, r in itertools.combinations(range(c.n), 2):
        for a in 'XYZ':
            for b in 'XYZ': e = ['I'] * c.n; e[q], e[r] = a, b; _, v = c.start(1); u, _ = c.repair(c.act(c.pauli(''.join(e)), v)); ok += lost(v, u)[0] < 1e-9; tot += 1
    R['pairs'][k] = [int(ok), tot]
print(R['pairs']); json.dump(R, open(sys.argv[1], 'w')); print('%.0f s' % (time.time() - t0))
