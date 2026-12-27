"""vortex.py OUT.json : two vortices in a flat p + ip superconductor (rooms on a square of W x W); each holds one half of an electron

The phase of the pairs turns once with the direction (p + ip) and once more round every vortex; the strength falls to zero in the middle of a vortex.
apart     the lowest level against the distance of the two vortices: the two halves touch each other less and less
levels    the levels with no vortex, with one and with two: is there a level at zero?
map       where the two halves live
exchange  the two vortices are carried half a turn round each other in small steps. At every step the pair of lowest levels is computed from the whole matrix, and the two halves are carried over to it with the smallest possible change
          (the matrix of overlaps made orthogonal: the Wilson loop of Lecture 21). After half a turn the matrix of the plane is the old one. What did the halves become?
          Nothing about halves, signs or exchanges is put in.
Energies in units of t."""
import json, sys
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh

MU, D0, CORE = -1.6, .9, 1.2                                                   # height of the sea, strength of the bank, width of the empty middle of a vortex


def plane(W, V, mu=MU, D=D0, Wy=None):
    """sparse real antisymmetric A of W x Wy rooms with vortices at the points V = [(x, y), ...] (coordinates from the middle)"""
    Wy = Wy or W; x, y = np.meshgrid(np.arange(W) - (W - 1) / 2, np.arange(Wy) - (Wy - 1) / 2, indexing='ij'); n = np.arange(W * Wy).reshape(W, Wy); I, J, C = [], [], []

    def put(i, j, c): I.extend([i.ravel(), j.ravel()]); J.extend([j.ravel(), i.ravel()]); C.extend([np.broadcast_to(c, i.shape).ravel(), -np.broadcast_to(c, i.shape).ravel()])
    put(2 * n, 2 * n + 1, -mu)
    for a, b, xm, ym, th in ((n[:-1], n[1:], (x[:-1] + x[1:]) / 2, y[:-1], 0.), (n[:, :-1], n[:, 1:], x[:, :-1], (y[:, :-1] + y[:, 1:]) / 2, np.pi / 2)):
        f, g = np.full(a.shape, th), np.full(a.shape, D)
        for X, Y in V: f = f + np.arctan2(ym - Y, xm - X); g = g * np.tanh(np.hypot(xm - X, ym - Y) / CORE)
        c, s = g * np.cos(f), g * np.sin(f); put(2 * a, 2 * b + 1, -1. + c); put(2 * a + 1, 2 * b, 1. + c); put(2 * a, 2 * b, s); put(2 * a + 1, 2 * b + 1, -s)
    N = 2 * W * Wy; return coo_matrix((np.concatenate(C), (np.concatenate(I), np.concatenate(J))), shape=(N, N)).tocsc(), x.ravel(), y.ravel()


def low(A, k):
    """the k levels nearest to zero and their vectors"""
    E, u = eigsh(1j * A.astype(complex), k=k, sigma=1e-5, which='LM', v0=np.ones(A.shape[0], complex), tol=1e-10); o = np.argsort(abs(E)); return E[o], u[:, o]


def real2(u): q, s, _ = np.linalg.svd(np.hstack([u.real, u.imag]), full_matrices=False); return q[:, :u.shape[1]]


def halves(A, x, y, V):
    """real orthonormal amplitudes of the zero levels, one for every vortex"""
    E, u = low(A, len(V)); B = real2(u); out = []
    for X, Y in V: i = np.repeat(np.hypot(x - X, y - Y) < 4, 2); w, c = np.linalg.eigh(B[i].T @ B[i]); v = B @ c[:, -1]; out.append(v)
    return E, np.array(out).T


def carry(W, Rad, steps, turn=1., keep=None):
    """the two vortices on a circle of radius Rad are carried round by turn * 180 degrees; returns <first halves | carried halves>, the smallest overlap of two neighbouring steps, the largest splitting, the smallest next level"""
    first = prev = None; mn, split, nxt = 1., 0., 9.
    for k in range(steps + 1):
        p = np.pi * turn * k / steps; V = [(-Rad * np.cos(p), -Rad * np.sin(p)), (Rad * np.cos(p), Rad * np.sin(p))]; A, x, y = plane(W, V); E, u = low(A, 4); split, nxt = max(split, abs(E[1])), min(nxt, abs(E[2]))
        if first is None: first = prev = halves(A, x, y, V)[1]
        else: q = real2(u[:, :2]); a, s, b = np.linalg.svd(q.T @ prev); mn = min(mn, s.min()); prev = q @ (a @ b)
        if keep is not None and k % keep[1] == 0: keep[0].append((V, (prev[::2] ** 2 + prev[1::2] ** 2).T.reshape(2, W, W)))
    return first.T @ prev, float(mn), float(split), float(nxt)


if __name__ == '__main__':
    out = sys.argv[1]; R = {}; W = 36
    for name, V in (('none', []), ('one', [(0., 0.)]), ('two', [(-8., 0.), (8., 0.)])):
        A, x, y = plane(W, V); E, u = low(A, 14); e = np.sort(abs(E))[::2]; R[name] = dict(levels=e.tolist()); q = real2(u[:, :2]); w = (q[::2] ** 2 + q[1::2] ** 2).sum(1)
        in_ = [float(w[np.hypot(x - X, y - Y) < 6].sum()) for X, Y in V]; R[name]['inside'] = in_; R[name]['edge'] = float(w[np.maximum(abs(x), abs(y)) > W / 2 - 6].sum())
        if V:                                                                      # where each half of the level at zero lives (the pair is turned until one of its two real parts sits in the first vortex)
            i = np.repeat(np.hypot(x - V[0][0], y - V[0][1]) < 6, 2); c = np.linalg.eigh(q[i].T @ q[i])[1]; h = q @ c[:, ::-1]; h = (h[::2] ** 2 + h[1::2] ** 2).T; R[name]['map'] = [(99 * np.sqrt(k / k.max())).round().astype(int).tolist() for k in h]
        print('%-5s levels: ' % name, e.round(4), ' divided by the step: ', (e / (2 * e[0] if name == 'none' else e[1])).round(2), ' the pair nearest to zero: in the vortices', np.round(in_, 2), 'at the edge %.2f' % R[name]['edge'])
    D = []
    for d in range(3, 23): A, x, y = plane(W, [(-d / 2, 0.), (d / 2, 0.)]); E, _ = low(A, 4); D.append([d, float(abs(E[0])), float(abs(E[2]))])
    D = np.array(D); R['apart'] = D.tolist(); f = np.polyfit(D[4:, 0], np.log(np.maximum(D[4:, 1], 1e-14)), 1); R['decay'] = float(-1 / f[0]); print('splitting against distance:', [(int(a), '%.1e' % b) for a, b, _ in D], 'falls by e every %.2f rooms' % R['decay'])
    json.dump(R, open(out, 'w')); W, Rad = 28, 7.
    for name, turn, n in (('half', 1., 90), ('other', -1., 90), ('full', 2., 180)): M, mn, s, g = carry(W, Rad, n, turn); R[name] = dict(M=M.round(4).tolist(), overlap=mn, split=s, next=g, W=W, R=Rad, steps=n); print('%-5s turn' % name, M.round(4).tolist(), 'smallest overlap %.3f, largest splitting %.1e, next level %.4f' % (mn, s, g)); json.dump(R, open(out, 'w'))
    A, x, y = plane(W, [(-Rad, 0.), (Rad, 0.)]); _, H = halves(A, x, y, [(-Rad, 0.), (Rad, 0.)]); K = []; carry(W, Rad, 96, 1., (K, 2)); mx = max(p.max() for _, p in K)
    R['film'] = dict(W=W, R=Rad, where=[[[round(c, 3) for c in v] for v in V] for V, _ in K], p=[[(99 * np.sqrt(q / mx)).round().astype(int).ravel().tolist() for q in p] for _, p in K])
    json.dump(R, open(out, 'w'))
