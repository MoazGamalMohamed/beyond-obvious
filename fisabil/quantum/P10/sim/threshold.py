"""threshold.py OUT.json [part ...] : where the surface code starts to win, found without the theorem of the lecture (Lecture 27).
The code is only a drawing: d x d qubits on the corners of a chessboard, a check on every square, half squares at the edges (as in Lecture 26). Flips X, seen by the checks Z.
   chains   counts, one by one, the chains that cross the board (d = 3, 5, 7) by length, next to the number d 3^(l-1) that the proof uses
   perfect  every qubit flips with probability p, the readout is perfect; boards up to d = 17
   rounds   the readout is wrong with probability p too, d rounds
   circuit  the whole circuit: every gate, every preparation, every readout and every waiting qubit fails with probability p, 2 d rounds. The map "which failure lights which marks" is found by trying every single failure once
   show     examples for the drawings: chains that cross the board of seven, random flips on the board of seventeen with the chosen correction
   check    the pairs of PyMatching against the exact pairing by trying all ways, on 300 small cases
Symbols: p probability of a failure, p_L probability that the state is lost, eps = error of the logical qubit in one round, Lambda = eps(d) / eps(d + 2).
Fixed seeds: a second run gives the same numbers. Needs numpy and pymatching (free, github.com/oscarhiggott/PyMatching)."""
import json, os, sys, time
from functools import lru_cache
from multiprocessing import Pool
import numpy as np, pymatching
RNG = np.random.default_rng
ORDER = {'X': (0, 1, 2, 3), 'Z': (0, 2, 1, 3)}                                 # corners: 0 upper left, 1 upper right, 2 lower left, 3 lower right (the good order of Lecture 26)


def layout(d):
    """checks as (kind, row, column, qubits); qubit = row * d + column"""
    out = []
    for r in range(-1, d):
        for c in range(-1, d):
            q = [a * d + b for a, b in ((r, c), (r, c + 1), (r + 1, c), (r + 1, c + 1)) if 0 <= a < d and 0 <= b < d]; k = 'X' if (r + c) % 2 == 0 else 'Z'
            if len(q) == 4 or len(q) == 2 and (k == 'X') == (r in (-1, d - 1)) and (r in (-1, d - 1)) != (c in (-1, d - 1)): out.append((k, r, c, q))
    return out


def ends(d):
    """every qubit joins two checks Z, or one check and the top (T) or the bottom (U)"""
    Z = [q for k, _, _, q in layout(d) if k == 'Z']; at = [[i for i, q in enumerate(Z) if j in q] for j in range(d * d)]
    return len(Z), [tuple(a) if len(a) == 2 else (a[0], 'T' if j < d else 'U') for j, a in enumerate(at)]


def chains():
    out = {}
    for d in (3, 5, 7):
        m, E = ends(d); N = [[] for _ in range(m)]; start, n = [], {}
        for a, b in E:
            if b == 'T': start.append(a); N[a].append('T')
            elif b == 'U': N[a].append('U')
            else: N[a].append(b); N[b].append(a)
        top = {3: 9, 5: 15, 7: 15}[d]

        def go(v, seen, l):                                                    # l = qubits used so far
            if l >= top: return
            for w in N[v]:
                if w == 'U': n[l + 1] = n.get(l + 1, 0) + 1
                elif w != 'T' and w not in seen: go(w, seen | {w}, l + 1)
        for s in start: go(s, {s}, 1)
        out[d] = [[l, n[l], d * 3 ** (l - 1)] for l in sorted(n)]
    return out


def matcher(m, E, w=None):
    """a graph of m marks; E = pairs (a, b) or (a, 'T' or 'U'); the second edge carries the question "is the top row crossed?" """
    M = pymatching.Matching()
    for i, (a, b) in enumerate(E):                                             # two qubits of one check at the same edge: either one is as good, the first is kept
        k = {'weight': 1. if w is None else w[i], 'fault_ids': {i}}
        M.add_boundary_edge(a, merge_strategy='keep-original', **k) if isinstance(b, str) else M.add_edge(a, b, **k)
    return M


def job(a):
    kind, d, p, n, seed = a; g = RNG(seed); m, E = ends(d); H = np.zeros((m, d * d), np.uint8)
    for j, e in enumerate(E):
        for v in e:
            if not isinstance(v, str): H[v, j] = 1
    if kind == 'perfect':
        M = matcher(m, E); lost = 0
        for k in range(0, n, 5000):
            e = (g.random((min(5000, n - k), d * d)) < p).astype(np.uint8); f = M.decode_batch(e @ H.T % 2); lost += int(((e ^ f)[:, :d].sum(1) % 2).sum())
        return [p, lost / n, n]
    R = d; S = [((t * m + a, t * m + b) if not isinstance(b, str) else (t * m + a, b)) for t in range(R) for a, b in E]; S += [(t * m + a, (t + 1) * m + a) for t in range(R) for a in range(m)]; M = matcher((R + 1) * m, S); lost = 0
    for k in range(0, n, 2000):
        N = min(2000, n - k); e = np.cumsum(g.random((N, R, d * d)) < p, 1) % 2; y = e @ H.T % 2; y = np.concatenate([(y + (g.random(y.shape) < p)) % 2, y[:, -1:]], 1); D = np.diff(np.concatenate([np.zeros((N, 1, m), int), y], 1), axis=1) % 2
        f = M.decode_batch(D.reshape(N, -1).astype(np.uint8))[:, :R * d * d].reshape(N, R, d * d).sum(1) % 2; lost += int(((e[:, -1] + f)[:, :d].sum(1) % 2).sum())
    return [p, lost / n, n]


class Circuit:
    """d x d qubits and one helper for every check; Pauli frames for many runs at once. Marks: checks Z only."""
    def __init__(s, d, R):
        s.d, s.R, s.L = d, R, layout(d); s.n = d * d; s.N = s.n + len(s.L); s.steps = [([], []) for _ in range(4)]
        for j, (k, r, c, _) in enumerate(s.L):
            for t, o in enumerate(ORDER[k]):
                a, b = r + o // 2, c + o % 2
                if 0 <= a < d and 0 <= b < d: u, v = (s.n + j, a * d + b) if k == 'X' else (a * d + b, s.n + j); s.steps[t][0].append(u); s.steps[t][1].append(v)
        s.z = [j for j, c in enumerate(s.L) if c[0] == 'Z']; s.x = [j for j, c in enumerate(s.L) if c[0] == 'X']; s.steps = [(np.array(a), np.array(b)) for a, b in s.steps]
        s.places = [(what, t, u, i) for t in range(R) for what, u, k in [('wait', 0, s.n), ('prep', 0, len(s.L))] + [('gate', u, len(s.steps[u][0])) for u in range(4)] + [('read', 0, len(s.L))] for i in range(k)]

    def run(s, N, hit):
        """hit(what, round, step, count) -> (shots, places, kind): kind 1, 2, 3 = X, Y, Z for one qubit; 1 ... 15 = pairs"""
        d, n = s.d, s.n; x, z = np.zeros((N, s.N), bool), np.zeros((N, s.N), bool); rec = np.zeros((N, s.R + 1, len(s.z)), bool); zq = n + np.array(s.z); xq = n + np.array(s.x)
        def one(q, h): a, i, k = h; x[a, q[i]] ^= (k == 1) | (k == 2); z[a, q[i]] ^= (k == 2) | (k == 3)
        allq = np.arange(s.N)
        for t in range(s.R):
            x[:, n:] = z[:, n:] = False; one(allq[:n], hit('wait', t, 0, n)); a, i, k = hit('prep', t, 0, len(s.L)); isz = np.isin(i, s.z); x[a[isz], n + i[isz]] ^= True; z[a[~isz], n + i[~isz]] ^= True
            for u, (c, g) in enumerate(s.steps):
                x[:, g] ^= x[:, c]; z[:, c] ^= z[:, g]; a, i, k = hit('gate', t, u, len(c)); one(c, (a, i, k // 4)); one(g, (a, i, k % 4))
            rec[:, t] = x[:, zq]; a, i, k = hit('read', t, 0, len(s.L)); w = {j: q for q, j in enumerate(s.z)}; keep = np.isin(i, s.z); np.logical_xor.at(rec, (a[keep], t, np.array([w[j] for j in i[keep]], int)), True)
        for q, j in enumerate(s.z): rec[:, s.R, q] = np.logical_xor.reduce(x[:, s.L[j][3]], 1)
        D = rec.copy(); D[:, 1:] ^= rec[:, :-1]; return D.reshape(N, -1), np.logical_xor.reduce(x[:, :d], 1)

    def map(s):
        """every single failure tried once: [(marks, state changed?, share of p)], joined where the marks are the same"""
        F = [(*pl, k, {'wait': 3, 'prep': 1, 'gate': 15, 'read': 1}[pl[0]]) for pl in s.places for k in range(1, {'wait': 4, 'prep': 2, 'gate': 16, 'read': 2}[pl[0]])]; T = {}
        for a, (w, t, u, i, k, _) in enumerate(F): T.setdefault((w, t, u), []).append((a, i, k))
        out = {}; B = 20000
        for b in range(0, len(F), B):
            def hit(w, t, u, n): v = np.array([(a - b, i, k) for a, i, k in T.get((w, t, u), []) if b <= a < b + B], int).reshape(-1, 3); return v[:, 0], v[:, 1], v[:, 2]
            D, L = s.run(min(B, len(F) - b), hit)
            for r in range(len(D)):
                y = tuple(np.flatnonzero(D[r]))
                if y or L[r]: out.setdefault(y, {}).setdefault(bool(L[r]), {}).setdefault(F[b + r][5], []).append(1)
        return {y: {l: [(c, len(v)) for c, v in q.items()] for l, q in o.items()} for y, o in out.items()}, len(F)


def shots(d, R, p, n, seed, C=None, mp=None):
    C = C or Circuit(d, R); mp = mp or C.map()[0]; g = RNG(seed); m = (R + 1) * len(C.z); M = pymatching.Matching(); two = 0
    for y, o in mp.items():
        if len(y) not in (1, 2): two += 1; continue
        P = {l: .5 * (1 - np.prod([(1 - 2 * p / c) ** k for c, k in q])) for l, q in o.items()}; l = max(P, key=P.get); e = P[l]; k = {'weight': float(np.log((1 - e) / e)), 'fault_ids': {0} if l else set()}
        M.add_edge(*map(int, y), **k) if len(y) == 2 else M.add_boundary_edge(int(y[0]), **k)
    M.ensure_num_fault_ids(1); lost = 0
    def hit(w, t, u, k):
        a, i = np.nonzero(g.random((N, k)) < p); return a, i, g.integers(1, {'wait': 4, 'prep': 2, 'gate': 16, 'read': 2}[w], len(a))
    for b in range(0, n, 4000): N = min(4000, n - b); D, L = C.run(N, hit); lost += int((M.decode_batch(D.astype(np.uint8))[:, 0].astype(bool) ^ L).sum())
    return lost / n, two


def cjob(a):
    d, p, n, seed = a; R = 2 * d; P, two = shots(d, R, p, n, seed); return [p, P, n, .5 * (1 - (1 - 2 * P) ** (1 / R)), two]


def table(f, jobs, keys):
    with Pool(4) as pool: r = pool.map(f, jobs, chunksize=1)
    out = {}
    for k, v in zip(keys, r): out.setdefault(k, []).append(v)
    return out


def perfect():
    J = [('perfect', d, p, 200000, 100 * d + i) for d in (3, 5, 9, 13, 17) for i, p in enumerate((.02, .04, .06, .07, .08, .09, .095, .1, .105, .11, .12, .13, .14))]; return table(job, J, [j[1] for j in J])


def rounds():
    J = [('rounds', d, p, 100000, 700 * d + i) for d in (3, 5, 7, 9, 11) for i, p in enumerate((.01, .015, .02, .025, .0275, .03, .0325, .035, .04))]; return table(job, J, [j[1] for j in J])


def circuit():
    J = [(d, p, 8 * n * k, 9000 * d + i) for d, k in ((9, 1), (7, 2), (5, 4), (3, 4)) for i, (p, n) in enumerate(((.002, 40000), (.003, 40000), (.004, 20000), (.005, 10000), (.006, 8000), (.007, 8000), (.008, 6000), (.009, 6000), (.01, 6000), (.012, 5000)))]; return table(cjob, J, [j[0] for j in J])


def pairs_exact(n, W, B):
    @lru_cache(None)
    def f(S):
        if not S: return 0
        a = (S & -S).bit_length() - 1; S ^= 1 << a; return min([B[a] + f(S)] + [W[a][b] + f(S ^ 1 << b) for b in range(a + 1, n) if S >> b & 1])
    return f((1 << n) - 1)


def check():
    d = 7; m, E = ends(d); M = matcher(m, E); D = np.full((m, m), 99); np.fill_diagonal(D, 0); B = np.full(m, 99); g = RNG(5); same = n = 0
    for a, b in E:
        if isinstance(b, str): B[a] = 1
        else: D[a, b] = D[b, a] = 1
    for k in range(m): D = np.minimum(D, D[:, k:k + 1] + D[k:k + 1])
    B = (D + B).min(1)
    while n < 300:
        e = g.random(d * d) < .08; y = np.zeros(m, np.uint8)
        for j in np.flatnonzero(e):
            for v in E[j]:
                if not isinstance(v, str): y[v] ^= 1
        i = np.flatnonzero(y)
        if 0 < len(i) <= 12: n += 1; same += int(M.decode(y).sum() == pairs_exact(len(i), D[np.ix_(i, i)].tolist(), B[i].tolist()))
    return [same, n]


def show():
    d = 7; m, E = ends(d); g = RNG(27); N = [[] for _ in range(m)]
    for q, (a, b) in enumerate(E):
        if isinstance(b, str): N[a].append((b, q))
        else: N[a].append((b, q)); N[b].append((a, q))
    ways = {}
    while len(ways) < 14:                                                      # random walks over the Z squares that never use a square twice
        q0 = int(g.integers(d)); v = E[q0][0]; seen, W = {v}, [q0]
        while True:
            o = [(w, q) for w, q in N[v] if q != W[-1] and w != 'T' and w not in seen]
            if not o or len(W) > 13: break
            w, q = o[int(g.integers(len(o)))]; W.append(q)
            if w == 'U': ways[tuple(W)] = 1; break
            seen.add(w); v = w
    out = {'ways': sorted(map(list, ways), key=len), 'big': []}; d = 17; m, E = ends(d); M = matcher(m, E); Z = [c for c in layout(d) if c[0] == 'Z']
    for p, want in ((.05, 0), (.14, 1)):                                       # below and above the crossing: one example in which the state survives, one in which it is lost
        while True:
            e = g.random(d * d) < p; y = np.zeros(m, np.uint8)
            for j in np.flatnonzero(e):
                for v in E[j]:
                    if not isinstance(v, str): y[v] ^= 1
            f = M.decode(y)
            if int((e ^ f)[:d].sum() % 2) == want: break
        out['big'].append({'p': p, 'e': np.flatnonzero(e).tolist(), 'y': [Z[i][1:3] for i in np.flatnonzero(y)], 'fix': np.flatnonzero(f).tolist(), 'lost': int(((e ^ f)[:d]).sum() % 2)})
    return out


PARTS = ('chains', 'check', 'perfect', 'rounds', 'circuit', 'show')
if __name__ == '__main__':
    R = json.load(open(sys.argv[1])) if os.path.exists(sys.argv[1]) else {}
    for w in sys.argv[2:] or PARTS:
        t = time.time(); R[w] = globals()[w](); print('%-8s %.1f s' % (w, time.time() - t), str(R[w])[:1500], flush=True); json.dump(R, open(sys.argv[1], 'w'), default=lambda v: v.item())
