"""readings.py OUT.json : an exchange without any motion, by three readings of a parity (Bonderson, Freedman, Nayak 2008)

Halves 1 and 2 carry the information, 3 and 4 are helpers. A reading of the pair (a, b) finds s = +-1 and leaves the part  (1 + s P_ab) / 2,  P_ab = - i g_a g_b, of the state.
First the helpers are read: P_34 = s0. Then P_13 = s1 and P_23 = s2, then the helpers again. The program multiplies the four matrices for all results and compares the product with the exchange
B = (1 + g_1 g_2) / sqrt 2 and with its inverse: which results give which, and how often. Then the same with random states and random results
(a throw of the dice as in a laboratory); if the helpers come back with the wrong parity, P_23 and the helpers are read again until they are right."""
import json, sys
from itertools import product
import numpy as np

X, Y, Z, I2 = np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]).astype(complex), np.eye(2); g = [None, np.kron(X, I2), np.kron(Y, I2), np.kron(Z, X), np.kron(Z, Y)]; I = np.eye(4)
part = lambda a, b, s: (I - 1j * s * g[a] @ g[b]) / 2
B = (I + g[1] @ g[2]) / 2 ** .5


def same(M, U, P):
    """M = number * U on the space of P ?"""
    A, C = M @ P, U @ P; c = np.vdot(C, A) / np.vdot(C, C); return abs(c), float(abs(A - c * C).max())


if __name__ == '__main__':
    rng = np.random.default_rng(5); R = dict(table=[]); assert all(abs(g[i] @ g[j] + g[j] @ g[i] - 2 * (i == j) * I).max() < 1e-12 for i in range(1, 5) for j in range(1, 5))
    for s0, s1, s2 in product((1, -1), repeat=3):
        M = part(3, 4, s0) @ part(2, 3, s2) @ part(1, 3, s1) @ part(3, 4, s0); a, da = same(M, B, part(3, 4, s0)); b, db = same(M, B.conj().T, part(3, 4, s0)); w = 'B' if da < 1e-12 else 'B+' if db < 1e-12 else '?'
        R['table'].append([s0, s1, s2, w, float(max(a if w == 'B' else 0, b if w == 'B+' else 0) ** 2)]); print('helpers %+d, first reading %+d, second %+d, helpers again %+d: %s, chance %.3f' % (s0, s1, s2, s0, w, R['table'][-1][4]))
    n, good, tries = 4000, 0, []
    for _ in range(n):
        P = part(3, 4, 1); v = P @ (rng.normal(size=4) + 1j * rng.normal(size=4)); v /= np.linalg.norm(v); first = v; k = 0
        while True:                                                                                                                          # read (1,3), (2,3), (3,4); if the helpers come back wrong, read (2,3), (3,4) again
            sg = []
            for a, b in ((1, 3), (2, 3), (3, 4)) if k == 0 else ((2, 3), (3, 4)):
                p = np.linalg.norm(part(a, b, 1) @ v) ** 2; s = 1 if rng.random() < p else -1; v = part(a, b, s) @ v; v /= np.linalg.norm(v); sg.append(s)
            if k == 0: s1, s2 = sg[:2]                                                                                                       # the first two results decide; the repetitions only bring the helpers back
            k += 1
            if sg[-1] == 1: break
        U = B if next(r[3] for r in R['table'] if r[:3] == [1, s1, s2]) == 'B' else B.conj().T; good += abs(abs(np.vdot(U @ first, v)) - 1) < 1e-10; tries.append(k)
    R['random'] = dict(states=n, right=int(good), mean_tries=float(np.mean(tries))); print('random states: %d of %d exchanged as the table says; the helpers had to be read %.2f times on average' % (good, n, np.mean(tries)))
    json.dump(R, open(sys.argv[1], 'w'))
