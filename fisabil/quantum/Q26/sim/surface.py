"""surface.py OUT.json [part ...] : the surface code, tested without the theorems of the lecture (Lecture 26).
The code is only a drawing: d x d qubits on the corners of a chessboard, a check on every square, half squares at the edges.
   build    the checks for d = 3, 5, 7, 9: do they commute? how many are independent? the smallest set of flips that no check sees and that is not a product of checks
   state    d = 3 with all 512 amplitudes: the state is made by measuring the checks, one or two errors are put in, the checks are measured, the state is repaired
   flips    every qubit flips with probability p, perfect measurement, the ends are joined in pairs with the smallest number of flips; d = 3, 5, 7
   count    all patterns of 2, 3, 4 flips on d = 3, 5, 7, one after the other: how many lose the state?
   lies     the measurement itself is wrong with probability q = p, ten rounds: the state is lost if we believe one round, or if we compare all rounds
   order    d = 3, the whole circuit with 8 helpers: every single fault of every gate is tried, for two orders of the four gates; do two faults look the same and need different repairs?
   show     examples for the film: flips, checks that changed, pairs
Fixed seeds: a second run gives the same numbers. numpy and networkx are needed."""
import itertools, json, sys, time
from functools import lru_cache
import networkx as nx, numpy as np
RNG = np.random.default_rng
def layout(d):
    """checks as (kind, row, column, list of qubits); qubit = row * d + column; the square (r, c) has its upper left corner at (r, c). As in Krinner et al.: X at the top left, half squares of X at the top and at the bottom, of Z at the left and at the right."""
    out = []
    for r in range(-1, d):
        for c in range(-1, d):
            q = [(a, b) for a, b in ((r, c), (r, c + 1), (r + 1, c), (r + 1, c + 1)) if 0 <= a < d and 0 <= b < d]; k = 'X' if (r + c) % 2 == 0 else 'Z'
            if len(q) == 4 or len(q) == 2 and (k == 'X') == (r in (-1, d - 1)) and (r in (-1, d - 1)) != (c in (-1, d - 1)): out.append((k, r, c, [a * d + b for a, b in q]))
    return out
def rank(rows):
    rows, r = [int(''.join(map(str, x)), 2) for x in rows], 0
    while rows:
        p = rows.pop()
        if p: r += 1; b = p.bit_length() - 1; rows = [x ^ p if x >> b & 1 else x for x in rows]
    return r
class Side:
    """the flips X and the checks Z that see them: every qubit joins two checks, or one check and an edge. The two edges (top, bottom) are the places where a row of flips can end unseen."""
    def __init__(s, d):
        s.d = d; s.L = [(r, c, q) for k, r, c, q in layout(d) if k == 'Z']; s.m = len(s.L); s.H = np.zeros((s.m, d * d), int); [s.H.__setitem__((i, q), 1) for i, (_, _, qs) in enumerate(s.L) for q in qs]
        T, U = s.m, s.m + 1; s.E = []                                          # T, U: the top and the bottom edge
        for q in range(d * d): a = list(np.flatnonzero(s.H[:, q])); s.E.append(tuple(a) if len(a) == 2 else (a[0], T if q < d else U))
        s.dist = np.full((s.m + 2, s.m + 2), 99); s.par = np.zeros((s.m + 2, s.m + 2), int); s.path = {}      # par: does the way use the first row?
        N = [[] for _ in range(s.m + 2)]
        for q, (a, b) in enumerate(s.E): N[a].append((b, q)); N[b].append((a, q))
        for a in range(s.m + 2):
            s.dist[a, a] = 0; s.path[a, a] = []; todo = [a]
            while todo:
                n = []
                for u in todo:
                    if u >= s.m and u != a: continue                           # nothing goes on behind an edge
                    for v, q in N[u]:
                        if s.dist[a, v] == 99: s.dist[a, v] = s.dist[a, u] + 1; s.path[a, v] = s.path[a, u] + [q]; s.par[a, v] = s.par[a, u] ^ (q < d); n.append(v)
                todo = n
        s.edge = np.minimum(s.dist[:s.m, T], s.dist[:s.m, U]); s.which = np.where(s.dist[:s.m, T] <= s.dist[:s.m, U], T, U)
def test_pairs(n=400):
    """the two ways to pair give the same number of flips"""
    global BIG; s, g = Side(7), RNG(1); keep = BIG
    for _ in range(n):
        y = np.flatnonzero(g.random(s.m) < .4); W, B = s.dist[np.ix_(y, y)].tolist(), s.edge[y].tolist(); c = []
        for BIG in (0, 99): c.append(sum(W[a][b] if b >= 0 else B[a] for a, b in pairs(len(y), W, B)))
        assert c[0] == c[1], c
    BIG = keep; return 'the same in %d patterns' % n
BIG = 14
def pairs(n, W, B):
    """n ends, W[i][j] = way between two of them, B[i] = way to the nearest edge: the cheapest choice, exact. Groups that cannot help each other are treated alone."""
    near = [[j for j in range(n) if j != i and W[i][j] < B[i] + B[j]] for i in range(n)]; seen, out = set(), []
    for i in range(n):
        if i in seen: continue
        g, k = [i], 0; seen.add(i)
        while k < len(g):
            for j in near[g[k]]:
                if j not in seen: seen.add(j); g.append(j)
            k += 1
        if len(g) > BIG:                                                        # a large group: Edmonds' matching; a pair is worth the flips that it saves
            G = nx.Graph(); G.add_weighted_edges_from((a, b, B[a] + B[b] - W[a][b]) for a in g for b in near[a] if a < b); M = nx.max_weight_matching(G); u = {x for e in M for x in e}; out += [tuple(e) for e in M] + [(a, -1) for a in g if a not in u]; continue
        ix = {v: a for a, v in enumerate(g)}; nb = [[ix[j] for j in near[v]] for v in g]
        @lru_cache(None)
        def best(mask):
            if not mask: return 0, None
            a = (mask & -mask).bit_length() - 1; rest = mask & ~(1 << a); c = (B[g[a]] + best(rest)[0], -1)
            for b in nb[a]:
                if rest >> b & 1:
                    e = W[g[a]][g[b]] + best(rest & ~(1 << b))[0]
                    if e < c[0]: c = (e, b)
            return c
        sys.setrecursionlimit(10000); m = (1 << len(g)) - 1
        while m:
            a, b = (m & -m).bit_length() - 1, best(m)[1]; out.append((g[a], g[b] if b >= 0 else -1)); m &= ~(1 << a)
            if b >= 0: m &= ~(1 << b)
        best.cache_clear()
    return out
def build():
    out = {}
    for d in (3, 5, 7, 9):
        L = layout(d); v = lambda q: [int(i in q) for i in range(d * d)]; X, Z = [v(q) for k, _, _, q in L if k == 'X'], [v(q) for k, _, _, q in L if k == 'Z']
        assert not (np.array(X) @ np.array(Z).T % 2).any(); s = Side(d); T, U = s.m, s.m + 1
        out[d] = {'qubits': d * d, 'checks': len(L), 'independent': rank(X) + rank(Z), 'largest': max(len(q) for _, _, _, q in L), 'distance': int(s.dist[T, U])}
        if d == 3:                                                             # every one of the 512 patterns, no use of the drawing
            H = np.array(Z); G = rank(X); w = [sum(b) for b in itertools.product((0, 1), repeat=9) if not (H @ b % 2).any() and rank(X + [list(b)]) > G]; out[d]['all patterns'] = min(w)
    return out
def state():
    d, L = 3, layout(3); i = np.arange(512); bit = [(i >> (8 - q)) & 1 for q in range(9)]; g = RNG(5)
    def act(k, qs, v):
        if k == 'X': return v[i ^ sum(1 << (8 - q) for q in qs)]
        return v * np.prod([1 - 2 * bit[q] for q in qs], axis=0)
    def measure(v, k, qs):
        a = act(k, qs, v); p = np.linalg.norm((v + a) / 2) ** 2; s = 0 if g.random() < p else 1; w = (v + (1 - 2 * s) * a) / 2; return s, w / np.linalg.norm(w)
    v = np.zeros(512, complex); th = .9; v[0], v[int('100100100', 2)] = np.cos(th), np.sin(th)      # the first column flipped or not
    first = []
    for k, _, _, q in L: s, v = measure(v, k, q); first.append(s)
    base = v; ref = np.array(first); again = []
    for k, _, _, q in L: s, v = measure(v, k, q); again.append(s)
    def syn(v): r = []; w = v; [r.append(measure(w, k, q)[0]) for k, _, _, q in L]; return tuple(np.array(r) ^ ref)
    look = {}
    for n in range(3):
        for qs in itertools.combinations(range(9), n):
            for ks in itertools.product('XYZ', repeat=n):
                w = base
                for q, k in zip(qs, ks): w = act('X', [q], act('Z', [q], w)) if k == 'Y' else act(k, [q], w)
                look.setdefault(syn(w), (qs, ks))
    good = {}
    for n in (1, 2):
        ok = tot = 0
        for qs in itertools.combinations(range(9), n):
            for ks in itertools.product('XYZ', repeat=n):
                w = base
                for q, k in zip(qs + look_get(look, syn, base, act, qs, ks)[0], ks + look_get(look, syn, base, act, qs, ks)[1]): w = act('X', [q], act('Z', [q], w)) if k == 'Y' else act(k, [q], w)
                ok += abs(base.conj() @ w) ** 2 > 1 - 1e-9; tot += 1
        good[n] = [int(ok), tot]
    return {'first': first, 'same again': bool((np.array(again) == ref).all()), 'repaired': good, 'syndromes seen': len(look)}
def look_get(look, syn, base, act, qs, ks):
    w = base
    for q, k in zip(qs, ks): w = act('X', [q], act('Z', [q], w)) if k == 'Y' else act(k, [q], w)
    return look[syn(w)]
def one(s, e):
    """flips e -> True if the state is lost after the repair"""
    y = np.flatnonzero(s.H @ e % 2); n = len(y); par = int(e[:s.d].sum()) & 1
    for a, b in pairs(n, s.dist[np.ix_(y, y)].tolist(), s.edge[y].tolist()): par ^= int(s.par[y[a], y[b]] if b >= 0 else s.par[y[a], s.which[y[a]]])
    return par
def flips(ds=(3, 5, 7), n=20000):
    out = {}
    for d in ds:
        s, g = Side(d), RNG(d); out[d] = []
        for p in (.01, .02, .03, .04, .05, .06, .07, .08, .09, .10, .11, .12, .13, .14):
            N = n * (4 if p < .045 else 1); E = (g.random((N, d * d)) < p).astype(int); out[d].append([p, sum(one(s, e) for e in E) / N, N])
    return out
def count(ds=((3, 2), (5, 3), (7, 4))):
    """no chance here: every pattern of w = (d + 1) / 2 flips is tried once; how many lose the state? and how many shortest rows of d flips from top to bottom are there?"""
    out = {}
    for d, w in ds:
        s = Side(d); n = lost = 0; ways = {i: 1 for i, a in enumerate(s.E[:d])}
        for c in itertools.combinations(range(d * d), w): e = np.zeros(d * d, int); e[list(c)] = 1; n += 1; lost += int(one(s, e))
        for r in range(1, d): ways = {q: sum(v for k, v in ways.items() if any(s.H[i, k] and s.H[i, q] for i in range(s.m))) for q in range(r * d, r * d + d)}
        out[d] = {'flips': w, 'patterns': n, 'lost': lost, 'shortest rows': sum(ways.values())}
    return out
def rounds(s, p, q, R, g, all_=True):
    """R rounds; before each, every qubit flips with p; every outcome is wrong with q; a last perfect round. all_ = compare all rounds; else believe every round by itself"""
    d = s.d; e = np.zeros(d * d, int)
    if not all_:
        for _ in range(R):
            e ^= (g.random(d * d) < p); y = (s.H @ e + (g.random(s.m) < q)) % 2; f = np.flatnonzero(y)
            for a, b in pairs(len(f), s.dist[np.ix_(f, f)].tolist(), s.edge[f].tolist()): e[s.path[f[a], f[b]] if b >= 0 else s.path[f[a], s.which[f[a]]]] ^= 1
        return one(s, e)
    old = np.zeros(s.m, int); D = []
    for t in range(R + 1):
        e ^= (g.random(d * d) < p) if t < R else np.zeros(d * d, int).astype(bool); y = (s.H @ e + ((g.random(s.m) < q) if t < R else 0)) % 2; D += [(t, i) for i in np.flatnonzero(y ^ old)]; old = y
    par = int(e[:d].sum()) & 1; t = np.array([x[0] for x in D], int); i = np.array([x[1] for x in D], int); W = (s.dist[np.ix_(i, i)] + np.abs(t[:, None] - t[None])).tolist() if D else []
    for a, b in pairs(len(D), W, s.edge[i].tolist() if D else []): par ^= int(s.par[i[a], i[b]] if b >= 0 else s.par[i[a], s.which[i[a]]])
    return par
def lies(ds=(3, 5, 7), n=5000, P=(.0025, .005, .01, .015, .02, .025, .03, .035, .04), R=10):
    out = {}
    for d in ds:
        s, g = Side(d), RNG(10 + d); out[d] = [[p, sum(rounds(s, p, p, R, g, False) for _ in range(n)) / n, sum(rounds(s, p, p, R, g) for _ in range(n)) / n] for p in P]
    return out
GOOD = {'X': (0, 1, 2, 3), 'Z': (0, 2, 1, 3)}                                  # corners: 0 upper left, 1 upper right, 2 lower left, 3 lower right. X: row after row, Z: column after column
SWAP = {'X': (0, 2, 1, 3), 'Z': (0, 1, 2, 3)}
def order(O, R=3):
    """Pauli frames through the circuit: 9 qubits 0-8, helpers 9-16. Two rounds of the circuit after a perfect start, a perfect end; every fault of every gate, helper preparation and measurement."""
    L = layout(3); steps = [[] for _ in range(4)]
    for j, (k, r, c, _) in enumerate(L):
        for t, o in enumerate(O[k]):
            a, b = r + o // 2, c + o % 2
            if 0 <= a < 3 and 0 <= b < 3: steps[t].append((9 + j, a * 3 + b) if k == 'X' else (a * 3 + b, 9 + j))      # control, target; a helper of X is prepared in + and measured in +/-
    for st in steps: assert len({q for g in st for q in g}) == 2 * len(st)     # no qubit twice in one step
    when = {frozenset(g): t for t, st in enumerate(steps) for g in st}         # two checks of different kind that share two qubits: the same one must come first on both
    for (i, A), (j, C) in itertools.product(enumerate(L), repeat=2):
        both = [q for q in A[3] if q in C[3]]
        if A[0] == 'X' and C[0] == 'Z' and both: assert len({when[frozenset((9 + i, q))] < when[frozenset((9 + j, q))] for q in both}) == 1
    kind = [k for k, *_ in L]; places = []
    for t in range(R):
        places += [('prep', t, 0, 9 + j, None) for j in range(8)] + [('idle', t, 0, q, None) for q in range(9)]
        for u in range(4): places += [('gate', t, u, a, b) for a, b in steps[u]]
        places += [('read', t, 0, 9 + j, None) for j in range(8)]
    def run(F):
        what, ft, fu, a, b, P = F; x, z = np.zeros(17, int), np.zeros(17, int); rec = np.zeros((R + 1, 8), int)
        def hit():
            for q, k in zip((a, b), P): x[q] ^= k in 'XY'; z[q] ^= k in 'ZY'
        for t in range(R):
            x[9:] = z[9:] = 0
            if what in ('prep', 'idle') and ft == t: hit()
            for u in range(4):
                for c_, t_ in steps[u]: x[t_] ^= x[c_]; z[c_] ^= z[t_]
                if what == 'gate' and ft == t and fu == u: hit()
            m = np.array([z[9 + j] if kind[j] == 'X' else x[9 + j] for j in range(8)])
            if what == 'read' and ft == t: m[a - 9] ^= 1
            rec[t] = m
        rec[R] = [(sum(z[q] for q in qs) if k == 'X' else sum(x[q] for q in qs)) % 2 for k, _, _, qs in L]; det = np.diff(np.vstack([np.zeros(8, int), rec]), axis=0) % 2
        return det, (int(x[:3].sum()) % 2, int(z[[0, 3, 6]].sum()) % 2)
    seen, bad, n = {}, [], 0
    for w, t, u, a, b in places:
        for P in ([(k,) for k in 'XYZ'] if w in ('idle', 'prep') else [('I',)] if w == 'read' else [p for p in itertools.product('IXYZ', repeat=2) if p != ('I', 'I')]):
            det, log = run((w, t, u, a, b, P)); n += 1
            for side, k in (('X', 'Z'), ('Z', 'X')):                           # flips X are seen by the checks Z, and the other way round
                key = (side, tuple(det[:, [j for j in range(8) if kind[j] == k]].ravel())); val = log[0] if side == 'X' else log[1]; seen.setdefault(key, {}).setdefault(val, []).append((w, t, u, a, b, ''.join(P)))
    clash = [v for v in seen.values() if len(v) == 2]; return {'faults': n, 'patterns': len(seen), 'clashes': len(clash), 'example': [str(clash[0][0][0]), str(clash[0][1][0])] if clash else None}
def show():
    out = []
    for d, p, seed, n in ((5, .06, 3, 6), (7, .08, 4, 10), (9, .05, 2, 8)):
        s, g = Side(d), RNG(seed)
        for _ in range(n):
            e = (g.random(d * d) < p).astype(int); y = np.flatnonzero(s.H @ e % 2); J = pairs(len(y), s.dist[np.ix_(y, y)].tolist(), s.edge[y].tolist())
            out.append({'d': d, 'e': np.flatnonzero(e).tolist(), 'y': [list(map(int, s.L[k][:2])) for k in y], 'fix': [[int(q) for q in (s.path[y[a], y[b]] if b >= 0 else s.path[y[a], s.which[y[a]]])] for a, b in J], 'lost': int(one(s, e))})
    return out
if __name__ == '__main__':
    import os; R = json.load(open(sys.argv[1])) if os.path.exists(sys.argv[1]) else {}
    for w in sys.argv[2:] or ('build', 'state', 'flips', 'count', 'lies', 'order', 'test_pairs', 'show'):
        t = time.time(); R[w] = {'good': order(GOOD), 'swapped': order(SWAP)} if w == 'order' else globals()[w](); print('%-6s %.1f s' % (w, time.time() - t), str(R[w])[:900], flush=True)
    json.dump(R, open(sys.argv[1], 'w'), default=int)
