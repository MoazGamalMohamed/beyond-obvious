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


if __name__ == '__main__':
    R = {}; W = 30
    for name, V in (('none', []), ('one', [(0., 0.)]), ('two', [(-7., 0.), (7., 0.)])): A, x, y = plane(W, V); E, _ = low(A, 8); print('%-5s levels nearest to zero:' % name, np.round(np.sort(E), 5))
