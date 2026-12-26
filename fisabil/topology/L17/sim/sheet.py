"""sheet.py: the two sheets that every program of this lecture uses, and nothing else: atoms, bridges, the arrows of the magnet, and the bridge that turns a spin.

Sheet 1 (one magnetic atom in every house, square lattice). Two amplitudes per house: spin up and spin down.
    bridges -t to the four neighbours; energy -J M.sigma (the electron prefers the direction M of the magnet's arrow); a jump by one step d also turns the spin: amplitude  i s (sigma x d)_z / 2.
Sheet 2 (two magnetic atoms in every house, first atom at (0, 0), second at (1/2, 1/2)). Four amplitudes per house.
    bridges -t between the two atoms (four of them, along the diagonals), and between atoms of one kind: -t1 along one axis and -t2 along the other. The atoms that carry no arrow stand on the strong axis:
    along x for the first atom, along y for the second. So a quarter turn exchanges the two atoms.
    energy -J n.sigma on the first atom and -(+-1) J n.sigma on the second: + for a ferromagnet, - for opposite arrows.  With t1 = t2 the two surroundings are the same: an ordinary antiferromagnet.
    a jump between the two atoms along the unit vector d turns the spin: i s (sigma x d)_z.
Units: a = 1 (side of the house), hbar = 1, energies in units of the bridge t of sheet 1 and of t1 of sheet 2. momenta k = (k_x, k_y) in radians per house.
From H(k) alone: energies, states, and the curvature F = i (<dx u|dy u> - <dy u|dx u>) summed over the pairs of bands. No formula of the lecture is used here."""
import numpy as np

S0, SX, SY, SZ = np.eye(2, dtype=complex), np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1., -1]).astype(complex)
P1, P2, TX = np.diag([1., 0]).astype(complex), np.diag([0, 1.]).astype(complex), np.array([[0, 1], [1, 0]], complex)
e = lambda a: np.asarray(a, float)[..., None, None]


def arrow(theta, phi): t, p = np.radians([theta, phi]); return np.array([np.sin(t) * np.cos(p), np.sin(t) * np.sin(p), np.cos(t)])


def one(kx, ky, M=(0, 0, 1.), t=1., J=1., s=1.):
    """sheet 1; adding up the four jumps gives H = -2t (cos kx + cos ky) - J M.sigma + s (sin kx sigma_y - sin ky sigma_x)"""
    kx, ky = e(kx), e(ky); h = -J * (M[0] * SX + M[1] * SY + M[2] * SZ) + 0 * kx
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)): h = h + np.exp(1j * (kx * dx + ky * dy)) * (-t * S0 + .5j * s * (SX * dy - SY * dx))
    return h


def two(kx, ky, n=(0, 0, 1.), kind='alter', t=.5, t1=1., t2=-.3, J=2., s=.4):
    """sheet 2; kind = 'ferro', 'antiferro' (same surroundings, opposite arrows) or 'alter' (surroundings turned by a quarter turn, opposite arrows)"""
    kx, ky = e(kx), e(ky); second = 1 if kind == 'ferro' else -1; m = n[0] * SX + n[1] * SY + n[2] * SZ
    if kind == 'antiferro': t1 = t2 = (t1 + t2) / 2
    h = -J * np.kron(P1 + second * P2, m) + 0 * kx
    for g in (1, -1):
        h = h - np.exp(1j * kx * g) * np.kron(t1 * P1 + t2 * P2, S0) - np.exp(1j * ky * g) * np.kron(t2 * P1 + t1 * P2, S0)
        for f in (1, -1): d = np.array([g, f]) / np.sqrt(2); h = h + np.exp(.5j * (kx * g + ky * f)) * np.kron(TX, -t * S0 + 1j * s * (SX * d[1] - SY * d[0]))
    return h


def grid(N, off=.5): q = -np.pi + (np.arange(N) + off) * 2 * np.pi / N; return np.meshgrid(q, q, indexing='ij')


def bands(H, X, Y, step=1e-5):
    """energies (sorted), states and curvature of every band at the momenta X, Y. Velocities are differences of H itself."""
    E, U = np.linalg.eigh(H(X, Y)); V = np.conj(np.swapaxes(U, -1, -2))
    vx, vy = (V @ (H(X + step * a, Y + step * b) - H(X - step * a, Y - step * b)) @ U / (2 * step) for a, b in ((1, 0), (0, 1)))
    d = E[..., :, None] - E[..., None, :]; far = abs(d) > 1e-9; w = np.where(far, 1 / np.where(far, d, 1)**2, 0)
    return E, U, (1j * (vx * np.swapaxes(vy, -1, -2) - vy * np.swapaxes(vx, -1, -2)) * w).sum(-1).real, np.einsum('...ii->...i', vy).real


def hall(E, F, mu): """sum of the curvature below mu, in units of e^2 / h"""; return float((F * (E < mu)).sum() * (2 * np.pi / E.shape[0])**2 / (2 * np.pi))
