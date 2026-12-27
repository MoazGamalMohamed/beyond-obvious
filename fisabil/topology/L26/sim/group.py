"""group.py OUT.json : which turns can be made by exchanges alone, and what one more turn would give

An exchange of the neighbours k and k + 1 changes the halves g_k -> - g_{k+1}, g_{k+1} -> g_k and leaves the others: a permutation with signs. That is all this program knows.
order     number of different maps for 4, 6 and 8 halves; formula 2^{2n - 1} (2n)!
qubits    the same maps seen from the information (even products of halves, total parity fixed): 24, 11520, ... beside the number of all maps that send every product of halves to a product of halves (the Clifford group)
words     the 24 positions of one arrow and the shortest braids that reach them
rule      B1 B2 B1 = B2 B1 B2, order matters, eight exchanges give one; matrices of one qubit
long      an ordinary computer follows a braid of 1000 halves and 10^6 exchanges
eighth    the turns that become possible with k eighth turns about z between the braids, and the distance from an arbitrary turn to the nearest possible one"""
import json, sys, time
from itertools import combinations
import numpy as np
from sympy.combinatorics import Permutation, PermutationGroup


def halves_group(m):
    """exchanges as permutations of the 2 m points +g_1 ... +g_m, -g_1 ... -g_m"""
    G = []
    for k in range(m - 1): p = list(range(2 * m)); p[k], p[k + 1] = k + 1 + m, k; p[k + m], p[k + 1 + m] = k + 1, k + m; G.append(Permutation(p))
    return PermutationGroup(G).order()


def info_group(m):
    """the same exchanges as permutations of +-(even products of halves), where a product and its complement are the same (total parity fixed)"""
    full = frozenset(range(m)); S = [frozenset(c) for q in range(2, m // 2 + 1, 2) for c in combinations(range(m), q)]; S = [s for s in S if len(s) < m // 2 or 0 in s]; ix = {s: i for i, s in enumerate(S)}; N = len(S)

    def sort(word):
        """product of halves in the given order -> (sign, set)"""
        w, s = list(word), 1
        for i in range(len(w)):
            for j in range(len(w) - 1 - i):
                if w[j] > w[j + 1]: w[j], w[j + 1] = w[j + 1], w[j]; s = -s
        return s, frozenset(w)

    def norm(s, x):
        """a product and its complement c are the same up to a sign: g_x g_c = t g_1 ... g_m, and g_1 ... g_m is a fixed number that drops out"""
        if x in ix: return s, x
        c = full - x; return s * sort(sorted(x) + sorted(c))[0] * (-1) ** (len(c) // 2), c
    G = []
    for k in range(m - 1):
        P = [0] * (2 * N)
        for s, i in ix.items():
            w = sorted(s); sg = 1
            for u, v in enumerate(w):
                if v == k: w[u] = k + 1; sg = -sg
                elif v == k + 1: w[u] = k
            a, x = sort(w); a, x = norm(a * sg, x); j = ix[x]; P[i], P[i + N] = (j, j + N) if a > 0 else (j + N, j)
        G.append(Permutation(P))
    return N, PermutationGroup(G).order()


Z, X, Y = np.diag([1, -1]).astype(complex), np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]); B1, B2 = (np.eye(2) + 1j * Z) / 2 ** .5, (np.eye(2) + 1j * X) / 2 ** .5   # exp(pi/4 g1 g2), g1 g2 = i Z; g2 g3 = i X


def turn(U): return np.array([[(P @ U @ Q @ U.conj().T).trace().real / 2 for Q in (X, Y, Z)] for P in (X, Y, Z)])


if __name__ == '__main__':
    R = {'order': {}, 'info': {}}
    for m in (4, 6, 8):
        f = 2 ** (m - 1) * int(np.prod(range(1, m + 1))); o = halves_group(m); N, q = info_group(m); n = m // 2 - 1; cl = 2 ** (n * n + 2 * n) * int(np.prod([4 ** j - 1 for j in range(1, n + 1)]))
        R['order'][m] = o; R['info'][m] = dict(products=N, braids=q, all=cl); print('%d halves: %d maps (formula %d); information of %d qubit(s): %d products, %d different turns by braids, %d in the Clifford group' % (m, o, f, n, N, q, cl)); assert o == f
    seen, todo = {}, [('', np.eye(3))]; T = {'1': turn(B1), '2': turn(B2)}; T['A'], T['B'] = T['1'].T, T['2'].T                          # A, B: exchanges the other way
    while todo:
        w, M = todo.pop(0); k = tuple(M.round().astype(int).ravel())
        if k not in seen: seen[k] = w; todo += [(w + c, T[c] @ M) for c in '12AB']
    L = [len(w) for w in seen.values()]; R['words'] = dict(number=len(seen), by_length=[L.count(i) for i in range(max(L) + 1)], words=list(seen.values())); print('positions of the arrow:', len(seen), 'by the length of the shortest braid:', R['words']['by_length'])
    e = lambda A, B: float(abs(A - B).max()); I = np.eye(2); P4 = np.linalg.matrix_power
    R['rule'] = dict(yang_baxter=e(B1 @ B2 @ B1, B2 @ B1 @ B2), order=e(B1 @ B2, B2 @ B1), eight=e(P4(B1, 8), I), four=e(turn(P4(B2, 4)), np.eye(3)), two=e(turn(P4(B2, 2)), turn(X))); print('B1 B2 B1 - B2 B1 B2: %.0e;  B1 B2 - B2 B1: %.2f;  B^8 - 1: %.0e;  arrow after four exchanges - before: %.0e;  two exchanges - NOT: %.0e' % tuple(R['rule'].values()))
    t = time.time(); rng = np.random.default_rng(1); n = 1000; g = list(range(1, n + 1))
    for k in rng.integers(0, n - 1, 10 ** 6).tolist(): g[k], g[k + 1] = g[k + 1], -g[k]
    R['long'] = dict(halves=n, exchanges=10 ** 6, seconds=round(time.time() - t, 2)); print('a braid of 10^6 exchanges of 1000 halves followed in %.2f s' % (time.time() - t))
    # eighth turns
    quat = lambda U: (lambda V: np.array([V[0, 0].real, -V[0, 1].imag, -V[0, 1].real, -V[0, 0].imag]))(U / np.sqrt(np.linalg.det(U) + 0j)); C = []; seenq = set(); todo = [np.eye(2, dtype=complex)]

    def key(q): q = np.round(q, 6) + 0.; i = np.flatnonzero(abs(q) > 1e-5)[0]; return tuple((q * np.sign(q[i])).tolist())
    while todo:
        U = todo.pop(); k = key(quat(U))
        if k not in seenq: seenq.add(k); C.append(U); todo += [B1 @ U, B2 @ U]
    T8 = np.diag([np.exp(-1j * np.pi / 8), np.exp(1j * np.pi / 8)]); level, allq, D = C, {key(quat(U)) for U in C}, []; rng = np.random.default_rng(3); tq = rng.normal(size=(20000, 4)); tq /= np.linalg.norm(tq, axis=1)[:, None]
    for k in range(9):
        Q = np.array(list(allq)); best = np.zeros(len(tq))
        for i in range(0, len(Q), 2000): best = np.maximum(best, abs(tq @ Q[i:i + 2000].T).max(1))
        a = np.degrees(2 * np.arccos(np.clip(best, 0, 1))); D.append([k, len(allq), float(a.max()), float(np.median(a))]); print('%d eighth turns: %d turns (formula %d), an arbitrary turn is at most %.1f, in the middle %.1f degrees away' % (k, len(allq), 24 * (3 * 2 ** k - 2), a.max(), np.median(a)))
        new = []
        for U in level:
            V0 = T8 @ U
            for c in C:
                V = c @ V0; q = key(quat(V))
                if q not in allq: allq.add(q); new.append(V)
        level = new
    R['eighth'] = D; json.dump(R, open(sys.argv[1], 'w'))
