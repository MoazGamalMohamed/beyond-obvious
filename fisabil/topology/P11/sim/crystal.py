"""model.py : crystals with three momenta that the film played backwards cannot tell from themselves (time reversal kept), and the tools that Lecture 22 needs.

A crystal is a table of bridges {(d1, d2, d3): matrix}: the matrix takes an electron from a cell to the cell d1, d2, d3 steps away along x, y, z.
    H(k) = sum over d of matrix * exp(-i k.d),   k = (kx, ky, kz), three angles
The order inside a cell is arrow up (n orbitals), then arrow down (n orbitals). The film played backwards acts as TR = U K, U = -i s_y on the arrow:
    a crystal keeps time reversal if every matrix h satisfies  U h* U^+ = h.
Fixing one momentum at 0 or pi leaves a sheet with its own film; the counting programs of Lecture 21 (packets, middle, tiles) are then asked about that sheet.
Lengths are counted in cells, momenta are angles, energies are in units of b."""
import numpy as np

s0, sx, sy, sz = np.eye(2, dtype=complex), np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1., -1.]).astype(complex)
kr = np.kron; PARITY = np.diag([1., -1, 1, -1])                       # round +, two lobes -, for both arrows
POINTS = np.array([(a, b, c) for c in (0, 1) for b in (0, 1) for a in (0, 1)]) * np.pi      # the eight corners of the cube


def turn(n):
    """U for n orbitals in a cell."""
    return kr(-1j * sy, np.eye(n))


def keeps(h):
    """largest distance of the crystal from its own film played backwards."""
    U = turn(next(iter(h.values())).shape[0] // 2); return max(np.abs(U @ x.conj() @ U.conj().T - x).max() for x in h.values())


def add(h, d, m):
    h[d] = h.get(d, 0) + m; e = tuple(-x for x in d)
    if e != d: h[e] = h.get(e, 0) + m.conj().T


def block(m, b=(1., 1., 1.), v=(1., 1., 1.), J=0.):
    """The crystal of the lecture. Orbitals round (+) and two lobes (-).
    H = [m + 2 sum_i b_i (1 - cos k_i)] tau_z + vx sin kx s_y tau_x - vy sin ky s_x tau_x + vz sin kz tau_y  (+ J s_z: a magnet, breaks time reversal)"""
    h = {}; add(h, (0, 0, 0), (m + 2 * sum(b)) * kr(s0, sz) + J * kr(sz, s0))
    for d, bi, vi, A in (((1, 0, 0), b[0], v[0], kr(sy, sx)), ((0, 1, 0), b[1], -v[1], kr(sx, sx)), ((0, 0, 1), b[2], v[2], kr(s0, sy))): add(h, d, -bi * kr(s0, sz) + .5j * vi * A)
    return h


def even(rng, n):
    """a random matrix that the film played backwards leaves alone."""
    x = rng.normal(size=(2 * n, 2 * n)) + 1j * rng.normal(size=(2 * n, 2 * n)); U = turn(n); return (x + U @ x.conj() @ U.conj().T) / 2


NEAR = ((1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (1, -1, 0), (0, 1, 1), (0, 1, -1), (1, 0, 1), (-1, 0, 1))


def dice(h, rng, size, centre=False):
    """the same crystal with bridges thrown by dice on top; they keep time reversal, and with centre=True also the centre of symmetry."""
    n = next(iter(h.values())).shape[0] // 2; x = even(rng, n); r = {}; add(r, (0, 0, 0), size * (x + x.conj().T) / 2)
    for d in NEAR: add(r, d, size * even(rng, n) / 2)
    if centre: r = {d: (x + PARITY @ r[tuple(-q for q in d)] @ PARITY) / 2 for d, x in r.items()}
    out = dict(h)
    for d, x in r.items(): out[d] = out.get(d, 0) + x
    return out


def bloch(h, k):
    """H(k) for an array of momenta (..., 3) (or (..., 2) for a sheet)."""
    k = np.asarray(k, float); X = np.array(list(h.values())); f = np.exp(-1j * (k @ np.array(list(h), float).T)); return (f @ X.reshape(len(X), -1)).reshape(k.shape[:-1] + X.shape[1:])


def direct(h, k):
    """distance between the highest filled and the lowest empty level at k."""
    E = np.linalg.eigvalsh(bloch(h, k)); n = E.shape[-1] // 2; return E[..., n] - E[..., n - 1]


def gap(h, M=14, best=10):
    """smallest direct gap of the crystal: a grid, then every dip of the grid (the deepest first) is followed down."""
    from scipy.optimize import minimize
    g = 2 * np.pi * np.arange(M) / M; K = np.stack(np.meshgrid(g, g, g, indexing='ij'), -1); D = direct(h, K); dip = np.ones(D.shape, bool)
    for a in range(3):
        for s in (1, -1): dip &= D <= np.roll(D, s, a)
    K = K[dip]; low = []
    for i in np.argsort(D[dip])[:best]: low.append(minimize(lambda k: float(direct(h, k)), K[i], method='Nelder-Mead', options=dict(xatol=1e-6, fatol=1e-8, maxiter=500, initial_simplex=K[i] + .2 * np.vstack([np.zeros(3), np.eye(3)]))).fun)
    return min(low)


def sheet(h, axis, value):
    """the sheet that is left when the momentum of one axis is fixed: a table with two steps."""
    keep = [i for i in range(3) if i != axis]; out = {}
    for d, x in h.items():
        e = (d[keep[0]], d[keep[1]]); out[e] = out.get(e, 0) + np.exp(-1j * value * d[axis]) * x
    return out


# ---------------- one sheet: the programs of Lecture 21 ----------------
def filled(h, k):
    E, u = np.linalg.eigh(bloch(h, k)); return u[..., :E.shape[-1] // 2]


def unit(A):
    """nearest unitary matrix"""
    a, _, b = np.linalg.svd(A); return a @ b


def loop(h, k2, M=48, start=0.):
    """the filled states of a sheet carried once round its first momentum at a fixed second one: the Wilson loop; its eigenvalues are exp(2 pi i place)."""
    k1 = start + 2 * np.pi * np.arange(M) / M; u = filled(h, np.stack([k1, np.full(M, float(k2))], -1)); W = np.eye(u.shape[-1], dtype=complex)
    for i in range(M): W = unit(u[(i + 1) % M].conj().T @ u[i]) @ W
    return W


def places(h, k2, M=48): return np.sort(np.mod(np.angle(np.linalg.eigvals(loop(h, k2, M))) / (2 * np.pi), 1))


def crossings(Y):
    """count with the jumping line (Soluyanov and Vanderbilt): Y[i] = places at the i-th momentum from 0 to pi. Odd (1) or even (0)."""
    def mid(y):
        g = np.diff(np.append(y, y[0] + 1)); i = int(np.argmax(g)); return (y[i] + g[i] / 2) % 1
    z = [mid(y) for y in Y]; n = 0
    for i in range(len(Y) - 1):
        a, b = sorted((z[i], z[i + 1])); y = Y[i + 1]; n += int(((y > a) & (y < b)).sum())
    return n % 2


def flow(h, N=49, M=48): return crossings([places(h, k, M) for k in np.linspace(0, np.pi, N)])


def pf(w):
    """Pfaffian of a small antisymmetric matrix, by expansion"""
    n = w.shape[0]
    return 1. if n == 0 else sum((-1) ** (j - 1) * w[0, j] * pf(np.delete(np.delete(w, [0, j], 0), [0, j], 1)) for j in range(1, n))


def pairplace(h, k2, M=48):
    """for k2 = 0 or pi: exp(2 pi i place of one partner of every pair) from two Pfaffians (Fu and Kane)."""
    k1 = np.pi * np.arange(M + 1) / M; u = filled(h, np.stack([k1, np.full(M + 1, float(k2))], -1)); D = np.eye(u.shape[-1], dtype=complex); U = turn(u.shape[-2] // 2)
    for i in range(M): D = unit(u[i + 1].conj().T @ u[i]) @ D
    w = [pf(q.conj().T @ U @ q.conj()) for q in (u[0], u[-1])]; z = w[0] * np.linalg.det(D) / w[1]; return z / abs(z)


def middle(h, N=61, M=48):
    """Fu and Kane: the middle between the partners is followed from 0 to pi; at the end it stands with them (0) or opposite (1)."""
    s = np.unwrap([np.angle(np.linalg.det(loop(h, k, M))) for k in np.linspace(0, np.pi, N)]) / 2; r = np.exp(1j * (s[-1] - s[0])) * pairplace(h, 0, M) / pairplace(h, np.pi, M); return 0 if r.real > 0 else 1


def six(h, ask=flow):
    """the answers of the six faces of the cube: [[kx = 0, kx = pi], [ky = 0, ky = pi], [kz = 0, kz = pi]]"""
    return [[ask(sheet(h, a, v)) for v in (0., np.pi)] for a in range(3)]


def parities(h):
    """for a crystal with a centre of symmetry: the sign of the filled pair (product over the pairs) at the eight corners."""
    out = []
    for k in POINTS:
        u = filled(h, k); p = np.linalg.eigvalsh(u.conj().T @ PARITY @ u); out.append(int(np.sign(np.prod(p[::2]))))
    return out


def strong(s):
    """eight signs -> (nu0; nu1 nu2 nu3): the product of all eight, and the product over the faces at pi"""
    s = np.array(s).reshape(2, 2, 2); bit = lambda x: int(np.prod(x) < 0); return bit(s), bit(s[:, :, 1]), bit(s[:, 1, :]), bit(s[1])
