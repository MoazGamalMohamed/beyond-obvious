"""questions.py: four calculations behind the open questions. No law of the lecture is used inside; the laws are drawn in notes/figs.py.
   bursts()   a protected bit in d copies, small independent errors, and rarely one large event that spoils many neighbours together
   codes()    the bicycle codes built from their matrices: how many protected qubits, how far apart are the qubits of one check?
   losses()   qubits that disappear: 12 protected qubits in one bicycle code of 144, or in 12 separate square boards
   waves()    optimization by interference (decoded quantum interferometry) on all amplitudes: the circuit step by step
   cats()     how large the table of amplitudes is"""
import itertools
import numpy as np
RNG = np.random.default_rng


def bursts(p=.05, g=1e-3, near=9, D=range(1, 42, 4), T=6 * 10 ** 6):             # p: error of one copy; g: chance of a large event in a round; near: how many copies it reaches (or all of them)
    r = RNG(2); out = {}
    for name, reach in (('none', 0), ('near', near), ('all', 10 ** 6)):
        out[name] = []
        for d in D:
            big = r.binomial(T, g if reach else 0); s = min(d, reach); e = np.count_nonzero(r.binomial(d, p, T - big) > d / 2)
            if big: k = 200; m = big * k; e2 = np.count_nonzero(r.binomial(s, .5, m) + r.binomial(d - s, p, m) > d / 2) / k            # every large event is repeated 200 times to see its share well
            out[name].append([d, float((e + (e2 if big else 0)) / T)])
    return {'p': p, 'g': g, 'near': near, 'rows': out, 'T': T}


def rank(M):                                                                   # rank with 1 + 1 = 0; every row is one integer
    rows = [int('0' + ''.join(map(str, r)), 2) for r in M]; k = 0
    while rows:
        a = rows.pop()
        if a: k += 1; low = a & -a; rows = [x ^ a if x & low else x for x in rows]
    return k


def bicycle(l, m, a, b):                                                       # two square matrices, each a sum of three shifts on a ring by ring
    x, y = np.kron(np.roll(np.eye(l, dtype=int), 1, 1), np.eye(m, dtype=int)), np.kron(np.eye(l, dtype=int), np.roll(np.eye(m, dtype=int), 1, 1)); P = np.linalg.matrix_power
    A, B = (P(x, a[0]) + P(y, a[1]) + P(y, a[2])) % 2, (P(y, b[0]) + P(x, b[1]) + P(x, b[2])) % 2; return np.hstack([A, B]), np.hstack([B.T, A.T])


CODES = {'72': (6, 6, (3, 1, 2), (3, 1, 2), 6), '90': (15, 3, (9, 1, 2), (0, 2, 7), 10), '144': (12, 6, (3, 1, 2), (3, 1, 2), 12), '288': (12, 12, (3, 2, 7), (3, 1, 2), 18)}      # the last number: distance d, from the paper (we check only that no smaller one is found)


def span(X, l, m):                                                             # largest step between two qubits of one check, on the l x m sheet closed into a ring by ring
    w = 0
    for r in X[:1]:
        q = [(j % (l * m) // m, j % m) for j in np.nonzero(r)[0]]
        for (a, b), (c, d) in itertools.combinations(q, 2): u, v = abs(a - c), abs(b - d); w = max(w, min(u, l - u) + min(v, m - v))
    return w


def light(X, Z, tries, r):                                                     # lightest change of the protected state found by a random search: an upper bound for the distance
    n = X.shape[1]; best = n
    for _ in range(tries):
        o = r.permutation(n); M = X[:, o].copy(); piv = []; k = 0               # all v with X v = 0: solve with a random choice of free places
        for c in range(n):
            p = np.nonzero(M[k:, c])[0]
            if len(p) == 0: continue
            p = p[0] + k; M[[k, p]] = M[[p, k]]; t = np.nonzero(M[:, c])[0]; t = t[t != k]; M[t] ^= M[k]; piv.append(c); k += 1
            if k == len(M): break
        free = [c for c in range(n) if c not in piv]; V = np.zeros((len(free), n), int); V[range(len(free)), free] = 1; V[:, piv] = M[:k][:, free].T; w = V.sum(1); inv = np.argsort(o)
        for i in np.argsort(w)[:6]:
            if w[i] < best and rank(np.vstack([Z, V[i][inv]])) > light.rz: best = int(w[i]); light.where = np.nonzero(V[i][inv])[0].tolist()
    return best


def codes(tries=30):
    out = {}; r = RNG(3)
    for name, (l, m, a, b, d) in CODES.items(): X, Z = bicycle(l, m, a, b); n = 2 * l * m; light.rz = rank(Z); out[name] = {'n': n, 'k': n - rank(X) - light.rz, 'd': d, 'agree': int(((X @ Z.T) % 2).sum()), 'touch': int(X.sum(1).max()), 'span': span(X, l, m), 'found': light(X, Z, tries, r) if n < 200 else None}; out[name]['where'] = light.where if n < 200 else []
    return out


def square(d):                                                                 # the X squares and the Z squares of a board of side d, as in lecture 31
    X, Z = [], []
    for r in range(-1, d):
        for c in range(-1, d):
            q = [a * d + b for a in (r, r + 1) for b in (c, c + 1) if 0 <= a < d and 0 <= b < d]; kind = (r + c) % 2 == 0
            if len(q) == 4 or (len(q) == 2 and ((r in (-1, d - 1)) and kind or (c in (-1, d - 1)) and not kind)): v = np.zeros(d * d, int); v[q] = 1; (X if kind else Z).append(v)
    return np.array(X), np.array(Z)


def dead(X, Z, lost):                                                          # lost places: is there a change of the protected state that lives only on them? rank(kernel of X on the lost places) against the squares of Z
    k = np.count_nonzero(lost)
    if k == 0: return False
    keep = ~lost; inside = k - rank(X[:, lost]); trivial = dead.rz[id(Z)] - rank(Z[:, keep]); return inside > trivial


def losses(E=(.1, .15, .2, .25, .3, .35, .4, .45, .5), T=1000):
    r = RNG(5); out = {'E': list(E), 'bicycle': [], 'board3': [], 'board4': []}; X, Z = bicycle(*CODES['144'][:4]); S = {d: square(d) for d in (3, 4)}; dead.rz = {id(M): rank(M) for M in (X, Z, *S[3], *S[4])}
    for e in E:
        bad = 0
        for _ in range(T): l = r.random(144) < e; bad += dead(X, Z, l) or dead(Z, X, l)
        out['bicycle'].append(bad / T)
        for d in (3, 4):                                                       # one board exactly, by all patterns for d = 3, by many draws for d = 4; twelve boards are independent
            a, b = S[d]; t = 4 * T; f = sum(bool(dead(a, b, l) or dead(b, a, l)) for l in (r.random((t, d * d)) < e)) / t; out[f'board{d}'].append(1 - (1 - f) ** 12)
    out['qubits'] = {'bicycle': 144, 'board3': 108, 'board4': 192}; return out


def waves(p=11, n=6, r=5, seed=7):                                             # m = p - 1 conditions on a polynomial with n coefficients: its value at the point i should lie in a set of r allowed values
    g = RNG(seed); m = p - 1; pts = np.arange(1, p); F = np.array([g.permutation(p)[:r] for _ in pts]); ok = np.zeros((m, p)); ok[np.arange(m)[:, None], F] = 1
    N = p ** n; X = np.indices((p,) * n).reshape(n, -1); score = np.zeros(N, int)
    for i, t in enumerate(pts): score += ok[i][sum(X[j] * pow(int(t), j, p) for j in range(n)) % p].astype(int)
    f = ok - r / p; f /= np.linalg.norm(f, axis=1)[:, None]; ft = np.array([[sum(f[i, v] * np.exp(2j * np.pi * v * y / p) for v in range(p)) / np.sqrt(p) for y in range(p)] for i in range(m)]); L = n // 2          # L errors can be decoded
    out = {'p': p, 'n': n, 'm': m, 'r': r, 'rows': [], 'random': [float(np.mean(score)), np.bincount(score, minlength=m + 1).tolist()], 'best': int(score.max())}
    for l in range(L + 1):
        amps = np.zeros((l + 1, N), complex); clash = 0                         # patterns made of k waves; their best weights w come from the largest eigenvalue: the largest mean score
        for k in range(l + 1):
            seen = {}
            for places in itertools.combinations(range(m), k):
                vals = np.array(list(itertools.product(range(1, p), repeat=k)), int).reshape((p - 1) ** k, k); am = np.ones(len(vals), complex); idx = np.zeros(len(vals), int)
                for c, i in enumerate(places): am = am * ft[i][vals[:, c]]
                for j in range(n): s = np.zeros(len(vals), int); [s.__iadd__(vals[:, c] * pow(int(pts[i]), j, p)) for c, i in enumerate(places)]; idx = idx * p + s % p
                clash += np.count_nonzero(amps[k][idx]); amps[k][idx] += am     # the helper register "which waves" is erased by decoding: every sum of waves has its own place, so there is no clash
        out_k = [np.fft.fftn(amps[k].reshape((p,) * n), norm='ortho').reshape(-1) for k in range(l + 1)]
        G = np.array([[np.vdot(a, b).real for b in out_k] for a in out_k]); H = np.array([[np.vdot(a, score * b).real for b in out_k] for a in out_k]); W = np.linalg.inv(np.linalg.cholesky(G)); ev, U = np.linalg.eigh(W @ H @ W.T); w = W.T @ U[:, -1]
        P = np.abs(sum(c * a for c, a in zip(w, out_k))) ** 2; out['rows'].append([l, float(P @ score), np.bincount(score, P, m + 1).tolist(), int(clash)])
    out['not erased'] = float(np.full(N, 1 / N) @ score)                       # helper not erased: single waves do not add, and one wave alone has the same size at every x
    out['ordinary'] = n + (m - n) * r / p; return out                          # an ordinary computer: fix n conditions by interpolation, the others are luck


def cats(): return {'table': [[n, float(n * np.log10(2)), float(16 * 2. ** n)] for n in (10, 20, 30, 50, 100, 120, 266, 300)]}


if __name__ == '__main__':                                                     # questions.py [OUT.json]
    import json, sys, time; R = {}
    for f in (bursts, codes, losses, waves, cats): t = time.time(); R[f.__name__] = f(); print(f.__name__, '%.1f s' % (time.time() - t), json.dumps(R[f.__name__], default=float)[:1500], flush=True)
    if len(sys.argv) > 1: json.dump(R, open(sys.argv[1], 'w'), default=float)
