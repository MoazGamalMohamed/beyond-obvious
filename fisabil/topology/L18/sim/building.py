"""building.py: the crystal of this lecture and nothing else: sheets stacked like the floors of a building.

Every floor has two sheets, room 1 below and room 2 above. In both sheets the electron walks on a square lattice, and a bridge of strength s turns its spin (Lecture 17), but the two rooms turn it in opposite senses: +s and -s.
    inside a floor: a weak bridge t1 between its two rooms, together with slanted bridges of strength t3 between them, one for every step in the sheet;       between floors: a strong bridge t2 from room 2 of one floor to room 1 of the next one.
    the arrows of the magnet: energy -J M.sigma on every floor (J may differ from floor to floor), arrows along the normal.
At the momentum k = (k_x, k_y) the matrix of a floor is
    inside    H0 = s (sin kx sigma_y - sin ky sigma_x) tau_z + [t1 + t3 (2 - cos kx - cos ky)] tau_x - J sigma_z
    upwards   the amplitude t2 from room 2 of a floor to room 1 of the floor above it.
tau: the two rooms (tau_z = +1 room 1, -1 room 2), sigma: the spin. So the floors at k = 0 are the SSH chain of Lecture 8, once for every spin.
Order of the amplitudes: floor, room, spin.  Units: side of the house = 1, hbar = 1, energies in units of t2."""
import numpy as np
S0, SX, SY, SZ = np.eye(2, dtype=complex), np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1., -1]).astype(complex)
K = np.kron; UP = np.array([[0, 1], [0, 0]], complex)                        # from room 2 to room 1
P = dict(s=.6, t1=.5, t2=1., t3=.8)


def inside(kx, ky, J, s=P['s'], t1=P['t1'], t3=P['t3'], **_):
    e = lambda a: np.asarray(a, float)[..., None, None]
    return e(s * np.sin(kx)) * K(SZ, SY) - e(s * np.sin(ky)) * K(SZ, SX) + e(t1 + t3 * (2 - np.cos(kx) - np.cos(ky))) * K(SX, S0) - J * K(S0, SZ)


def slope(kx, ky, s=P['s'], t3=P['t3'], **_):
    """d H0 / d kx and d H0 / d ky; they act inside a floor only"""
    e = lambda a: np.asarray(a, float)[..., None, None]
    return e(s * np.cos(kx)) * K(SZ, SY) + e(t3 * np.sin(kx)) * K(SX, S0), -e(s * np.cos(ky)) * K(SZ, SX) + e(t3 * np.sin(ky)) * K(SX, S0)


def film(kx, ky, J, t2=P['t2'], **q):
    """the matrix of a film; J = one number for every floor, from the lowest to the highest"""
    J = np.atleast_1d(np.asarray(J, float)); N = len(J); kx, ky = np.broadcast_arrays(kx, ky); H = np.zeros(kx.shape + (4 * N, 4 * N), complex)
    for n in range(N):
        H[..., 4 * n:4 * n + 4, 4 * n:4 * n + 4] = inside(kx, ky, J[n], **q)
        if n < N - 1: H[..., 4 * n + 4:4 * n + 8, 4 * n:4 * n + 4] = t2 * K(UP, S0); H[..., 4 * n:4 * n + 4, 4 * n + 4:4 * n + 8] = t2 * K(UP, S0).T.conj()
    return H


def layers(J, N=60, half=np.pi, **q):
    """Push every electron with the same force along +x and count the current to the side in every floor: sigma_H of floor n in units of e^2/h, half of the seats occupied.  Kubo's sum over pairs of states (Lecture 13); no Berry curvature, no cone, no faces are named."""
    J = np.atleast_1d(np.asarray(J, float)); M = len(J); g = (np.arange(N) + .5) / N * 2 * half - half; s = np.zeros(M); gap = 9.
    for kx in g:
        E, U = np.linalg.eigh(film(kx, g, J, **q)); X, Y = slope(np.full(N, kx), g, **q); o = 2 * M; gap = min(gap, float((E[:, o] - E[:, o - 1]).min())); V = U.reshape(N, M, 4, 4 * M)
        vx = np.einsum('kfai,kab,kfbj->kij', V.conj(), X, V, optimize=True); de = E[:, :, None] - E[:, None, :]
        for f in range(M):
            vy = np.einsum('kai,kab,kbj->kij', V[:, f].conj(), Y, V[:, f], optimize=True)
            s[f] += float(np.sum(-2 * np.imag(vx[:, :o, o:] * np.swapaxes(vy, 1, 2)[:, :o, o:]) / de[:, :o, o:] ** 2))
    return s * (2 * half / N) ** 2 / (2 * np.pi), gap


def chern(H, occ, N=24):
    """the whole number of the occ lowest bands: phases round the tiles of the torus (Fukui, Hatsugai, Suzuki 2005); H(kx, ky) = matrices"""
    k = np.arange(N) * 2 * np.pi / N + .013; x, y = np.meshgrid(k, k, indexing='ij'); E, U = np.linalg.eigh(H(x, y)); U = U[..., :occ]
    link = lambda A, B: (lambda d: d / abs(d))(np.linalg.det(np.swapaxes(A.conj(), -1, -2) @ B)); r = lambda A, a: np.roll(A, -1, a)
    a, b = link(U, r(U, 0)), link(U, r(U, 1)); F = -np.angle(a * r(b, 0) * r(a, 1).conj() * b.conj()); return float(F.sum() / (2 * np.pi)), float((E[..., occ] - E[..., occ - 1]).min())
