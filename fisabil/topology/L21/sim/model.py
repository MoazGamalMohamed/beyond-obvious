"""model.py : crystals that the film played backwards cannot tell from themselves (time reversal kept), and the tools that Lecture 21 needs.

A crystal is a dictionary {(d1, d2): matrix}: the matrix takes an electron from a cell to the cell d1 steps across the sheet and d2 steps along its edge.
    H(k1, k2) = sum over (d1, d2) of matrix * exp(-i (k1 d1 + k2 d2))
The order inside a cell is arrow up (n orbitals), then arrow down (n orbitals). The film played backwards acts as TR = U K, U = [[0, -1], [1, 0]]:
    a crystal keeps time reversal if every matrix h satisfies  U h* U^+ = h   (the same place, the arrow turned, complex conjugate).
k2 = k is the momentum along the edge, k1 runs across the sheet. All lengths are counted in cells, all angles in radians."""
import numpy as np

s0, sx, sy, sz = np.eye(2), np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1., -1.]).astype(complex)
kr = np.kron


def turn(n):
    """U for n orbitals in a cell."""
    return kr(-1j * sy, np.eye(n))


def keeps(h, n):
    """largest distance of the crystal from its own film played backwards."""
    U = turn(n); return max(np.abs(U @ x.conj() @ U.conj().T - x).max() for x in h.values())


def add(h, d, m):
    h[d] = h.get(d, 0) + m; e = (-d[0], -d[1])
    if e != d: h[e] = h.get(e, 0) + m.conj().T


def sandwich(m, b=1., v=1., bia=0., rashba=0., lam=0., tilt=0.):
    """The sandwich of Lecture 20 on a lattice. Orbitals: round (+), two lobes (-).
    M(k) = m + 2 b (2 - cos k1 - cos k2);  arrow up: M sigma_z + v (sin k1 sigma_x - sin k2 sigma_y), arrow down: the film played backwards.
    Bridges that turn the arrow: bia (breaks the centre of symmetry), rashba (breaks it), lam (keeps it)."""
    h = {}; P = (s0 + sz) / 2
    add(h, (0, 0), (m + 4 * b) * kr(s0, sz) + bia * kr(sy, sy).real.astype(complex))
    # sin k1 -> exp(-i k1) coefficient i/2 ; cos k1 -> 1/2
    add(h, (1, 0), -b * kr(s0, sz) + .5j * v * kr(sz, sx) + .5j * rashba * kr(sy, P) + .5j * lam * kr(sx, sx))
    add(h, (0, 1), -b * kr(s0, sz) - .5j * v * kr(s0, sy) - .5j * rashba * kr(sx, P) + .5j * lam * kr(sy, sx))
    if tilt: h[(0, 0)] = h[(0, 0)] + tilt * np.eye(4)
    return h


def stack(L, across):
    """Sheets on top of each other: L = list of crystals with n orbitals each; across = matrix (2n x 2n, arrow x orbital) from each sheet to the one above it."""
    N = len(L); n = next(iter(L[0].values())).shape[0] // 2; out = {}
    ix = np.concatenate([[i * 2 * n + j for i in range(N) for j in range(n)], [i * 2 * n + n + j for i in range(N) for j in range(n)]])   # arrow first again
    for d in set().union(*L):
        x = np.zeros((2 * n * N,) * 2, complex)
        for i, h in enumerate(L):
            if d in h: x[2 * n * i:2 * n * (i + 1), 2 * n * i:2 * n * (i + 1)] = h[d]
        if d == (0, 0):
            for i in range(N - 1):
                a, c = slice(2 * n * i, 2 * n * (i + 1)), slice(2 * n * (i + 1), 2 * n * (i + 2)); x[c, a] += across; x[a, c] += across.conj().T
        out[d] = x[np.ix_(ix, ix)]
    return out


def even(rng, n):
    """a random matrix that the film played backwards leaves alone."""
    x = rng.normal(size=(2 * n, 2 * n)) + 1j * rng.normal(size=(2 * n, 2 * n)); U = turn(n); return (x + U @ x.conj() @ U.conj().T) / 2


def chance(rng, n=2, reach=((1, 0), (0, 1), (1, 1), (1, -1)), size=.6, centre=False):
    """A crystal drawn by lot, with time reversal; with centre=True also with a centre of symmetry (half of the orbitals even, half odd)."""
    p = np.array([1, -1] * n)[:n]; Q = np.diag(np.concatenate([p, p])).astype(complex); h = {}; x = even(rng, n); add(h, (0, 0), (x + x.conj().T) / 2)
    for d in reach: add(h, d, size * even(rng, n) / 2)
    if centre: h = {d: (x + Q @ h[(-d[0], -d[1])] @ Q) / 2 for d, x in h.items()}
    return (h, np.diag(Q).real) if centre else h


def bloch(h, k1, k2):
    k1, k2 = np.broadcast_arrays(np.asarray(k1, float), np.asarray(k2, float)); n = next(iter(h.values())).shape[0]; H = np.zeros(k1.shape + (n, n), complex)
    for (a, b), x in h.items(): H += np.exp(-1j * (k1 * a + k2 * b))[..., None, None] * x
    return H


def gap(h, M=24):
    g = 2 * np.pi * np.arange(M) / M; E = np.linalg.eigvalsh(bloch(h, g[:, None], g[None, :])); n = E.shape[-1] // 2; return E[..., n].min() - E[..., n - 1].max(), (E[..., n] - E[..., n - 1]).min()


def strip(h, k, W, onsite=None):
    """Sheet of W cells across (hard walls), endless along the edge, momentum k. onsite: extra matrices {cell: matrix}."""
    n = next(iter(h.values())).shape[0]; H = np.zeros((W * n, W * n), complex)
    for (a, b), x in h.items():
        for i in range(max(0, -a), min(W, W - a)): H[(i + a) * n:(i + a + 1) * n, i * n:(i + 1) * n] += np.exp(-1j * k * b) * x
    for i, x in (onsite or {}).items(): H[i * n:(i + 1) * n, i * n:(i + 1) * n] += x
    return H


# ---------------- the four accountants ----------------
def filled(h, k1, k2):
    E, u = np.linalg.eigh(bloch(h, k1, k2)); return u[..., :E.shape[-1] // 2]


def unit(A):
    """nearest unitary matrix"""
    a, _, b = np.linalg.svd(A); return a @ b


def loop(h, k2, M=60, start=0.):
    """W(k2): the filled states carried once round k1, from 0 to 2 pi; its eigenvalues are exp(2 pi i place), the places of the packets across the sheet, counted in cells (test: problems.py compares them with the operator of the place on a ring)."""
    k1 = start + 2 * np.pi * np.arange(M) / M; u = filled(h, k1, k2); W = np.eye(u.shape[-1], dtype=complex)
    for i in range(M): W = unit(u[(i + 1) % M].conj().T @ u[i]) @ W
    return W


def places(h, k2, M=60):
    return np.sort(np.mod(np.angle(np.linalg.eigvals(loop(h, k2, M))) / (2 * np.pi), 1))


def crossings(Y):
    """Soluyanov and Vanderbilt: Y[i] = sorted places at the i-th momentum from 0 to pi. The line always stands in the middle of the largest free arc of the ring;
    count the places that lie between two neighbouring positions of the line. Odd or even?"""
    def mid(y):
        g = np.diff(np.append(y, y[0] + 1)); i = int(np.argmax(g)); return (y[i] + g[i] / 2) % 1
    z = [mid(y) for y in Y]; n = 0
    for i in range(len(Y) - 1):
        a, b = sorted((z[i], z[i + 1])); y = Y[i + 1]; n += int(((y > a) & (y < b)).sum())
    return n % 2, n


def pf(w):
    """Pfaffian of an antisymmetric matrix (small, by expansion)"""
    n = w.shape[0]
    if n == 0: return 1.
    return sum((-1) ** (j - 1) * w[0, j] * pf(np.delete(np.delete(w, [0, j], 0), [0, j], 1)) for j in range(1, n))


def backwards(h, k1, k2, u):
    """w = <u_m| TR u_n> at a special momentum"""
    U = turn(u.shape[0] // 2); return u.conj().T @ U @ u.conj()


def pairplace(h, k2, M=60):
    """For k2 = 0 or pi: the place of one partner of every pair, summed: exp(2 pi i sum) = det D Pf w(0) / Pf w(pi), D carries the filled states from k1 = 0 to k1 = pi."""
    k1 = np.pi * np.arange(M + 1) / M; u = filled(h, k1, k2); D = np.eye(u.shape[-1], dtype=complex)
    for i in range(M): D = unit(u[i + 1].conj().T @ u[i]) @ D
    z = pf(backwards(h, np.pi, k2, u[-1])); w = pf(backwards(h, 0, k2, u[0])) * np.linalg.det(D); return w / z / abs(w / z) if min(abs(z), abs(w)) > 1e-6 else np.nan      # nan: the gap is closed


def midpoint(h, M=60, N=61):
    """Fu and Kane: follow half of the sum of all places from k = 0 to k = pi without a jump; at the end compare with the place of the partners. Same: 0, opposite: 1."""
    K = np.linspace(0, np.pi, N); s = np.array([np.angle(np.linalg.det(loop(h, k, M))) for k in K]); s = np.unwrap(s) / 2
    a, b = pairplace(h, 0, M), pairplace(h, np.pi, M); r0, r1 = np.exp(1j * s[0]) / a, np.exp(1j * s[-1]) / b; r = (r1 / r0); return (-1 if not np.isfinite(r) else 0 if r.real > 0 else 1), r
