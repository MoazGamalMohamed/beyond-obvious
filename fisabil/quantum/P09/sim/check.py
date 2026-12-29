"""check.py OUT.json : the ten answers of the ninth problem session, checked by programs that do not use the laws of the solutions.
A code is only a list of its checks (stabilizers). The program finds the two code states by itself, keeps all amplitudes, puts in the errors, measures the checks on the state, takes the smallest error that explains the results, repairs, and compares with the start.
   1  five       3 and 5 qubits in a row: every pattern of flips is tried on the state; the lost patterns are added with their probabilities
   2  copies     two qubits of the code, or two copies: 100 000 measurements drawn from the amplitudes
   3  row        all 32 patterns of flips of five qubits: which patterns give the results of the problem, and how likely are they?
   4  forty      the middle qubit of three is turned by 40 degrees; the helpers are measured, the state is repaired
   5  rounds     flips that come at random times; a repair every microsecond, every three microseconds, or never
   6  count      Y on the eighth qubit of Shor's code: the eight checks measured on 512 amplitudes
   7  pairs      two errors in Shor's code: the four pairs of the problem, then all 324
   8  fivecode   five qubits: do the first two checks commute (32 x 32 matrices)? which single error gives 1110?
   9  lost       ions taken away: does the lost part know anything about the state? Its density matrix for four different states, for all 84 triples
  10  choose     the codes of nine, seven and five at p = 0.002: every pattern of one, two and three errors is tried
The last entry, table, holds our results beside these. Fixed seeds: a second run gives the same numbers."""
import itertools, json, sys, time
import numpy as np
R = {}; RNG = np.random.default_rng
class Code:
    def __init__(s, checks, kinds='XYZ'):
        s.S = checks.split(); s.n = len(s.S[0]); s.d = 2 ** s.n; i = np.arange(s.d); s.bit = [(i >> (s.n - 1 - q)) & 1 for q in range(s.n)]; s.P = [s.pauli(c) for c in s.S]; g = RNG(1); B = []
        while len(B) < 2:                                                      # the code states: what every check leaves unchanged
            v = g.normal(size=s.d) + 1j * g.normal(size=s.d)
            for p in s.P: v = (v + s.act(p, v)) / 2
            for b in B: v = v - (b.conj() @ v) * b
            if np.linalg.norm(v) > 1e-6: B.append(v / np.linalg.norm(v))
        s.B = np.array(B); a = np.array([.6, .48 + .64j]); s.psi = a @ s.B; s.look = {}
        for w in range(s.n + 1):                                               # smallest error for every list of results
            if len(s.look) == 2 ** len(s.S): break
            for e in s.errors(w, kinds): s.look.setdefault(s.results(s.act(s.pauli(e), s.psi)), e)
    def errors(s, w, kinds='XYZ'):
        for qs in itertools.combinations(range(s.n), w):
            for k in itertools.product(kinds, repeat=w): e = ['I'] * s.n; [e.__setitem__(q, c) for q, c in zip(qs, k)]; yield ''.join(e)
    def pauli(s, c):
        i = np.arange(s.d); f = np.ones(s.d, complex); j = i.copy()
        for q, k in enumerate(c):
            if k in 'XY': j = j ^ (1 << (s.n - 1 - q))
            if k == 'Z': f = f * (1 - 2 * s.bit[q])
            if k == 'Y': f = f * (1j * (1 - 2 * s.bit[q]))
        return j, f
    def act(s, p, v): j, f = p; w = np.zeros_like(v); w[j] = v * f; return w
    def results(s, v): return ''.join('1' if (v.conj() @ s.act(p, v)).real < 0 else '0' for p in s.P)
    def lost(s, e): v = s.act(s.pauli(e), s.psi); u = s.act(s.pauli(s.look[s.results(v)]), v); return 1 - abs(s.psi.conj() @ u) ** 2 > 1e-9
row = lambda n: ' '.join('I' * i + 'ZZ' + 'I' * (n - 2 - i) for i in range(n - 1))
SHOR = 'ZZIIIIIII IZZIIIIII IIIZZIIII IIIIZZIII IIIIIIZZI IIIIIIIZZ XXXXXXIII IIIXXXXXX'; STEANE = 'IIIZZZZ IZZIIZZ ZIZIZIZ IIIXXXX IXXIIXX XIXIXIX'; FIVE = 'XZZXI IXZZX XIXZZ ZXIXZ'


def five():
    out = {}
    for n in (3, 5): c = Code(row(n), 'X'); bad = [w for w in range(n + 1) for e in c.errors(w, 'X') if c.lost(e)]; out[n] = {str(p): float(sum(p ** w * (1 - p) ** (n - w) for w in bad)) for p in (.1, .01)}; out[f'curve{n}'] = [[float(p), float(sum(p ** w * (1 - p) ** (n - w) for w in bad))] for p in np.logspace(-3, -.3, 28)]
    R['five'] = out


def copies():
    g = RNG(2); s = 2 ** -.5; code = np.zeros(8); code[[0, 7]] = s; two = np.kron([s, s], [s, s]); a = g.choice(8, 100000, p=code ** 2); b = g.choice(4, 100000, p=two ** 2); R['copies'] = {'code': float(((a >> 2) != ((a >> 1) & 1)).mean()), 'copies': float(((b >> 1) != (b & 1)).mean())}


def rowof():
    c = Code(row(5), 'X'); D = {}
    for w in range(6):
        for e in c.errors(w, 'X'): D.setdefault(c.results(c.act(c.pauli(e), c.psi)), []).append([''.join(str(i + 1) for i, k in enumerate(e) if k == 'X'), .01 ** w * .99 ** (5 - w)])
    R['row'] = {k: D[k] for k in ('0110', '0100')}; R['row']['ratio'] = float(D['0100'][0][1] / D['0100'][1][1]); R['row']['wrong'] = float(D['0100'][1][1] / sum(x[1] for x in D['0100']))


def forty():
    c = Code(row(3), 'X'); out = []
    for d in range(0, 181, 5):
        t = np.radians(d); v = np.cos(t / 2) * c.psi - 1j * np.sin(t / 2) * c.act(c.pauli('IXI'), c.psi); L = 0; P = {}
        for r in ('00', '10', '11', '01'):                                     # the four pairs of results, one after the other
            u = v
            for k, p in zip(r, c.P): u = (u + (1 - 2 * int(k)) * c.act(p, u)) / 2
            q = np.linalg.norm(u) ** 2; P[r] = float(q)
            if q > 1e-12: u = c.act(c.pauli(c.look[r]), u / q ** .5); L += q * (1 - abs(c.psi.conj() @ u) ** 2)
        out.append([d, P['00'], P['11'], float(abs(L))])
    R['forty'] = out


def rounds():
    g = RNG(5); N = 1000000; out = {}
    def flips(t, n): return g.poisson(t / 60, (N, n)) % 2                      # a flip comes at random, once in 60 microseconds on average
    for T in (1, 2, 3, 6):
        x = np.zeros(N, int)                                                   # 1: the two code words have changed places
        for _ in range(6 // T): f = flips(T, 3); s1, s2 = f[:, 0] ^ f[:, 1], f[:, 1] ^ f[:, 2]; fix = np.stack([s1 & (1 - s2), s1 & s2, s2 & (1 - s1)], 1); f = f ^ fix; assert (f[:, 0] == f[:, 2]).all(); x ^= f[:, 0]
        out[str(T)] = float(x.mean())
    out['one'] = float(flips(6, 1).mean()); R['rounds'] = out


N9 = Code(SHOR)
def on(d, n=9): e = ['I'] * n; [e.__setitem__(q - 1, k) for q, k in d.items()]; return ''.join(e)
def count(): R['count'] = {k + str(q): N9.results(N9.act(N9.pauli(on({q: k})), N9.psi)) for q, k in ((8, 'X'), (8, 'Z'), (8, 'Y'), (5, 'Y'))}
def pairs(): R['pairs'] = {'four': [bool(not N9.lost(on(d))) for d in ({1: 'X', 4: 'X'}, {1: 'X', 2: 'X'}, {1: 'Z', 9: 'X'}, {1: 'Z', 4: 'Z'})], 'good': int(sum(not N9.lost(e) for e in N9.errors(2))), 'all': 324, 'map': [int(not N9.lost(e)) for e in N9.errors(2)]}


def fivecode():
    c = Code(FIVE); M = lambda s: np.array([c.act(c.pauli(s), v) for v in np.eye(32, dtype=complex)]).T; a, b = M(c.S[0]), M(c.S[1]); T = {e: c.results(c.act(c.pauli(e), c.psi)) for e in c.errors(1)}
    R['fivecode'] = {'commute': bool(abs(a @ b - b @ a).max() < 1e-12), 'who': [e for e, r in T.items() if r == '1110'], 'different': len(set(T.values()) | {'0000'}), 'table': T}


def lost():
    A = [np.array(a) / np.linalg.norm(a) for a in ([1, 0], [0, 1], [1, 1], [1, 1j])]
    def blind(q):                                                              # True: the lost ions look the same for every stored state, so nothing went away with them
        r = [np.moveaxis((a @ N9.B).reshape((2,) * 9), q, range(len(q))).reshape(2 ** len(q), -1) for a in A]; r = [m @ m.conj().T for m in r]; return bool(max(abs(m - r[0]).max() for m in r) < 1e-9)
    t = [q for q in itertools.combinations(range(9), 3) if blind(q)]; R['lost'] = {'12': blind((0, 1)), '123': blind((0, 1, 2)), '124': blind((0, 1, 3)), 'triples': len(t), 'pairs': int(sum(blind(q) for q in itertools.combinations(range(9), 2))), 'bad': [[x + 1 for x in q] for q in itertools.combinations(range(9), 3) if q not in t]}


def choose():
    out = {}
    for k, c in (('nine', N9), ('seven', Code(STEANE)), ('five', Code(FIVE))): n = [sum(c.lost(e) for e in c.errors(w)) for w in range(4)]; out[k] = {'bad': n, 'loss': float(sum(m * (.002 / 3) ** w * .998 ** (c.n - w) for w, m in enumerate(n)))}
    R['choose'] = out


for f in (five, copies, rowof, forty, rounds, count, pairs, fivecode, lost, choose): t = time.time(); f(); print('%-9s %.1f s' % (f.__name__, time.time() - t), flush=True)
F = [v for v in R['forty'] if v[0] == 40][0]; C = [R['choose'][k]['loss'] * 1e6 for k in ('nine', 'seven', 'five')]
R['table'] = {'five': [[.0086, 9.9e-6], [R['five'][5]['0.1'], R['five'][5]['0.01']]], 'copies': [[0, .5], [R['copies']['code'], R['copies']['copies']]], 'row': [[99, .01], [R['row']['ratio'], R['row']['wrong']]], 'forty': [[.883, .117, 0], F[1:]], 'rounds': [[.005, .015, .09], [R['rounds'][k] for k in ('1', '3', 'one')]],
              'count': [['00001101'], [R['count']['Y8']]], 'pairs': [[1, 0, 1, 0], [int(v) for v in R['pairs']['four']]], 'fivecode': [['Y3'], ['Y3' if R['fivecode']['who'] == ['IIYII'] else '?']], 'lost': [[1, 0, 1, 54], [int(R['lost'][k]) for k in ('12', '123', '124', 'triples')]], 'choose': [[52, 65, 40], C]}
json.dump(R, open(sys.argv[1], 'w'), default=int); [print(k, v) for k, v in R['table'].items()]; print(R['row'], R['pairs'], R['choose'], R['five'][3], R['rounds'], R['lost']['pairs'], len(R['lost']['bad']))
