"""haldane.py: the sheet that every program of this lecture uses (except fountain.py, which starts from the full equation). Lecture 15's honeycomb with two additions:
the first atom raised by m and the second lowered by m, and a shortcut from every atom to its six next neighbours of the same kind.

Units: length of a bridge b = 1, strength of a bridge t = 1, hbar = 1. Real numbers in graphene: b = 0.142 nm, t = 3 eV.
House (n1, n2) stands at n1 A1 + n2 A2; first atom at the corner, second atom one bridge above it. With psi(house) = exp(i k1 n1 + i k2 n2) (psi1, psi2) the bridges give, as in Lecture 15,
    E psi2 = - h psi1,   E psi1 = - h* psi2,   h = 1 + exp(i k1) + exp(i k2).
Shortcuts: a jump along an arrow has the amplitude - s exp(+ i phi), against it - s exp(- i phi). The arrows run counter-clockwise round the middle of every hexagon:
from a first atom along B1 = A1 - A2, B2 = A2, B3 = - A1, from a second atom along - B1, - B2, - B3. Everything else (energies, masses at the tips, whole numbers, streets) has to come out."""
import numpy as np
from math import pi, sqrt

A1, A2 = sqrt(3) * np.array([.5, sqrt(3) / 2]), sqrt(3) * np.array([-.5, sqrt(3) / 2]); HOUSE = 3 * sqrt(3) / 2; V = 1.5       # V: the formula 3 b t / (2 hbar), used only in comparisons
TIP = np.array([4 * pi / (3 * sqrt(3)), 0.])                                                                                 # first valley K; the second one stands at - TIP
ARROWS = ((1, -1), (0, 1), (-1, 0))                                                                                          # B1, B2, B3 in houses (n1, n2)


def steps(k): k = np.asarray(k, float); return k @ A1, k @ A2


def cell(k1, k2, m, s, phi, t=1.):
    """the 2 x 2 matrix as four numbers (up, side, side*, down): sums over the jumps, no formula of the lecture"""
    k1, k2 = np.asarray(k1, float), np.asarray(k2, float); a = sum(-s * np.exp(1j * phi) * np.exp(-1j * (n * k1 + l * k2)) - s * np.exp(-1j * phi) * np.exp(1j * (n * k1 + l * k2)) for n, l in ARROWS); b = sum(-s * np.exp(1j * phi) * np.exp(1j * (n * k1 + l * k2)) - s * np.exp(-1j * phi) * np.exp(-1j * (n * k1 + l * k2)) for n, l in ARROWS)
    side = -t * (1 + np.exp(-1j * k1) + np.exp(-1j * k2)); return m + a.real, side, side.conj(), -m + b.real


def parts(k1, k2, m, s, phi):
    """d0, dx, dy, dz with H = d0 + d . sigma"""
    a, c, _, b = cell(k1, k2, m, s, phi); return (a + b) / 2, c.real, -c.imag, (a - b) / 2


def low(dx, dy, dz):
    """lower state of d . sigma, written in one of two ways so that it never becomes 0 / 0"""
    e = np.sqrt(dx * dx + dy * dy + dz * dz); up = dz < 0; a, b = np.where(up, dz - e, -(dx - 1j * dy)), np.where(up, dx + 1j * dy, dz + e); n = np.sqrt(np.abs(a)**2 + np.abs(b)**2); return np.stack([a / n, b / n], -1)


def tiles(u, wrap=True):
    """phase round every tile of a grid of states u[..., x, y, 2], counter-clockwise (Lecture 7)"""
    if wrap: a, b = u, np.roll(u, -1, -3); d = np.roll(u, -1, -2); c = np.roll(d, -1, -3)
    else: a, b, c, d = u[..., :-1, :-1, :], u[..., 1:, :-1, :], u[..., 1:, 1:, :], u[..., :-1, 1:, :]
    o = lambda p, q: np.sum(p.conj() * q, -1); return -np.angle(o(a, b) * o(b, c) * o(c, d) * o(d, a))


def atoms(nx, ny):
    """a rectangular piece, nx houses wide and ny rows high. Positions x, y of the atoms [row][column][first, second]"""
    j, i = np.meshgrid(np.arange(ny), np.arange(nx), indexing='ij'); x = sqrt(3) * (i + (j % 2) / 2); y = 1.5 * j; return np.stack([x, x], -1), np.stack([y, y + 1.], -1)


def jumps(nx, ny, wrap=(False, False)):
    """all jumps of the piece as (from, to, dx, dy, kind); kind 0 = bridge second -> first, kind 1 = shortcut along an arrow. The jumps back are the complex conjugates"""
    n = lambda j, i, s: 2 * (j * nx + i) + s; j, i = (v.ravel() for v in np.meshgrid(np.arange(ny), np.arange(nx), indexing='ij')); out = [(n(j, i, 1), n(j, i, 0), 0. * i, 0. * i - 1, 0 * i)]
    def add(s0, s1, dj, right, dx, dy, kind):                                                                                # right: how many houses to the right in the row dj higher (rows are moved by half a house in turn)
        j2 = j + dj; i2 = i + (right if dj % 2 == 0 else (j % 2) + right); ok = np.ones(len(i), bool)
        if wrap[0]: i2 = i2 % nx
        else: ok &= (i2 >= 0) & (i2 < nx)
        if wrap[1]: j2 = j2 % ny
        else: ok &= (j2 >= 0) & (j2 < ny)
        out.append((n(j, i, s0)[ok], n(j2, i2, s1)[ok], np.full(ok.sum(), dx), np.full(ok.sum(), dy), np.full(ok.sum(), kind)))
    q = sqrt(3); add(1, 0, 1, 0, q / 2, .5, 0); add(1, 0, 1, -1, -q / 2, .5, 0)                                              # bridges to the first atoms of the houses along A1 and along A2
    add(0, 0, 0, 1, q, 0., 1); add(0, 0, 1, -1, -q / 2, 1.5, 1); add(0, 0, -1, -1, -q / 2, -1.5, 1)                          # first atoms: arrows A1 - A2 (0 degrees), A2 (120), - A1 (240)
    add(1, 1, 0, -1, -q, 0., 1); add(1, 1, -1, 0, q / 2, -1.5, 1); add(1, 1, 1, 0, q / 2, 1.5, 1)                            # second atoms: the opposite three
    return [np.concatenate([o[k] for o in out]) for k in range(5)]


def matrix(nx, ny, m=0., s=0., phi=pi / 2, wrap=(False, False), onsite=None, keep=None, extra=None):
    """sparse matrix of the piece. m, s, phi: numbers, or functions of the place (x, y) of the middle of the jump. keep: True for the atoms that are there. extra(x, y, dx, dy): one more turn of the clock on every jump"""
    import scipy.sparse as S
    a, b, dx, dy, kind = jumps(nx, ny, wrap); X, Y = (v.ravel() for v in atoms(nx, ny)); N = 2 * nx * ny; f = lambda q, x, y: q(x, y) if callable(q) else np.full(len(x), float(q)); mx, my = X[a] + dx / 2, Y[a] + dy / 2
    v = np.where(kind == 0, -1. + 0j, -f(s, mx, my) * np.exp(1j * f(phi, mx, my)))
    if extra is not None: v = v * np.exp(1j * extra(X[a], Y[a], dx, dy))
    H = S.csr_matrix((v, (b, a)), (N, N)); H = H + H.conj().T; o = f(m, X, Y) * np.tile([1., -1.], nx * ny)
    if onsite is not None: o = o + onsite
    H = (H + S.diags(o.astype(complex))).tocsr()
    return H if keep is None else H[keep][:, keep]


def trim(nx, ny, keep=None, wrap=(False, False)):
    """an atom that hangs by one bridge falls off: mask of the atoms that keep two or three bridges (the border then is the one that chemists call zigzag, below and above)"""
    a, b, _, _, kind = jumps(nx, ny, wrap); a, b = a[kind == 0], b[kind == 0]; keep = np.ones(2 * nx * ny, bool) if keep is None else keep.copy()
    while True:
        ok = keep[a] & keep[b]; n = np.bincount(a[ok], minlength=len(keep)) + np.bincount(b[ok], minlength=len(keep)); new = keep & (n >= 2)
        if (new == keep).all(): return keep
        keep = new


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


if __name__ == '__main__':                                                                                                  # the finite sheet and the small matrix must agree: a ring of 6 x 6 houses has the energies of 36 momenta
    rng = np.random.default_rng(1)
    for _ in range(3):
        m, s, phi = rng.uniform(-1, 1), rng.uniform(0, .4), rng.uniform(-pi, pi); e = np.sort(np.linalg.eigvalsh(matrix(6, 6, m, s, phi, (True, True)).toarray())); out = []
        for i in range(6):
            for j in range(6):
                kx, ky = 2 * pi * i / (6 * sqrt(3)), 2 * pi * j / 9.; k1, k2 = steps(np.array([kx, ky])); a, b, c, d = cell(k1, k2, m, s, phi); out += list(np.linalg.eigvalsh(np.array([[a, b], [c, d]])))
        print('m %.3f s %.3f phi %.3f: largest difference of 72 energies %.1e; hermitian %.1e' % (m, s, phi, np.abs(np.sort(out) - e).max(), abs(matrix(6, 6, m, s, phi, (True, True)) - matrix(6, 6, m, s, phi, (True, True)).conj().T).max()))
    k1, k2 = rng.uniform(-pi, pi, 1000), rng.uniform(-pi, pi, 1000); d0, dx, dy, dz = parts(k1, k2, .3, .2, .7); hh = 1 + np.exp(1j * k1) + np.exp(1j * k2)
    print('against the formulas of the lecture: d0 %.1e, dx %.1e, dy %.1e, dz %.1e' % (np.abs(d0 + 2 * .2 * np.cos(.7) * (np.cos(k1) + np.cos(k2) + np.cos(k1 - k2))).max(), np.abs(dx + hh.real).max(), np.abs(dy + hh.imag).max(), np.abs(dz - .3 - 2 * .2 * np.sin(.7) * (np.sin(k1) - np.sin(k2) - np.sin(k1 - k2))).max()))
