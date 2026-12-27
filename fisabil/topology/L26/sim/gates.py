"""gates.py OUT.json : halves are moved by gates in rooms that form three corridors (a street and a siding), and change places

The corridors meet in one room: left, right (along the street) and up (the siding). A closed room has mu = - OFF (an electron there is expensive), an open one has mu = 0. In a row of open rooms the halves sit at its two ends.
Opening and closing rooms one after the other moves the ends. The program solves  d x / d t = A(t) x  for all rooms; it knows no exchange rule.
one     one row (halves 1 and 2 at its ends): 1 waits in the siding, 2 passes, 1 comes back. Final amplitudes of the two halves on the places of the two halves
back    the same dance in the opposite direction
hand    the same with a trembling hand: every gate is opened with random speed, random waiting and random mistakes of height
four    two rows (1,2) and (3,4), one electron pair of rooms each empty or full; 2 and 3 change places once, twice, four times: parity of the left row afterwards, from the state of all electrons
speed   the error of one exchange against its duration
Energies in units of t = D, times in hbar / t."""
import json, sys
import numpy as np
from model import matrix, zeros, local, state, parity

OFF = 8.


class Street:
    """L rooms to the left, the crossing (room L), L rooms to the right, U rooms in the siding"""
    def __init__(s, L, U): s.L, s.U = L, U; s.n = 2 * L + 1 + U; s.links = [(j, j + 1, 0.) for j in range(2 * L)] + [(L, 2 * L + 1, np.pi / 2)] + [(2 * L + 1 + j, 2 * L + 2 + j, np.pi / 2) for j in range(U - 1)]
    left = lambda s, d: s.L - d                              # room at distance d >= 1 from the crossing, on the left
    right = lambda s, d: s.L + d
    up = lambda s, d: 2 * s.L + d                            # d >= 1
    def mu(s, open_): m = np.full(s.n, -OFF); m[list(open_)] = 0.; return m


def run(S, start, moves, T, X, dt=.05, rng=None, noise=0., rec=None):
    """moves: list of (room, +1 open / -1 close), one after the other, each in the time T; X: columns of amplitudes that are carried along (x' = A x, Cayley steps: exactly orthogonal)"""
    open_ = set(start); base = matrix(S.mu(open_), S.links); X = X.copy(); I = np.eye(2 * S.n); m = S.mu(open_); gap = 9.
    for q, (j, d) in enumerate(moves):
        a, b = (-OFF, 0.) if d > 0 else (0., -OFF); f = 1.
        if rng is not None: f = rng.uniform(.8, 1.6)
        n = max(2, int(round(T * f / dt))); h = T * f / n; ph = rng.uniform(0, 2 * np.pi, 3) if rng is not None else np.zeros(3)
        for k in range(n):
            u = (k + .5) / n; m2 = m.copy(); m2[j] = a + (b - a) * np.sin(np.pi * u / 2) ** 2
            if rng is not None: m2 = m2 + noise * np.sin(2 * np.pi * u * (1 + np.arange(S.n) % 3) + ph[0] + ph[1] * np.arange(S.n)) * np.sin(np.pi * u) ** 2
            A = base.copy(); r = np.arange(S.n); A[2 * r, 2 * r + 1] += m[r] - m2[r]; A[2 * r + 1, 2 * r] -= m[r] - m2[r]
            X = np.linalg.solve(I - h / 2 * A, X + h / 2 * (A @ X))
        m[j] = b; open_ = open_ | {j} if d > 0 else open_ - {j}; base = matrix(m, S.links)
        if rec is not None: E, _, g = zeros(base, rec); gap = min(gap, float(g))
    return X, open_, gap


def dance_one(S, L):
    """halves 1 (left end) and 2 (right end) of the open street change places: 1 into the siding, 2 to the left, 1 to the right. The row keeps at least three rooms"""
    c = S.L; M = []
    M += [(S.left(d), -1) for d in range(L, 0, -1)] + [(S.up(d), 1) for d in range(1, S.U + 1)]          # the left end comes to the crossing and goes up
    M += [(S.right(d), -1) for d in range(L, 0, -1)] + [(S.left(d), 1) for d in range(1, L + 1)]         # the right end comes to the crossing and goes left
    M += [(S.up(d), -1) for d in range(S.U, 0, -1)] + [(S.right(d), 1) for d in range(1, L + 1)]         # the first one comes down and goes right
    return M


def dance_two(S, a):
    """rows left (rooms a ... L) and right; the inner ends 2 and 3 change places: 2 into the siding, 3 to the left, 2 down and to the right"""
    M = [(S.left(d), 1) for d in range(a - 1, 0, -1)] + [(S.L, 1)] + [(S.up(d), 1) for d in range(1, S.U + 1)]
    M += [(S.right(d), 1) for d in range(a - 1, 0, -1)]                                                   # the right row reaches the crossing: a star of three arms
    M += [(S.left(d), -1) for d in range(1, a)]                                                           # the left arm is cut off and pulled back
    M += [(S.up(d), -1) for d in range(S.U, 0, -1)] + [(S.L, -1)] + [(S.right(d), -1) for d in range(1, a)]
    return M


if __name__ == '__main__':
    R = {}; L, U = 6, 6; S = Street(L, U); row = [S.left(d) for d in range(1, L + 1)] + [S.L] + [S.right(d) for d in range(1, L + 1)]
    E, V, g = zeros(matrix(S.mu(row), S.links), 2); V = local(V, [[S.left(L), S.left(L - 1)], [S.right(L), S.right(L - 1)]]); print('start: zero levels', E, 'gap', g)
    X, o, gap = run(S, row, dance_one(S, L), 20., V, rec=2); M = V.T @ X; print('one row, exchange: rows = place, columns = half\n', M.round(5), 'smallest gap', round(gap, 3), 'back to the start:', o == set(row))
