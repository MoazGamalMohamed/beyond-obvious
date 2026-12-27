"""model.py : the building of Lectures 18 and 23, the tools that find its touching points, and the same crystal in a magnetic field.

A crystal is a table of bridges {(d1, d2, d3): matrix}: the matrix takes an electron from a cell to the cell d1, d2, d3 steps away along x, y, z.
    H(k) = sum over d of matrix * exp(-i k.d),   k = (kx, ky, kz), three angles
Curvature is that of the filled bands, with the signs of Lectures 7 and 13: A = i <u|grad u>, F = curl A. A point with charge +1 is a tap (F runs out of it), -1 a drain.
Lengths are counted in cells, momenta are angles, energies are in units of the strong bridge t2 = 1, hbar = 1. The electron's charge is -e."""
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


def points(h, occ=None, M=24):
    """all touching points: boxes out of which a whole number runs, then the exact place and the handedness of the slopes. Rows: k0, charge from the flux, sign of det V, left gap, energy"""
    n = next(iter(h.values())).shape[0]; occ = occ or n // 2; F, g = tiles(h, occ, M); Q = boxes(F); out = []
    for i in np.argwhere(Q != 0):
        k, d, e = settle(h, np.array([g[a][i[a]] for a in range(3)]) + np.pi / M, occ); out.append((k, int(Q[tuple(i)]), int(np.sign(np.linalg.det(cone(h, k, occ)[0]))), d, e))
    return out


def in_field(h, q, k, p=1):
    """H in a magnetic field along +z, flux p/q (in units of h/e) through every tile of the x-y plane. Vector potential A = (0, B x, 0); an electron that goes dy steps along y at the place x
    gets the phase exp(-2 pi i (p/q) x dy) (its charge is -e), x taken in the middle of the way. The new cell holds q old cells along x. k (..., 3): kx, ky, kz. Order: place x, then the inner amplitudes."""
    k = np.asarray(k, float); n = next(iter(h.values())).shape[0]; H = np.zeros(k.shape[:-1] + (q * n, q * n), complex); f = p / q
    for (a, b, c), m in h.items():
        w = np.exp(-1j * (k @ np.array([a, b, c], float)))
        for x in range(q):
            y = (x + a) % q; H[..., y * n:(y + 1) * n, x * n:(x + 1) * n] += (w * np.exp(-2j * np.pi * f * b * (x + a / 2)))[..., None, None] * m
    return H
