"""problems.py OUT.json : the answers of the problems of Lecture 30, each found a second time without the formula of the solution (matrices, counting all cases, counting independent rules)."""
import itertools
import json
import math
import os
import sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from haldane import ham, low

E, H = 1.602176634e-19, 6.62607015e-34


def rank(rows):
    """number of independent rows of zeros and ones; every row is an integer whose bits are the entries"""
    piv = {}
    for r in rows:
        while r:
            h = r.bit_length() - 1
            if h in piv: r ^= piv[h]
            else: piv[h] = r; break
    return len(piv)


def lowest(edges, faces):
    """number of lowest states of the string model on a closed surface: qubits minus independent rules. edges: pairs of nodes; faces: lists of edge numbers"""
    nodes = {a for e in edges for a in e}; z = [sum(1 << k for k, e in enumerate(edges) if e[0] == v or e[1] == v) for v in nodes]; return 2 ** (len(edges) - rank(z) - rank([sum(1 << k for k in f) for f in faces]))


def torus(L):
    n = lambda x, y: (y % L) * L + x % L; e = []; f = []
    for y in range(L):
        for x in range(L): e += [(n(x, y), n(x + 1, y)), (n(x, y), n(x, y + 1))]
    for y in range(L):
        for x in range(L): f.append([2 * n(x, y), 2 * n(x, y + 1), 2 * n(x, y) + 1, 2 * n(x + 1, y) + 1])
    return e, f


def double(L):
    """two tori, a square cut out of each, glued along its four edges: a surface with two holes"""
    e, f = torus(L); cut = f[0]; m = len(e); N = L * L; same_node = {v + N: v for k in cut for v in e[k]}; keep = [k for k in range(m) if k not in cut]; new = {k: m + i for i, k in enumerate(keep)}; new.update({k: k for k in cut}); g = lambda v: same_node.get(v + N, v + N)
    return e + [(g(e[k][0]), g(e[k][1])) for k in keep], f[1:] + [[new[k] for k in q] for q in f[1:]]


def cube():
    p = list(itertools.product((0, 1), repeat=3)); e = [(a, b) for a, b in itertools.combinations(range(8), 2) if sum(u != w for u, w in zip(p[a], p[b])) == 1]
    return e, [[k for k, (a, b) in enumerate(e) if p[a][ax] == p[b][ax] == s] for ax in range(3) for s in (0, 1)]


def entropy(size, nodes):
    """entropy in ln 2 of all edges that touch the given nodes, in one lowest state on a size x size torus: rank of the rules cut to the patch, minus its qubits"""
    e, f = torus(size); region = {k for k, (a, b) in enumerate(e) if a in nodes or b in nodes}; z = [[k for k, q in enumerate(e) if v in q] for v in range(size * size)] + [[2 * y * size for y in range(size)], [2 * x + 1 for x in range(size)]]; c = lambda rows: rank([sum(1 << k for k in r if k in region) for r in rows]); around = {v for k in region for v in e[k]} - set(nodes); return len(around), c(z) + c(f) - len(region)


def fuse(n):
    """ways to join n particles of the golden kind, by writing out every chain of results; returns (ends in nothing, ends in one)"""
    now = [1]
    for _ in range(n - 1): now = [r for q in now for r in ((1,) if q == 0 else (0, 1))]
    return now.count(0), now.count(1)


if __name__ == '__main__':
    R = {}
    R['cluster'] = [[n, (n * n / 5) % 2] for n in range(1, 6)]                                              # n quasiholes together at nu = 1/5: every one of the first passes every one of the second
    w = np.exp(4j * np.pi / 5); T1, T2 = np.diag(w ** np.arange(5)), np.roll(np.eye(5), 1, 0); R['matrices'] = dict(miss=float(abs(T1 @ T2 - w * T2 @ T1).max()), values=len(np.unique(np.round(np.linalg.eigvals(T1), 9))))
    R['current'] = [[f, [round(math.cos(f - 2 * math.pi * n / 3), 3) for n in range(6)]] for f in (0., math.pi / 2)]
    X, Z = np.array([[0, 1], [1, 0]]), np.diag([1, -1]); loop = lambda a, b: int(round((np.linalg.multi_dot([a, b, np.linalg.inv(a), np.linalg.inv(b)]))[0, 0]))
    e1, m1 = np.kron(X, np.eye(2)), np.kron(Z, np.eye(2)); R['signs'] = dict(em_e=loop(np.kron(X, np.eye(2)) @ np.kron(Z, np.eye(2)), e1), em_m=loop(e1 @ m1, m1), em_em=loop(e1 @ m1, e1 @ m1))
    R['surfaces'] = dict(cube=lowest(*cube()), torus=lowest(*torus(3)), two_holes=lowest(*double(4)))
    eps, d = 1.43e-3, 7
    while eps > 1e-6: eps /= 2.14; d += 2
    R['distance'] = dict(d=d, error=eps, qubits=2 * d * d - 1)
    S = 16; block = lambda x0, y0, a, b: {y * S + x for y in range(y0, y0 + a) for x in range(x0, x0 + b)}; R['entropy'] = dict(one=entropy(S, block(2, 2, 2, 3)), two=entropy(S, block(2, 2, 2, 3) | block(8, 8, 3, 3)), ring=entropy(S, block(3, 3, 7, 7) - block(5, 5, 3, 3)))
    R['fib'] = [[n, *fuse(n)] for n in (3, 4, 8)]
    R['ends'] = [[N, float(abs(low(ham(N, 1)[0], 1)[0] - low(ham(N, 0)[0], 1)[0]))] for N in (8, 10, 12, 14)]
    B, A = 12., 1e-12; R['area'] = dict(flux=B * A * E / H, electrons=B * A * E / H / 3, period=3 * H / E / B * 1e12)
    json.dump(R, open(sys.argv[1], 'w'))
    for k, v in R.items(): print(k, v)
