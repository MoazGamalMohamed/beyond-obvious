"""model.py : rooms in a plane beside a bank of pairs, written with the halves of the electrons

Room j holds no electron or one (all arrows equal). Rooms i and j that are joined have a direction, the angle th of the line from i to j:
    H = - sum over j of mu_j (n_j - 1/2) - sum over links of t (c_i+ c_j + h.c.) + sum over links of D (e^{i th} c_i c_j + h.c.)
The pairs turn once when the direction turns once (e^{i th}): this is the plane version of the chain of Lecture 25 (th = 0 along the chain), called p + ip.
Halves: c_j = (a_j + i b_j) / 2, w = (a_1, b_1, a_2, b_2, ...), H = (i / 4) sum A_kl w_k w_l with A real and antisymmetric.
    A[a_j, b_j] = - mu_j,  A[a_i, b_j] = - t + D cos th,  A[b_i, a_j] = t + D cos th,  A[a_i, a_j] = D sin th,  A[b_i, b_j] = - D sin th
A half that moves:  d x / d time = A x  for its amplitudes x on w (hbar = 1).
State of all electrons: G_kl = - i <w_k w_l> for k != l.  Parity (+1 even, -1 odd) of a set of rooms = Pfaffian of the part of G that belongs to them."""
import numpy as np


def matrix(mu, links, t=1., D=1.):
    """links: list of (i, j, th) ; th may be an array of angles for the pair alone"""
    n = len(mu); A = np.zeros((2 * n, 2 * n)); r = np.arange(n); A[2 * r, 2 * r + 1] = -np.asarray(mu, float)
    for i, j, th in links: c, s = np.cos(th), np.sin(th); A[2 * i, 2 * j + 1] += -t + D * c; A[2 * i + 1, 2 * j] += t + D * c; A[2 * i, 2 * j] += D * s; A[2 * i + 1, 2 * j + 1] -= D * s
    return A - A.T


def zeros(A, k):
    """the k lowest levels (k even: pairs +-E) and an orthonormal real basis of their space"""
    E, u = np.linalg.eigh(1j * A); o = np.argsort(abs(E))[:k]; x = u[:, o]; q, s, _ = np.linalg.svd(np.hstack([x.real, x.imag]), full_matrices=False); return np.sort(abs(E[o])), q[:, :k], np.sort(abs(E))[k]


def local(V, places):
    """turn the basis V so that vector m sits as much as possible in the rooms places[m]; sign: its largest entry is positive"""
    B = V.copy(); out = []
    for p in places:
        i = np.concatenate([[2 * j, 2 * j + 1] for j in p]); w, c = np.linalg.eigh(B[i].T @ B[i]); x = B @ c[:, -1]; x = x * np.sign(x[np.argmax(abs(x))]); out.append(x); B = B @ c[:, :-1]
    return np.array(out).T


def pfaffian(M):
    """by elimination, with sign"""
    M = np.array(M, float); n = len(M); s = 1.
    if n % 2: return 0.
    for k in range(0, n - 1, 2):
        p = k + 1 + int(np.argmax(abs(M[k, k + 1:])))
        if p != k + 1: M[[k + 1, p]] = M[[p, k + 1]]; M[:, [k + 1, p]] = M[:, [p, k + 1]]; s = -s
        a = M[k, k + 1]; s *= a
        if a == 0: return 0.
        if k + 2 < n: x = M[k, k + 2:] / a; y = M[k + 1, k + 2:].copy(); M[k + 2:, k + 2:] += np.outer(x, y) * -1 + np.outer(y, x)
    return s


def state(A, pairs):
    """G of the lowest state of A; pairs = [(x, y, p)]: the zero modes x, y joined with - i <x y> = p"""
    E, u = np.linalg.eigh(1j * A); k = 2 * len(pairs); o = np.argsort(-abs(E)); keep = o[:len(E) - k]
    G = -(1j * (u[:, keep] * np.sign(E[keep])) @ u[:, keep].conj().T).real                              # - i <w w'> of the lowest state: G = A / |A|
    for x, y, p in pairs: G = G + p * (np.outer(x, y) - np.outer(y, x))
    return G


def parity(G, rooms): i = np.concatenate([[2 * j, 2 * j + 1] for j in rooms]); return pfaffian(G[np.ix_(i, i)])
