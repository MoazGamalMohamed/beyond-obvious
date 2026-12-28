"""road.py OUT.json [quick]: how much of an electron crosses a spoiled piece of the road?

A strip of the sheet goes on without end to the left and to the right.  In between stands a piece with hills, with turning bridges, with a magnet.  For one energy in the gap the program solves Schroedinger's equation
of the whole endless strip exactly (surface Green's functions of the two clean halves, then column by column) and gives T, the sum of the shares that cross.  Two borders: a clean strip gives T = 2.
hills    share per border against the height of the hills, without and with bridges that turn the arrow.   Theory: 1, as long as the inside stays closed.  For comparison an ordinary wire: a single chain with the same hills.
magnet   a magnet of radius 4 bridges on the upper border, against its strength J, across and along the axis of the arrows.   Theory: along the axis (no turning bridges) nothing comes back.
angle    the same magnet, J = .3, turned from the axis (0 degrees) to the plane of the sheet (90 degrees) and on.   Theory: no return where it lies along the arrows of the street.
sheets   1, 2, 3, 4 sheets over one another with random bridges between them, against the length.   Theory: an odd number of pairs keeps one open street, an even number loses all."""
import json, sys, time, numpy as np
from math import pi, sqrt
from multiprocessing import Pool
from sheet import S0, SX, SY, SZ, atoms, matrix, smooth, trim
Q = 'quick' in sys.argv; s2, E = .1, .05; t0 = time.time(); say = lambda *a: print(*a, flush=True); ETA = 1e-10


def half(h, v):
    """Green's function at the end of a clean half strip; h: a column, v: amplitude from a column to the next one away from the end.  Decimation: 2, 4, 8 ... columns at once"""
    n = len(h); I = np.eye(n) * (E + 1j * ETA); e, es, a, b = h.astype(complex), h.astype(complex), v.conj().T.copy(), v.astype(complex)
    for _ in range(60):
        g = np.linalg.inv(I - e); x, z = a @ g @ b, b @ g @ a; es = es + x; e = e + x + z; a, b = a @ g @ a, b @ g @ b
        if max(abs(a).max(), abs(b).max()) < 1e-14: break
    return np.linalg.inv(I - es)


def cross(H0, V, h, v):
    """T: columns H0[0..n-1], V[i] = amplitude from column i to i + 1, clean halves (h, v) on both sides"""
    n = len(h); I = np.eye(n) * (E + 0j); L = v @ half(h, v.conj().T) @ v.conj().T; R = v.conj().T @ half(h, v) @ v; GL, GR = 1j * (L - L.conj().T), 1j * (R - R.conj().T); G = np.linalg.inv(I - H0[0] - L - (R if len(H0) == 1 else 0)); P = G
    for i in range(1, len(H0)): w = V[i - 1]; G = np.linalg.inv(I - H0[i] - w @ G @ w.conj().T - (R if i == len(H0) - 1 else 0)); P = G @ w @ P
    return float(np.trace(GR @ P @ GL @ P.conj().T).real)


def columns(nx, rows, **o):
    """the piece as a list of columns, each column one house wide"""
    k1 = trim(1, rows, wrap=(True, False)); keep = np.broadcast_to(k1.reshape(rows, 1, 2), (rows, nx, 2)).ravel(); H = matrix(nx, rows, keep=keep, **o).toarray(); lab = -np.ones(2 * nx * rows, int); lab[keep] = np.arange(keep.sum()); at = np.arange(2 * nx * rows).reshape(rows, nx, 2); C = []
    for i in range(nx): q = lab[at[:, i].ravel()]; q = q[q >= 0]; C.append(np.stack([2 * q, 2 * q + 1], 1).ravel())
    return [H[np.ix_(c, c)] for c in C], [H[np.ix_(C[i + 1], C[i])] for i in range(nx - 1)], C


def clean(rows): a, b, _ = columns(3, rows, s2=s2); return a[1], b[0]


def one(q):
    """one strip: nx houses long, rows high, height of the hills, strength of the turning bridges, magnet (vector) on a spot of radius r at the upper border, number of the dice"""
    nx, rows, U, s, J, r, seed = q; g = np.random.default_rng(seed); N = 2 * nx * rows; h, v = clean(rows); X, Y = atoms(nx, rows); M = None
    if J is not None: M = np.zeros((N, 3)); M[np.hypot(X - X.max() / 2, Y - Y.max()) < r] = J
    a, b, _ = columns(nx, rows, s2=s2, s=s * g.random(N) if s else 0., hills=U * smooth(nx, rows, 1.5, seed), J=M); return cross([h] + a + [h], [v] + b + [v], h, v)


def street(q):
    """the bridges turn the arrow everywhere, also in the endless halves (strength s), and a magnet J = .3 lies on the upper border over 20 houses.  a = its angle from the normal of the sheet, in the plane across the border.  T"""
    rows, s, a = q; nx = 24; N = 2 * nx * rows; X, Y = atoms(nx, rows); p, r, _ = columns(3, rows, s2=s2, s=s); h, v = p[1], r[0]; M = np.zeros((N, 3)); M[np.hypot(X - X.max() / 2, Y - Y.max()) < 8] = .3 * np.array([0, np.sin(a * pi / 180), np.cos(a * pi / 180)])
    a_, b_, _ = columns(nx, rows, s2=s2, s=s, J=M); return cross([h] + a_ + [h], [v] + b_ + [v], h, v)


def chain(q):
    """ordinary wire: one row of atoms, bridges - .5 (a street as fast as ours), the hills of the upper border"""
    nx, rows, U, seed = q; z = U * smooth(nx, rows, 1.5, seed).reshape(rows, nx, 2)[rows - 1, :, 0]; h, v = np.array([[0.]]), np.array([[-.5]]); return cross([h] + [np.array([[w]]) for w in z] + [h], [v] * (nx + 1), h, v)


def stack(q):
    """M sheets over one another, every one with its own dice; between neighbours vertical bridges of random strength which also turn the arrow.  Share per border"""
    M, nx, rows, w, seed = q; g = np.random.default_rng(seed); N = 2 * nx * rows; h, v = clean(rows); P = [columns(nx, rows, s2=s2, s=.2 * g.random(N), hills=.4 * smooth(nx, rows, 1.5, int(g.integers(1 << 30)))) for _ in range(M)]; H0, V = [], []; n = len(h)
    for i in range(nx):
        A = np.zeros((M * n, M * n), complex)
        for k in range(M): A[k * n:k * n + n, k * n:k * n + n] = P[k][0][i]
        for k in range(M - 1):
            c = w * g.normal(size=(n // 2, 4)); B = c[:, 0, None, None] * S0 + 1j * (c[:, 1, None, None] * SX + c[:, 2, None, None] * SY + c[:, 3, None, None] * SZ); W = np.zeros((n, n), complex)
            for t in range(n // 2): W[2 * t:2 * t + 2, 2 * t:2 * t + 2] = B[t]
            A[k * n + n:k * n + 2 * n, k * n:k * n + n] = W; A[k * n:k * n + n, k * n + n:k * n + 2 * n] = W.conj().T
        H0.append(A)
        if i < nx - 1: B = np.zeros((M * n, M * n), complex); [B.__setitem__((slice(k * n, k * n + n),) * 2, P[k][1][i]) for k in range(M)]; V.append(B)
    I = np.eye(M); return cross([np.kron(I, h)] + H0 + [np.kron(I, h)], [np.kron(I, v)] + V + [np.kron(I, v)], np.kron(I, h), np.kron(I, v)) / 2


if __name__ == '__main__':
    out = {}; W = int(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2].isdigit() else None; dice = range(3 if Q else 12); rows, nx = (14, 40) if Q else (18, 100)
    with Pool(W) as P:
        say('clean strip: T = %.9f' % one((4, rows, 0., 0., None, 0, 1)))
        U = [0., .2, .4, .6] if Q else np.round(np.linspace(0, .8, 9), 3).tolist(); R = {}
        for name, s in (('plain', 0.), ('turning', .2)): v = np.array(P.map(one, [(nx, rows, u, s, None, 0, d) for u in U for d in dice], 1)).reshape(len(U), -1) / 2; R[name] = v.tolist(); say('hills, %-7s share per border: mean %s, smallest %s' % (name, v.mean(1).round(5), v.min(1).round(4)))
        v = np.array(P.map(chain, [(nx, rows, u, d) for u in U for d in dice])).reshape(len(U), -1); R['wire'] = v.tolist(); say('ordinary wire with the same hills: median %s' % np.median(v, 1).round(4)); out['hills'] = dict(U=U, nx=nx, rows=rows, **R)
        J = [0., .2, .5] if Q else np.round(np.linspace(0, .6, 13), 3).tolist(); R = {}
        for name, s, n in (('across', 0., (1, 0, 0)), ('along', 0., (0, 0, 1)), ('across, hills', .2, (1, 0, 0)), ('along, hills', .2, (0, 0, 1))): v = np.array(P.map(one, [(24, rows, .3 if s else 0., s, [j * c for c in n], 5., 3) for j in J], 1)) - 1; R[name] = v.tolist(); say('magnet %-14s share that crosses against J: %s' % (name, v.round(4)))
        out['magnet'] = dict(J=J, **R); A = np.arange(0, 181, 30 if Q else 5); R = {}
        for name, s in (('plain', 0.), ('turning', .15)):
            v = np.array(P.map(street, [(rows, s, a) for a in A], 1)) - 1; R[name] = v.tolist(); say('magnet turned, %-7s: %s' % (name, dict(zip(A.tolist(), v.round(3).tolist()))))
        out['angle'] = dict(a=A.tolist(), **R); L = [20, 80] if Q else [10, 20, 40, 80, 160]; out['sheets'] = dict(L=L, w=.2, rows=14 if Q else 18, T={})
        for M in (1, 2, 3, 4): v = np.array(P.map(stack, [(M, l, 14 if Q else 18, .2, 1000 * M + d) for l in L for d in range(3 if Q else 8)], 1)).reshape(len(L), -1); out['sheets']['T'][M] = v.tolist(); say('%d sheets: share per border against the length %s: mean %s, smallest %s, largest %s  (%.0f s)' % (M, L, v.mean(1).round(3), v.min(1).round(3), v.max(1).round(3), time.time() - t0))
    json.dump(out, open(sys.argv[1], 'w'), separators=(',', ':')); say('%.0f s' % (time.time() - t0))
