"""limit.py: can any other algorithm be faster? Three tests that do not use Grover's algorithm as the answer.
(1) one use of the black box and N drawers: the start state and the final measurement are improved step by step from random beginnings; the best success that is ever found.
(2) k uses with RANDOM gates between them: how far do the states with a marked drawer move away from the state without one? The sum over all drawers is compared with 4 k^2.
(3) the same sum for Grover's steps.
Use: python limit.py OUT.json"""
import json, sys
import numpy as np


def haar(d, rng):
    q, r = np.linalg.qr(rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))); return q * (np.diag(r) / abs(np.diag(r)))


def best_one_use(N, rng, rounds=400, trace=None):
    """N drawers and one place more, where the box does nothing. Up-and-down search: the best measurement for the present start, then the best start for the present measurement"""
    d = N + 1; a = rng.normal(size=d) + 1j * rng.normal(size=d); a /= np.linalg.norm(a); S = np.ones((N, d)) - 2 * np.eye(N, d); U = haar(d, rng); P = 0
    for _ in range(rounds):
        psi = S * a                                                              # line x: the state after one use if drawer x is marked
        o = np.einsum('xj,xj->x', U[:N], psi); W = np.zeros((d, d), complex); W[:N] = np.conj(psi) * o[:, None]
        u, _, v = np.linalg.svd(W); U = u @ v                                    # better measurement: the row x of U is the wanted bra of drawer x
        o = np.einsum('xj,xj->x', U[:N], psi); P = float(np.sum(abs(o) ** 2) / N)
        if trace is not None: trace.append(P)
        L = U[:N] * S; w, V = np.linalg.eigh(L.conj().T @ L); a = V[:, -1]       # better start: the largest eigenvector of the average success
    return P


def spread(N, k, gates):
    """sum over the drawers of |state with marked drawer - state without|^2 after 0..k uses"""
    f = np.full(N, 1 / np.sqrt(N), complex); X = np.tile(f, (N, 1)); D = [0.]
    for j in range(k):
        X[np.arange(N), np.arange(N)] *= -1; g = gates[j]; X = X @ g.T; f = g @ f; D.append(float(np.sum(abs(X - f) ** 2)))
    return D


if __name__ == '__main__':
    rng = np.random.default_rng(7); R = {'one': {}}
    for N in (4, 8, 16):
        t = sorted(best_one_use(N, rng) for _ in range(12)); R['one'][str(N)] = t; print('one use, N =', N, 'best', round(t[-1], 5), 'worst start', round(t[0], 5))
    r2 = np.random.default_rng(3); R['trace8'] = []
    for _ in range(5):
        t = []; best_one_use(8, r2, 40, t); R['trace8'].append(t)
    N, k = 64, 12; G = 2 * np.ones((N, N)) / N - np.eye(N)
    R['spread'] = {'N': N, 'grover': spread(N, k, [G] * k), 'random': [spread(N, k, [haar(N, rng) for _ in range(k)]) for _ in range(6)]}
    R['spread']['grover_exact'] = [4 * j * j for j in range(k + 1)]
    print('grover', [round(x, 1) for x in R['spread']['grover']]); print('random', [round(x, 1) for x in R['spread']['random'][0]]); print('4k^2 ', R['spread']['grover_exact'], ' needed for certainty', 2 * N - 2 * np.sqrt(N))
    json.dump(R, open(sys.argv[1], 'w'))
