"""gates.py OUT.json : halves are moved by gates in rooms that form three corridors (a street and a siding), and change places

The corridors meet in one room, the crossing: left and right along the street, up into the siding. A closed room has mu = - OFF (an electron there is expensive), an open one has mu = 0. In a row of open rooms the halves sit at its two ends.
Opening and closing rooms one after the other moves the ends. The program solves  d x / d t = A(t) x  for all rooms; it knows no exchange rule.
one     one row (halves 1 and 2 at its ends): 2 waits in the siding, 1 passes below it to the right, 2 comes down to the left (counter-clockwise). Final amplitudes of the two halves on the places of the two halves; the same dance backwards
two     two rows (1,2) and (3,4). swap23: the inner halves 2 and 3 change places; swap12: the halves of the left row change places. Both as evolutions of all rooms
braid   words made of these two exchanges, read from the state of all electrons: Z = - i <g1 g2> (parity of the left row), X = - i <g2 g3>, Y = i <g1 g3>; for Z also the parity of the rooms themselves (Pfaffian)
speed   the error of one exchange against its duration for two heights of the walls, and the error that the walls let through, computed without any motion
hand    the same exchange with a trembling hand (random speed, random height of all rooms); beside it an ordinary quarter turn of an arrow, driven by the same hand
movie   where the four halves are during swap23
Energies in units of t = D, times in hbar / t."""
import json, sys
import numpy as np
from model import matrix, zeros, local, state, parity

OFF = 14.


class Street:
    """L rooms to the left, the crossing (room L), L rooms to the right, U rooms in the siding"""
    def __init__(s, L, U): s.L, s.U = L, U; s.n = 2 * L + 1 + U; s.links = [(j, j + 1, 0.) for j in range(2 * L)] + [(L, 2 * L + 1, np.pi / 2)] + [(2 * L + 1 + j, 2 * L + 2 + j, np.pi / 2) for j in range(U - 1)]
    left = lambda s, d: s.L - d                                                # room at distance d >= 1 from the crossing, on the left
    right = lambda s, d: s.L + d
    up = lambda s, d: 2 * s.L + d                                              # d >= 1
    def mu(s, open_, off): m = np.full(s.n, -off); m[list(open_)] = 0.; return m


def run(S, start, moves, T, X, dt=.1, off=None, hand=None, movie=None, every=8):
    """moves: list of (room, +1 open / -1 close), one after the other, each in the time T (height ~ sin^2); X: columns of amplitudes that are carried along (x' = A x, Cayley steps: exactly orthogonal).
    hand = (factors, phases, noise): move q lasts T * factors[q], and the heights of all rooms waver by up to noise during every move"""
    off = OFF if off is None else off; open_ = set(start); m = S.mu(open_, off); base = matrix(m, S.links); X = X.copy(); I = np.eye(2 * S.n); r = np.arange(S.n)
    for i, (j, d) in enumerate(moves):
        a, b = (-off, 0.) if d > 0 else (0., -off); f = hand[0][i] if hand else 1.; n = max(4, int(round(T * f / dt))); h = T * f / n
        for k in range(n):
            u = (k + .5) / n; m2 = m.copy(); m2[j] = a + (b - a) * np.sin(np.pi * u / 2) ** 2
            if hand: m2 = m2 + hand[2] * waver(u, hand[1][i])
            if movie is not None and k % (n // every) == 0: movie.append((1 + np.clip(m2, -off, 0) / off, X.copy()))
            A = base.copy(); A[2 * r, 2 * r + 1] += m - m2; A[2 * r + 1, 2 * r] -= m - m2; X = np.linalg.solve(I - h / 2 * A, X + h / 2 * (A @ X))
        m[j] = b; open_ = open_ | {j} if d > 0 else open_ - {j}; base = matrix(m, S.links)
    return X, open_


def waver(u, ph): """number between -1 and 1 for every room (u = share of the move)"""; return np.sin(np.pi * u) * np.sin(2 * np.pi * u + ph[0]) * np.cos(ph[1])


def tremble(rng, moves, rooms, noise): """one speed for the whole dance (0.7 to 1.3), another for every move, and wavering heights"""; return rng.uniform(.7, 1.3) * rng.uniform(.7, 1.3, moves), rng.uniform(0, 2 * np.pi, (moves, 2, rooms)), noise


def dance_one(S, L):
    """halves 1 (left end) and 2 (right end) of the open street change places counter-clockwise: 2 into the siding, 1 to the right, 2 to the left. The row keeps at least three rooms"""
    M = [(S.right(d), -1) for d in range(L, 0, -1)] + [(S.up(d), 1) for d in range(1, S.U + 1)]             # the right end comes to the crossing and goes up
    M += [(S.left(d), -1) for d in range(L, 0, -1)] + [(S.right(d), 1) for d in range(1, L + 1)]            # the left end comes to the crossing and goes right
    M += [(S.up(d), -1) for d in range(S.U, 0, -1)] + [(S.left(d), 1) for d in range(1, L + 1)]             # the second one comes down and goes left
    return M


def swap23(S, a):
    """rows left (distance a ... L) and right; the inner ends 2 and 3 change places counter-clockwise: 3 into the siding, 2 to the right, 3 down and to the left"""
    M = [(S.right(d), 1) for d in range(a - 1, 0, -1)] + [(S.L, 1)] + [(S.up(d), 1) for d in range(1, S.U + 1)]
    M += [(S.left(d), 1) for d in range(a - 1, 0, -1)]                                                       # the left row reaches the crossing: a star of three arms
    M += [(S.right(d), -1) for d in range(1, a)]                                                             # the right arm is cut off and pulled back
    M += [(S.up(d), -1) for d in range(S.U, 0, -1)] + [(S.L, -1)] + [(S.left(d), -1) for d in range(1, a)]
    return M


def swap12(S, a, q=2):
    """the two ends of the left row change places counter-clockwise: 2 into the siding, 1 to the crossing and q rooms into the right arm, 2 down and to the left, 1 back"""
    M = [(S.left(d), 1) for d in range(a - 1, 0, -1)] + [(S.L, 1)] + [(S.up(d), 1) for d in range(1, S.U + 1)]
    M += [(S.left(d), -1) for d in range(S.L, 0, -1)] + [(S.right(d), 1) for d in range(1, q + 1)]
    M += [(S.up(d), -1) for d in range(S.U, 0, -1)] + [(S.left(d), 1) for d in range(1, S.L + 1)]
    M += [(S.right(d), -1) for d in range(q, 0, -1)] + [(S.L, -1)] + [(S.left(d), -1) for d in range(1, a)]
    return M


def rows(a, U, off, ends=5):
    S = Street(a + ends, U); lr = [S.left(d) for d in range(S.L, a - 1, -1)]; rr = [S.right(d) for d in range(a, S.L + 1)]; A = matrix(S.mu(lr + rr, off), S.links); E, V, g = zeros(A, 4)
    V = local(V, [[S.left(S.L)], [S.left(a)], [S.right(a)], [S.right(S.L)]]); return S, lr, rr, A, V, E, g


def through(S, start, moves, V, off, n=24):
    """no motion: the two lowest pairs of levels are computed along the road, the halves are carried over step by step; the sum of <x2 A x3> along the road, for a unit time per move: the turn that the walls let through"""
    m = S.mu(start, off); P = V.copy(); tot = 0.
    for j, d in moves:
        a, b = (-off, 0.) if d > 0 else (0., -off)
        for k in range(n):
            m[j] = a + (b - a) * np.sin(np.pi * (k + .5) / n / 2) ** 2; A = matrix(m, S.links); _, q, _ = zeros(A, 4); u, _, v = np.linalg.svd(q.T @ P); P = q @ (u @ v); tot += P[:, 1] @ A @ P[:, 2] / n
        m[j] = b
    return tot


def arrow(G, V):
    """X = - i <g2 g3>, Y = - i <g3 g1>, Z = - i <g1 g2> of the four halves at their places"""
    x1, x2, x3 = V[:, 0], V[:, 1], V[:, 2]; return [float(x2 @ G @ x3), float(x3 @ G @ x1), float(x1 @ G @ x2)]


if __name__ == '__main__':
    out = sys.argv[1]; R = {}
    # one row
    L = U = 6; S = Street(L, U); row = [S.left(d) for d in range(L, 0, -1)] + [S.L] + [S.right(d) for d in range(1, L + 1)]; E, V, g = zeros(matrix(S.mu(row, OFF), S.links), 2); V = local(V, [[S.left(L)], [S.right(L)]])
    M = dance_one(S, L); film = []; X, o = run(S, row, M, 40., V, movie=film, every=4); assert o == set(row)
    back = [(j, -d) for j, d in M[::-1]]; Xb, _ = run(S, row, back, 40., V)
    R['one'] = dict(L=L, U=U, T=40, moves=len(M), M=(V.T @ X).round(5).tolist(), back=(V.T @ Xb).round(5).tolist(), split=float(E[0]), gap=float(g)); print('one row: exchange', R['one']['M'], 'backwards', R['one']['back'])
    P = [((x[::2] ** 2 + x[1::2] ** 2)).T for _, x in film]; R['film_one'] = dict(L=L, U=U, open=[(100 * m).round().astype(int).tolist() for m, _ in film], p1=[(100 * p[0]).round().astype(int).tolist() for p in P], p2=[(100 * p[1]).round().astype(int).tolist() for p in P])
    json.dump(R, open(out, 'w'))
    # two rows
    a, U = 10, 5; S, lr, rr, A, V, E, g = rows(a, U, OFF); I = np.eye(2 * S.n); T = 80.; O = {}
    for name, mv in (('2', swap23(S, a)), ('1', swap12(S, a))): O[name], o = run(S, lr + rr, mv, T, I); assert o == set(lr + rr); print('exchange', {'2': '2 and 3', '1': '1 and 2'}[name], len(mv), 'moves\n', (V.T @ O[name] @ V).round(4))
    R['two'] = dict(a=a, U=U, L=S.L, T=T, rooms=S.n, off=OFF, gap=float(g), split=[float(e) for e in E], moves={'1': len(swap12(S, a)), '2': len(swap23(S, a))}, M1=(V.T @ O['1'] @ V).round(5).tolist(), M2=(V.T @ O['2'] @ V).round(5).tolist())
    G0 = state(A, [(V[:, 0], V[:, 1], 1), (V[:, 2], V[:, 3], 1)]); near = lr + [S.left(a - 1), S.left(a - 2)]; B = {}
    for w in ('', '1', '2', '22', '222', '2222', '12', '21', '121', '212', '11', '1122'):
        Q = I
        for c in w: Q = O[c] @ Q                                                       # the first letter is done first
        G = Q @ G0 @ Q.T; B[w] = dict(xyz=[round(v, 5) for v in arrow(G, V)], left=round(parity(G, near), 5), all=round(parity(G, range(S.n)), 5)); print('word %-5s X %.4f Y %.4f Z %.4f   parity of the left rooms %.4f, of all %.4f' % (w or '-', *B[w]['xyz'], B[w]['left'], B[w]['all']))
    R['braid'] = B; json.dump(R, open(out, 'w'))
    # every place of the arrow that short words reach: two states give two columns of the rotation
    seen, todo, G1 = {}, [('', I)], state(A, [(V[:, 1], V[:, 2], 1), (V[:, 0], V[:, 3], 1)])
    while todo:
        w, Q = todo.pop(0); key = tuple(int(round(x)) for G in (G0, G1) for x in arrow(Q @ G @ Q.T, V))
        if key in seen: continue
        seen[key] = w; todo += [(w + c, O[c] @ Q) for c in '12'] if len(w) < 7 else []
    R['places'] = dict(number=len(seen), longest=max(map(len, seen.values())), words=sorted(seen.values(), key=lambda s: (len(s), s))); print('positions reached:', len(seen), 'longest word', R['places']['longest']); json.dump(R, open(out, 'w'))
    # too fast, too slow
    R['speed'] = {}
    for off in (8., 14.):
        S, lr, rr, A, V, E, g = rows(a, U, off); M = swap23(S, a); leak = through(S, lr + rr, M, V, off); D = []
        for T in (2.5, 5, 7.5, 10, 15, 20, 30, 40, 80, 160, 320) + ((640, ) if off < 9 else ()): X, _ = run(S, lr + rr, M, float(T), V, dt=.1 if T < 100 else .2, off=off); m = V.T @ X; D.append([len(M) * T, float(1 - m[1, 2] ** 2), float(1 - m[2, 1] ** 2), float(m[1, 1])])
        R['speed'][str(int(off))] = dict(gap=float(g), moves=len(M), leak=abs(leak) / len(M), data=D); print('walls %g: duration, errors:' % off, [(d[0], '%.1e' % d[1], '%.1e' % d[2]) for d in D], 'turn through the walls per unit time: without motion %.2e, in the slowest dance %.2e' % (abs(leak) / len(M), abs(D[-1][3]) / D[-1][0]))
        json.dump(R, open(out, 'w'))
    # the trembling hand
    S, lr, rr, A, V, E, g = rows(a, U, OFF); G0 = state(A, [(V[:, 0], V[:, 1], 1), (V[:, 2], V[:, 3], 1)]); M = swap23(S, a); rng = np.random.default_rng(26); C = []
    for q in range(60):
        H = tremble(rng, len(M), S.n, .3); X, _ = run(S, lr + rr, M, 40., V, hand=H); x = V @ (V.T @ X); K = x @ np.array([[0, 1, 0, 0], [-1, 0, 0, 0], [0, 0, 0, 1], [0, 0, -1, 0]]) @ x.T
        u = (np.arange(400) + .5) / 400; ang = 90 * float(np.mean([f * np.mean(1 + .3 * np.sin(np.pi * u) * np.sin(2 * np.pi * u + p[0, 0]) * np.cos(p[1, 0])) for f, p in zip(H[0], H[1])])); C.append([round(v, 5) for v in arrow(K, V)] + [round(ang, 2)])
    C = np.array(C); R['hand'] = dict(noise=.3, T=40, runs=len(C), data=C.tolist(), worst=float(np.degrees(np.arccos(np.clip(C[:, 1] / np.linalg.norm(C[:, :3], axis=1), -1, 1))).max()), low=float(C[:, 3].min()), high=float(C[:, 3].max()))
    print('trembling hand, %d dances: farthest from the right place %.2f degrees; the ordinary quarter turn with the same hand: %.0f to %.0f degrees' % (len(C), R['hand']['worst'], R['hand']['low'], R['hand']['high'])); json.dump(R, open(out, 'w'))
    # the film
    for name, mv in (('2', swap23(S, a)), ('1', swap12(S, a))):
        F = []; run(S, lr + rr, mv, 40., V, movie=F, every=4); R['film' + name] = dict(a=a, L=S.L, U=U, open=[(100 * m).round().astype(int).tolist() for m, _ in F], p=[[(100 * (x[::2, h] ** 2 + x[1::2, h] ** 2)).round().astype(int).tolist() for h in range(4)] for _, x in F])
    json.dump(R, open(out, 'w'))
