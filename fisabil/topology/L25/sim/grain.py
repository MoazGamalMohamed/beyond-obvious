"""grain.py OUT.json : a small piece of superconductor that counts its electrons (step 1 of Lecture 25)

M places (levels) a distance d apart, each with room for two electrons, up and down. Two electrons in one place form a pair, and a pair may move from any place to any other:
    H = sum over j of e_j n_j - g sum over i, j of P_i+ P_j,      P_j = c_j,down c_j,up
A place with a single electron takes no part: the pairs cannot enter it, and it cannot move. So for N electrons the matrix is written once for the pairs alone (N even) and once with one blocked place (N odd, the best place is searched).
Everything is exact: no mean field, no gap is put in.
    extra energy of an odd number, exact    P(N) = E(N) - [E(N - 1) + E(N + 1)] / 2 for odd N
    formula of Bardeen, Cooper, Schrieffer    Delta - d / 2 when Delta >> d,  Delta from the gap equation  1 = (g / 2) sum over j of 1 / sqrt((e_j - m)^2 + Delta^2)
Energies are in units of the distance d between two places."""
import json, sys
from itertools import combinations
import numpy as np
from scipy.optimize import brentq
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh


def pairs(e, p, g):
    """lowest energy of p pairs in the places e, all of them open"""
    M = len(e); S = [sum(1 << i for i in c) for c in combinations(range(M), p)]; at = {s: n for n, s in enumerate(S)}
    if p in (0, M): return 2 * sum(e) * (p == M) - g * p
    I, J, V = [], [], []
    for n, s in enumerate(S):
        I.append(n); J.append(n); V.append(sum(2 * e[i] for i in range(M) if s >> i & 1) - g * p)
        for i in range(M):
            if s >> i & 1:
                for j in range(M):
                    if not s >> j & 1: I.append(at[s ^ (1 << i) ^ (1 << j)]); J.append(n); V.append(-g)
    H = coo_matrix((V, (I, J)), shape=(len(S),) * 2).tocsr(); return float(np.linalg.eigvalsh(H.toarray())[0]) if len(S) < 60 else float(eigsh(H, k=1, which='SA', tol=1e-10)[0][0])


def energy(e, N, g):
    if N % 2 == 0: return pairs(e, N // 2, g)
    return min(e[b] + pairs(np.delete(e, b), N // 2, g) for b in range(max(0, N // 2 - 2), min(len(e), N // 2 + 3)))


def gap(e, N, g):
    """Delta of the mean field for N electrons: the sea level m and Delta from the two equations"""
    def level(D): return brentq(lambda m: sum(1 - (x - m) / np.hypot(x - m, D) for x in e) - N, e[0] - 50, e[-1] + 50)
    f = lambda D: g / 2 * sum(1 / np.hypot(x - level(D), D) for x in e) - 1
    return brentq(f, 1e-6, 100)


if __name__ == '__main__':
    M = 12; e = np.arange(M) - (M - 1) / 2; out = {}
    for name, g in (('normal', 0.), ('weak', .45), ('strong', 1.)):
        NN = list(range(M - 5, M + 6)); E = {N: energy(e, N, g) for N in range(NN[0] - 1, NN[-1] + 2)}; add = [E[N + 1] - E[N] for N in range(NN[0] - 1, NN[-1] + 1)]; P = {N: E[N] - (E[N - 1] + E[N + 1]) / 2 for N in NN}
        D = gap(e, M, g) if g else 0.; out[name] = dict(g=g, N=NN, E=[E[N] for N in NN], extra=[P[N] for N in NN], add=add, D=D); print(name, 'g', g, ' Delta of the mean field %.3f' % D, ' extra energy at N = %d: exact %.3f, Delta - 1/2 = %.3f' % (M + 1, P[M + 1], D - .5), ' extra energy for odd N', [round(P[N], 3) for N in NN if N % 2])
    json.dump(out, open(sys.argv[1], 'w'))
