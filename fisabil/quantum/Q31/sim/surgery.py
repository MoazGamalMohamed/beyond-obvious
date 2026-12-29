"""surgery.py: gates on protected states, on all amplitudes of the qubits. No law of the lecture is used; only which qubits touch which square.
A board of side 3: qubit (r, c), row r from the top, column c from the left. Blue squares measure X, orange squares measure Z; half squares: blue on top and bottom, orange on the left and right, as in lecture 26.
   rotate()   the same rotation about Z on every one of the nine qubits, then the squares are measured: what is left of the rotation in the protected state?
   whole()    H, S or T on every qubit: is the state still protected?
   merge()    two boards side by side and one column between them (21 qubits, 2 097 152 amplitudes): measure the new squares, then split again. What did we learn, and what stayed?
   rounds()   readouts that lie: how often is the joint result wrong after one, three, five ... rounds?
   cnot()     the CNOT from two joint measurements and one helper board, on the logical amplitudes"""
import numpy as np
RNG = np.random.default_rng


def squares(R, C):                                                             # all squares of a board of R rows and C columns: (kind, qubits)
    out = []
    for r in range(-1, R):
        for c in range(-1, C):
            q = [(a, b) for a in (r, r + 1) for b in (c, c + 1) if 0 <= a < R and 0 <= b < C]; kind = 'X' if (r + c) % 2 == 0 else 'Z'
            if len(q) == 4 or (len(q) == 2 and ((r in (-1, R - 1)) and kind == 'X' or (c in (-1, C - 1)) and kind == 'Z')): out.append((kind, tuple(q)))
    return out


class State:                                                                   # n qubits by all amplitudes; an operator is a kind (X or Z) and a set of qubits
    def __init__(s, n, v=None): s.n, s.i = n, np.arange(2 ** n); s.v = np.zeros(2 ** n, complex) if v is None else v.astype(complex); s.v[0] = 1 if v is None else s.v[0]
    def mask(s, q): return sum(1 << (s.n - 1 - j) for j in q)
    def op(s, kind, q):
        m = s.mask(q)
        return s.v[s.i ^ m] if kind == 'X' else s.v * (1 - 2. * (np.bitwise_count(s.i & m) & 1))
    def mean(s, kind, q): return float(np.vdot(s.v, s.op(kind, q)).real)
    def measure(s, kind, q, g, want=None):                                     # the result is drawn with its probability (or wanted); the state is projected
        w = s.op(kind, q); p = (1 + np.vdot(s.v, w).real) / 2; o = want if want else (1 if g.random() < p else -1); s.v = (s.v + o * w) / 2; s.v /= np.linalg.norm(s.v); return o


SQ = squares(3, 3); Q9 = lambda q: [r * 3 + c for r, c in q]; COL, ROW = [0, 3, 6], [0, 1, 2]     # X on a column and Z on a row change the protected state
def code():                                                                    # the protected 0 and 1 of one board: project 000000000 on the blue squares, then X on a column
    s = State(9); [s.measure(k, Q9(q), None, 1) for k, q in SQ if k == 'X']; z = s.v.copy(); return z, State(9, z).op('X', COL)


def rotate(angles=(2, 5, 10, 20, 30, 45)):
    z, o = code(); i = np.arange(512); up = 9 - 2 * np.bitwise_count(i).astype(int); out = []
    for d in angles:
        t = np.radians(d); D = np.exp(-.5j * t * up); s = State(9, D * (z + o) / np.sqrt(2)); p = 1.
        for k, q in SQ: p *= (1 + s.mean(k, Q9(q))) / 2; s.measure(k, Q9(q), None, 1)
        a, b = np.vdot(z, s.v), np.vdot(o, s.v); out.append([d, abs(float(np.degrees(np.angle(b / a)))), p, float(abs(a) ** 2 + abs(b) ** 2)])
    return out


def whole():
    z, o = code(); H = np.array([[1, 1], [1, -1]]) / np.sqrt(2); G = {'H': H, 'S': np.diag([1, 1j]), 'T': np.diag([1, np.exp(.25j * np.pi)])}; out = {}
    for n, U in G.items():
        v = (.6 * z + .8 * o).reshape((2,) * 9).astype(complex)
        for j in range(9): v = np.moveaxis(np.tensordot(U, v, (1, j)), 0, j)
        s = State(9, v.reshape(-1)); m = [s.mean(k, Q9(q)) for k, q in SQ]; out[n] = {'squares': m, 'kinds': [k for k, _ in SQ]}
    return out


def merge(seed=1, a=(.6, .8), b=(np.sqrt(.3), 1j * np.sqrt(.7)), flip=None):
    g = RNG(seed); n = 21; pos = lambda q, shift=0: [r * 7 + c + shift for r, c in q]; z, o = code(); A, B = a[0] * z + a[1] * o, b[0] * z + b[1] * o
    v = np.outer(A, B).reshape((2,) * 18)      # boards one after the other: 9 + 9 qubits
    v = np.tensordot(v, np.eye(8)[0].reshape(2, 2, 2), 0)                                  # three new qubits, all 0
    order = [None] * n
    for r in range(3):
        for c in range(3): order[r * 7 + c] = r * 3 + c; order[r * 7 + 4 + c] = 9 + r * 3 + c
        order[r * 7 + 3] = 18 + r
    s = State(n, np.transpose(v, order).reshape(-1)); X1, X2 = pos([(0, 0), (1, 0), (2, 0)]), pos([(0, 6), (1, 6), (2, 6)]); Z1, Z2 = pos([(0, 0), (0, 1), (0, 2)]), pos([(0, 4), (0, 5), (0, 6)])
    before = {'X1': s.mean('X', X1), 'X2': s.mean('X', X2), 'X1X2': s.mean('X', X1 + X2), 'Z1Z2': s.mean('Z', Z1 + Z2)}
    old = [(k, tuple((r, c + d) for r, c in q)) for d in (0, 4) for k, q in SQ]; big = squares(3, 7); new = [x for x in big if x[0] == 'X' and x not in old]
    if flip is not None: s.v = s.op(*flip)
    res = [s.measure(k, pos(q), g) for k, q in new]; marks = [s.mean(k, pos(q)) for k, q in big if k == 'Z']
    joint = int(np.prod(res)); mid = {'X1X2': s.mean('X', X1 + X2), 'X1': s.mean('X', X1)}
    cut = [s.measure('Z', [r * 7 + 3], g) for r in range(3)]                     # split: read the three qubits of the seam
    after = {'X1': s.mean('X', X1), 'X1X2': s.mean('X', X1 + X2), 'Z1Z2': s.mean('Z', Z1 + Z2)}
    return {'before': before, 'new': len(new), 'results': res, 'joint': joint, 'mid': mid, 'cut': cut, 'after': after, 'zsquares': marks, 'chance+': (1 + before['X1X2']) / 2}


def rounds(q=.01, d=3, T=10 ** 6, R=(1, 3, 5, 7, 9)):
    g = RNG(3); out = []
    for r in R: e = g.binomial(r, q, (T, d + 1)) > r / 2; out.append([r, float((e.sum(1) % 2).mean())])
    return out


def cnot():                                                                    # control C, target T, helper H starts in 0: measure XX on H,T ; ZZ on C,H ; X on H ; small corrections
    g = RNG(4); worst = 0; seen = set()
    for _ in range(200):
        c, t = (lambda x: x / np.linalg.norm(x))(g.normal(size=2) + 1j * g.normal(size=2)), (lambda x: x / np.linalg.norm(x))(g.normal(size=2) + 1j * g.normal(size=2)); s = State(3, np.kron(np.kron(c, [1, 0]), t))
        m1 = s.measure('X', [1, 2], g); m2 = s.measure('Z', [0, 1], g); m3 = s.measure('X', [1], g); seen.add((m1, m2, m3))
        if m2 < 0: s.v = s.op('X', [2])
        if m1 * m3 < 0: s.v = s.op('Z', [0])
        w = np.kron(c, t).reshape(2, 2); w = np.array([w[0], w[1][::-1]]); h = np.array([1, m3]) / np.sqrt(2); worst = max(worst, 1 - abs(np.vdot(np.einsum('ab,h->ahb', w, h).reshape(-1), s.v)))
    return {'worst': float(worst), 'cases': len(seen)}


if __name__ == '__main__':                                                     # surgery.py [OUT.json]
    import json, sys, time; t = time.time(); R = {'rotate': rotate(), 'whole': whole(), 'merge': [merge(k) for k in (1, 2, 3)], 'rounds': rounds(), 'cnot': cnot()}
    for x in R['rotate']: print('every qubit %4.0f deg -> protected state %.5f deg   chance of no mark %.3f  in code %.6f' % tuple(x))
    for k, x in R['whole'].items(): print(k, [round(m, 3) for m in x['squares']], ''.join(x['kinds']))
    for x in R['merge']: print('merge: results', x['results'], 'product', x['joint'], 'X1X2 %.3f' % x['mid']['X1X2'], 'X1 before %.3f, after %.3f' % (x['before']['X1'], x['after']['X1']))
    print(R['rounds'], R['cnot'], '%.1f s' % (time.time() - t))
    if len(sys.argv) > 1: json.dump(R, open(sys.argv[1], 'w'))
