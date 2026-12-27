"""model.py : crystals with three momenta, and the tools that Lecture 23 needs: where two bands touch, what a touching point carries, slices, faces.

A crystal is a table of bridges {(d1, d2, d3): matrix}: the matrix takes an electron from a cell to the cell d1, d2, d3 steps away along x, y, z.
    H(k) = sum over d of matrix * exp(-i k.d),   k = (kx, ky, kz), three angles
Curvature is that of the filled bands, with the signs of Lectures 7 and 13: A = i <u|grad u>, F = curl A. A point with charge +1 is a tap (F runs out of it), -1 a drain.
Lengths are counted in cells, momenta are angles, energies are in units of the strong bridge t2 = 1 (or of the bridge named in the text), hbar = 1."""
import numpy as np

s0, sx, sy, sz = np.eye(2, dtype=complex), np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1., -1.]).astype(complex)
kr = np.kron; UP = np.array([[0, 1], [0, 0]], complex)                # from room 2 of a floor to room 1 of the next one
P = dict(s=.6, t1=.5, t2=1., t3=1.3)                                  # the building of Lecture 18 with a slightly stronger slanted bridge: only the centre of the map opens and closes


def add(h, d, m):
    h[d] = h.get(d, 0) + m; e = tuple(-x for x in d)
    if e != d: h[e] = h.get(e, 0) + np.asarray(m).conj().T


def building(J, s=P['s'], t1=P['t1'], t2=P['t2'], t3=P['t3']):
    """Floors with two rooms (tau) and an arrow (sigma), as in Lecture 18:
    H = s (sin kx sigma_y - sin ky sigma_x) tau_z + [t1 + t3 (2 - cos kx - cos ky)] tau_x + t2 (bridge from room 2 to room 1 of the floor above) - J sigma_z.  Order: room, arrow."""
    h = {}; add(h, (0, 0, 0), ((t1 + 2 * t3) * kr(sx, s0) - J * kr(s0, sz)) / 1.)
    add(h, (1, 0, 0), .5j * s * kr(sz, sy) - .5 * t3 * kr(sx, s0)); add(h, (0, 1, 0), -.5j * s * kr(sz, sx) - .5 * t3 * kr(sx, s0)); add(h, (0, 0, 1), t2 * kr(UP, s0)); return h


def bloch(h, k):
    """H(k) for an array of momenta (..., 3) (or (..., 2) for a sheet)."""
    k = np.asarray(k, float); X = np.array(list(h.values())); f = np.exp(-1j * (k @ np.array(list(h), float).T)); return (f @ X.reshape(len(X), -1)).reshape(k.shape[:-1] + X.shape[1:])


def slope(h, k, a):
    """dH / dk_a"""
    return bloch({d: -1j * d[a] * x for d, x in h.items()}, k)


def sheet(h, axis, value):
    """the slice in which the momentum of one axis is fixed: a table with two steps."""
    keep = [i for i in range(3) if i != axis]; out = {}
    for d, x in h.items(): e = (d[keep[0]], d[keep[1]]); out[e] = out.get(e, 0) + np.exp(-1j * value * d[axis]) * x
    return out


def direct(h, k, occ=None):
    """distance between the highest filled and the lowest empty level at k."""
    E = np.linalg.eigvalsh(bloch(h, k)); n = occ or E.shape[-1] // 2; return E[..., n] - E[..., n - 1]


def link(a, b): d = np.linalg.det(np.swapaxes(a.conj(), -1, -2) @ b); return d / abs(d)


def chern(h, occ=None, N=30, shift=.013):
    """the whole number of the filled bands of a sheet: phases round the tiles (Fukui, Hatsugai and Suzuki 2005)"""
    k = np.arange(N) * 2 * np.pi / N + shift; K = np.stack(np.meshgrid(k, k, indexing='ij'), -1); u = np.linalg.eigh(bloch(h, K))[1]; u = u[..., :occ or u.shape[-1] // 2]
    r = lambda A, a: np.roll(A, -1, a); a, b = link(u, r(u, 0)), link(u, r(u, 1)); return float(-np.angle(a * r(b, 0) * r(a, 1).conj() * b.conj()).sum() / (2 * np.pi))


def tiles(h, occ=None, M=24, shift=(.0131, .0272, .0393)):
    """the map of the three momenta cut into M x M x M boxes: the flux of the curvature through every tile, [x, y, z][i, j, k] = through the tile normal to that axis at the lower corner of box i, j, k (in units of 2 pi)"""
    g = [2 * np.pi * np.arange(M) / M + s for s in shift]; K = np.stack(np.meshgrid(*g, indexing='ij'), -1); u = np.linalg.eigh(bloch(h, K))[1]; u = u[..., :occ or u.shape[-1] // 2]
    r = lambda A, a: np.roll(A, -1, a); L = [link(u, r(u, a)) for a in range(3)]
    return [-np.angle(L[b] * r(L[c], b) * r(L[b], c).conj() * L[c].conj()) / (2 * np.pi) for b, c in ((1, 2), (2, 0), (0, 1))], g


def boxes(F):
    """what runs out of every box, in whole numbers"""
    return np.rint(sum(np.roll(F[a], -1, a) - F[a] for a in range(3))).astype(int)


def cone(h, k, occ):
    """the two touching levels near a point: d_i = V_ij (k - k0)_j, and the slopes w_j of their mean (the tilt)"""
    u = np.linalg.eigh(bloch(h, k))[1][:, occ - 1:occ + 1]; D = [u.conj().T @ slope(h, k, a) @ u for a in range(3)]
    return np.array([[np.trace(x @ m).real / 2 for m in D] for x in (sx, sy, sz)]), np.array([np.trace(m).real / 2 for m in D])


def settle(h, k, occ, steps=40):
    """walk from k to the touching point: Newton's way, the arrow d of the two levels is driven to zero"""
    for _ in range(steps):
        E, u = np.linalg.eigh(bloch(h, k)); v = u[:, occ - 1:occ + 1]; H = v.conj().T @ bloch(h, k) @ v; d = np.array([np.trace(x @ H).real / 2 for x in (sx, sy, sz)])
        V = np.array([[np.trace(x @ v.conj().T @ slope(h, k, a) @ v).real / 2 for a in range(3)] for x in (sx, sy, sz)]); q = np.linalg.lstsq(V, -d, rcond=None)[0]; n = np.linalg.norm(q); k = k + q * min(1, .15 / max(n, 1e-30))
        if n < 1e-13: break
    E = np.linalg.eigvalsh(bloch(h, k)); return np.mod(k, 2 * np.pi), float(E[occ] - E[occ - 1]), float(E[occ])


def settle_all(h, K, occ, steps=40):
    """the same walk for many starting places at once: places, left gaps, signs of det V"""
    k = np.array(K, float)
    for i in range(steps + 1):
        E, u = np.linalg.eigh(bloch(h, k)); v = u[..., occ - 1:occ + 1]; D = np.stack([v.conj().swapaxes(-1, -2) @ slope(h, k, a) @ v for a in range(3)], 1); gap = E[:, occ] - E[:, occ - 1]
        V = np.stack([D[..., 0, 1].real, -D[..., 0, 1].imag, (D[..., 0, 0] - D[..., 1, 1]).real / 2], 1)                                  # rows d_x, d_y, d_z, columns k_x, k_y, k_z
        if i == steps: return np.mod(k, 2 * np.pi), gap, np.sign(np.linalg.det(V)).astype(int)
        q = (np.linalg.pinv(V) @ np.stack([0 * gap, 0 * gap, gap / 2], -1)[..., None])[..., 0]; n = np.linalg.norm(q, axis=1); k = k + q * np.minimum(1, .15 / np.maximum(n, 1e-30))[:, None]


def points(h, occ=None, M=24):
    """all touching points: boxes out of which a whole number runs, then the exact place and the handedness of the slopes. Rows: k0, charge from the flux, sign of det V, left gap, energy"""
    n = next(iter(h.values())).shape[0]; occ = occ or n // 2; F, g = tiles(h, occ, M); Q = boxes(F); out = []
    for i in np.argwhere(Q != 0):
        k, d, e = settle(h, np.array([g[a][i[a]] for a in range(3)]) + np.pi / M, occ); out.append((k, int(Q[tuple(i)]), int(np.sign(np.linalg.det(cone(h, k, occ)[0]))), d, e))
    return out


def surface(h, q, E, eta=.03, steps=22, U=None):
    """Green's function of the outermost cell of a crystal that fills all depths n3 = 0, 1, 2, ... at the momenta q (..., 2) along the face and the energy E; U = an extra energy (matrix) on the outermost cell.
    The endless crystal is folded in half again and again (Lopez Sancho, Lopez Sancho and Rubio 1985)."""
    q = np.asarray(q, float); n = next(iter(h.values())).shape[0]; p = max(abs(d[2]) for d in h); X = {}
    for d, x in h.items(): X[d[2]] = X.get(d[2], 0) + np.exp(-1j * (q @ np.array(d[:2], float)))[..., None, None] * x
    Z = np.zeros(q.shape[:-1] + (p * n, p * n), complex); H = Z.copy(); T = Z.copy()
    for i in range(p):
        for j in range(p):
            if i - j in X: H[..., i * n:(i + 1) * n, j * n:(j + 1) * n] = X[i - j]
            if p + i - j in X: T[..., i * n:(i + 1) * n, j * n:(j + 1) * n] = X[p + i - j]
    I = (E + 1j * eta) * np.eye(p * n); es = H.copy(); e = H.copy(); b = T; a = T.conj().swapaxes(-1, -2)
    for _ in range(steps):
        g = np.linalg.inv(I - e); ag, bg = a @ g, b @ g; es = es + ag @ b; e = e + ag @ b + bg @ a; a, b = ag @ a, bg @ b
    if U is not None: es[..., :n, :n] += U
    return np.linalg.inv(I - es)[..., :n, :n]


def density(h, q, E, eta=.03, U=None): return -np.trace(surface(h, q, E, eta, U=U), axis1=-2, axis2=-1).imag / np.pi


def turned(h, A):
    """the same crystal counted with three other steps, the rows of A (their determinant is 1 or -1)"""
    B = np.rint(np.linalg.inv(np.array(A, float))).astype(int); out = {}
    for d, x in h.items(): e = tuple(int(q) for q in np.array(d) @ B); out[e] = out.get(e, 0) + x
    return out


def strip(h, k, W):
    """a sheet W cells wide with hard walls, endless along its second step, momentum k"""
    n = next(iter(h.values())).shape[0]; H = np.zeros((W * n, W * n), complex)
    for (a, b), x in h.items():
        for i in range(max(0, -a), min(W, W - a)): H[(i + a) * n:(i + a + 1) * n, i * n:(i + 1) * n] += np.exp(-1j * k * b) * x
    return H


NEAR = ((1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (1, -1, 0), (0, 1, 1), (0, 1, -1), (1, 0, 1), (-1, 0, 1))


def turn(n):
    """the film played backwards acts as TR = U K, U = -i s_y on the arrow (order: arrow, orbital)"""
    return kr(-1j * sy, np.eye(n))


def lot(rng, kind, n=2, size=1.):
    """a crystal drawn by lot, 2n amplitudes in a cell. kind: 'free' = nothing kept; 'film' = its own film played backwards; 'centre' = a centre of symmetry (n round, n with two lobes); 'both'."""
    U = turn(n); C = kr(np.eye(2), np.diag([1.] * (n - n // 2) + [-1.] * (n // 2))); G = lambda: rng.normal(size=(2 * n, 2 * n)) + 1j * rng.normal(size=(2 * n, 2 * n)); h = {}
    x = G(); add(h, (0, 0, 0), size * (x + x.conj().T) / 2)
    for d in NEAR: add(h, d, size * G() / 2)
    if kind in ('film', 'both'): h = {d: (x + U @ x.conj() @ U.conj().T) / 2 for d, x in h.items()}
    if kind in ('centre', 'both'): h = {d: (x + C @ h[tuple(-q for q in d)] @ C) / 2 for d, x in h.items()}
    return h


def even(rng, n):
    """a matrix by lot that is the same in the film played backwards"""
    x = rng.normal(size=(2 * n, 2 * n)) + 1j * rng.normal(size=(2 * n, 2 * n)); U = turn(n); return (x + U @ x.conj() @ U.conj().T) / 2


def broken():
    """the crystal of Lecture 22 without a centre whose gap is closed at four single points (order: arrow, orbital), and the energy of the points"""
    r = np.random.default_rng(227284024); m = r.uniform(-.8, .4); v = 1.6; h = {}; add(h, (0, 0, 0), (m + 6) * kr(s0, sz))
    for d, w, A in (((1, 0, 0), v, kr(sy, sx)), ((0, 1, 0), -v, kr(sx, sx)), ((0, 0, 1), v, kr(s0, sy))): add(h, d, -kr(s0, sz) + .5j * w * A)
    x = even(r, 2); add(h, (0, 0, 0), .3 * (x + x.conj().T) / 2)
    for d in NEAR: add(h, d, .3 * even(r, 2) / 2)
    return h, .342
