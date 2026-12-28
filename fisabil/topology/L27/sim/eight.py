"""eight.py OUT.json : an interaction between eight Majorana halves that leaves one lowest state and a gap, although every term keeps time reversal.

g_1 ... g_8 are halves at one end (g g' = -g' g, g^2 = 1).  Time reversal keeps every g and turns i into -i, so i g g' is forbidden and g g' g'' g''' is allowed.
Four halves:   H = -u g1 g2 g3 g4                                     two states share the lowest energy.
Eight halves:  H = -u (g1 g2 g3 g4 + g5 g6 g7 g8) + J (X X' + Y Y' + Z Z')
with X = i g1 g2, Y = i g2 g3, Z = i g1 g3 (three matrices that multiply like the Pauli matrices) and X', Y', Z' the same made of g5, g6, g7.
Theory:  lowest energy -2u - 3J, one state, distance to the next one min(2u, 4J).  The program diagonalises the matrix and looks."""
import json
import sys
import numpy as np

P = dict(I=np.eye(2), X=np.array([[0, 1], [1, 0]], complex), Y=np.array([[0, -1j], [1j, 0]]), Z=np.diag([1., -1]))


def halves(n):
    out = []
    for j in range(n // 2):
        for m in 'XY':
            M = np.eye(1)
            for w in 'Z' * j + m + 'I' * (n // 2 - j - 1):
                M = np.kron(M, P[w])
            out.append(M)
    return out


def lowest(H):
    E = np.linalg.eigvalsh(H); n = int((E - E[0] < 1e-9).sum()); return float(E[0]), n, float(E[n] - E[0])


R = {'four': [], 'eight': []}; g = halves(4); q = g[0] @ g[1] @ g[2] @ g[3]
for u in (.5, 1., 2.): R['four'].append([u, *lowest(-u * q)])
g = halves(8); Q1, Q2 = g[0] @ g[1] @ g[2] @ g[3], g[4] @ g[5] @ g[6] @ g[7]; three = lambda a, b, c: (1j * a @ b, 1j * b @ c, 1j * a @ c); S, S2 = three(*g[:3]), three(*g[4:7])
for u, J in ((1, .25), (1, .5), (1, 1), (.5, 1), (2, .3)):
    H = -u * (Q1 + Q2) + J * sum(a @ b for a, b in zip(S, S2)); x = lowest(H); R['eight'].append([u, J, *x]); assert abs(x[0] + 2 * u + 3 * J) < 1e-9 and x[1] == 1 and abs(x[2] - min(2 * u, 4 * J)) < 1e-9
print(R); json.dump(R, open(sys.argv[1], 'w'))
