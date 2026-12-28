"""sheet.py: the sheet of Lecture 19 and nothing else: two copies of Lecture 16's sheet, one for the electrons whose arrow (spin) points up, one for those whose arrow points down.

A honeycomb of atoms, two in every house. An electron on an atom has two amplitudes, up and down.  sigma = matrices of Pauli for its arrow.
    bridges     to the three neighbours, amplitude -1 (our unit of energy, t).  With s > 0 the bridge also turns the arrow (Lecture 17): a step along the unit vector d has the amplitude  -1 + i s (sigma_y d_x - sigma_x d_y).
    shortcuts   to the six next neighbours, strength s2 (t' in the notes).  Along an arrow, which runs counter-clockwise round the middle of a hexagon, the clock turns by phi = + 90 degrees when the electron's arrow is up
                and by - 90 degrees when it is down:  amplitude  - s2 exp(i phi sigma_z) = - i s2 sigma_z,   against the arrow  + i s2 sigma_z.
    hills       a number on every atom, the same for both arrows of the electron.   m raises the first atom of every house and lowers the second.
    magnet      - J . sigma on chosen atoms; J = vector.  This is the only term here that a film played backwards changes.
Film backwards:  T (a, b) = (- b*, a*)  on every atom.  Units: length of a bridge = 1, hbar = 1, energies in units of t.  Order of the amplitudes: atom, arrow."""
import numpy as np, scipy.sparse as S
from math import pi, sqrt
S0, SX, SY, SZ = np.eye(2, dtype=complex), np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1., -1]).astype(complex)
A1, A2 = sqrt(3) * np.array([.5, sqrt(3) / 2]), sqrt(3) * np.array([-.5, sqrt(3) / 2]); HOUSE = 3 * sqrt(3) / 2             # steps from a house to its neighbours; area of a house


def back(psi):
    """the film played backwards"""
    p = psi.reshape(-1, 2, *psi.shape[1:]); return np.stack([-p[:, 1].conj(), p[:, 0].conj()], 1).reshape(psi.shape)


def atoms(nx, ny):
    """nx houses wide, ny rows high. x, y of all atoms, in the order row, column, first or second atom of the house"""
    j, i = np.meshgrid(np.arange(ny), np.arange(nx), indexing='ij'); x = sqrt(3) * (i + (j % 2) / 2); y = 1.5 * j; return np.stack([x, x], -1).ravel(), np.stack([y, y + 1.], -1).ravel()


def jumps(nx, ny, wrap=(False, False)):
    """every jump once: (from, to, dx, dy, kind).  kind 0 = bridge from a second to a first atom, kind 1 = shortcut along its arrow.  The way back is the adjoint"""
    n = lambda j, i, s: 2 * (j * nx + i) + s; j, i = (v.ravel() for v in np.meshgrid(np.arange(ny), np.arange(nx), indexing='ij')); q = sqrt(3); out = [(n(j, i, 1), n(j, i, 0), 0. * i, 0. * i - 1, 0 * i)]
    def add(a, b, dj, right, dx, dy, kind):                                  # right: houses to the right in the row dj higher (every second row stands half a house to the right)
        j2 = j + dj; i2 = i + (right if dj % 2 == 0 else (j % 2) + right); ok = np.ones(len(i), bool)
        if wrap[0]: i2 = i2 % nx
        else: ok &= (i2 >= 0) & (i2 < nx)
        if wrap[1]: j2 = j2 % ny
        else: ok &= (j2 >= 0) & (j2 < ny)
        out.append((n(j, i, a)[ok], n(j2, i2, b)[ok], np.full(ok.sum(), dx), np.full(ok.sum(), dy), np.full(ok.sum(), kind)))
    add(1, 0, 1, 0, q / 2, .5, 0); add(1, 0, 1, -1, -q / 2, .5, 0)
    add(0, 0, 0, 1, q, 0., 1); add(0, 0, 1, -1, -q / 2, 1.5, 1); add(0, 0, -1, -1, -q / 2, -1.5, 1)
    add(1, 1, 0, -1, -q, 0., 1); add(1, 1, -1, 0, q / 2, -1.5, 1); add(1, 1, 1, 0, q / 2, 1.5, 1)
    return [np.concatenate([o[k] for o in out]) for k in range(5)]


def trim(nx, ny, keep=None, wrap=(False, False)):
    """an atom that hangs by one bridge falls off: mask of the atoms that keep two or three bridges"""
    a, b, _, _, kind = jumps(nx, ny, wrap); a, b = a[kind == 0], b[kind == 0]; keep = np.ones(2 * nx * ny, bool) if keep is None else keep.copy()
    while True:
        ok = keep[a] & keep[b]; n = np.bincount(a[ok], minlength=len(keep)) + np.bincount(b[ok], minlength=len(keep)); new = keep & (n >= 2)
        if (new == keep).all(): return keep
        keep = new


def matrix(nx, ny, s2=.1, s=0., m=0., hills=None, J=None, wrap=(False, False), keep=None, extra=None):
    """sparse matrix of a piece.  s2, s, m: a number, or an array with one number per atom (on a jump: the mean of its two ends).  hills: array.  J: array (atoms, 3) or a vector.  extra(x, y, dx, dy): one more turn of the clock on every jump"""
    a, b, dx, dy, kind = jumps(nx, ny, wrap); N = 2 * nx * ny; x, y = atoms(nx, ny); f = lambda q: (np.full(N, float(q)) if np.ndim(q) == 0 else np.asarray(q, float)); mean = lambda q: (f(q)[a] + f(q)[b]) / 2
    br = (kind == 0)[:, None, None]; V = np.where(br, -S0 + 1j * mean(s)[:, None, None] * (dx[:, None, None] * SY - dy[:, None, None] * SX), -1j * mean(s2)[:, None, None] * SZ)
    if extra is not None: V = V * np.exp(1j * extra(x[a], y[a], dx, dy))[:, None, None]
    r, c, v = [], [], []
    for p in (0, 1):
        for q in (0, 1): r.append(2 * b + p); c.append(2 * a + q); v.append(V[:, p, q])
    H = S.csr_matrix((np.concatenate(v), (np.concatenate(r), np.concatenate(c))), (2 * N, 2 * N)); H = H + H.conj().T; o = f(m) * np.tile([1., -1.], N // 2) + (0 if hills is None else hills); D = np.repeat(o, 2).astype(complex); up = None
    if J is not None: J = np.broadcast_to(np.asarray(J, float), (N, 3)); D = D - (J[:, 2][:, None] * np.array([1., -1.])).ravel(); up = np.zeros(2 * N - 1, complex); up[::2] = -(J[:, 0] - 1j * J[:, 1])
    H = H + S.diags(D) + (S.diags([up, up.conj()], [1, -1]) if up is not None else 0); H = H.tocsr()
    if keep is None: return H
    k = np.repeat(keep, 2); return H[k][:, k]


def cell(k1, k2, s2, s=0., m=0.):
    """the 4 x 4 matrix of the endless sheet for the wave exp(i k1 n1 + i k2 n2): sums over the jumps.  Order: first up, first down, second up, second down"""
    k1, k2 = np.broadcast_arrays(np.asarray(k1, float), np.asarray(k2, float)); H = np.zeros(k1.shape + (4, 4), complex); e = lambda n, l: np.exp(-1j * (n * k1 + l * k2))[..., None, None]
    for (n, l), (dx, dy) in (((0, 0), (0., -1.)), ((1, 0), (sqrt(3) / 2, .5)), ((0, 1), (-sqrt(3) / 2, .5))): H[..., 0:2, 2:4] += e(n, l) * (-S0 + 1j * s * (dx * SY - dy * SX))       # second atom of a house -> first atom of the house (n, l) further
    H[..., 2:4, 0:2] = np.swapaxes(H[..., 0:2, 2:4].conj(), -1, -2)
    for n, l in ((1, -1), (0, 1), (-1, 0)): H[..., 0:2, 0:2] += -1j * s2 * SZ * (e(n, l) - e(-n, -l)); H[..., 2:4, 2:4] += -1j * s2 * SZ * (e(-n, -l) - e(n, l))
    H[..., 0:2, 0:2] += m * S0; H[..., 2:4, 2:4] -= m * S0; return H


def smooth(nx, ny, size, seed, wrap=(False, False)):
    """random hills: one number per atom, mean 0, spread evenly between -1 and 1; size = width of a hill in bridges"""
    from scipy.ndimage import gaussian_filter
    x, y = atoms(nx, ny); g = np.random.default_rng(seed); X, Y = int(x.max()) + 3, int(y.max()) + 3; z = gaussian_filter(g.normal(size=(X, Y)), size, mode='wrap' if wrap[0] else 'reflect'); v = z[np.rint(x).astype(int), np.rint(y).astype(int)]; o = np.empty(len(v)); o[np.argsort(v, kind='stable')] = (2 * np.arange(len(v)) + 1) / len(v) - 1; return o


def go(H, psi, time, bound):
    """exp(-i H time) psi, Chebyshev series; bound = something larger than every |energy|"""
    from scipy.special import jv
    z = bound * time; n = int(z + 12 * z**(1 / 3) + 20); a, b = psi, (H @ psi) / bound; out = jv(0, z) * a - 2j * jv(1, z) * b
    for k in range(2, n): a, b = b, 2 * (H @ b) / bound - a; out = out + 2 * (-1j)**k * jv(k, z) * b
    return out


def sieve(H, psi, E0, width, bound):
    """exp(-(H - E0)^2 / (2 width^2)) psi: keeps only the energies near E0. Chebyshev series of a Gaussian"""
    M = int(9 * bound / width); q = np.cos(pi * (np.arange(M) + .5) / M); f = np.exp(-(bound * q - E0)**2 / (2 * width**2)); c = np.array([2 / M * np.sum(f * np.cos(pi * k * (np.arange(M) + .5) / M)) for k in range(M)]); c[0] /= 2
    a, b = psi, (H @ psi) / bound; out = c[0] * a + c[1] * b
    for k in range(2, M):
        if k > 6 * bound / width and abs(c[k]) < 1e-14: break
        a, b = b, 2 * (H @ b) / bound - a; out = out + c[k] * b
    return out
