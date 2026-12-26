"""honey.py: the sheet of carbon that every program of this lecture uses. Two atoms in every house, three bridges on every atom, strength -t each. Nothing else is put in:
no cone, no speed of light, no arrow. Those have to come out.

Units: length of a bridge b = 1, strength of a bridge t = 1, hbar = 1. Real numbers: b = 0.142 nm, t = 3 eV.
House (n1, n2) stands at n1 A1 + n2 A2; its first atom at the corner, its second atom one bridge above it. The second atom of a house holds the first atoms of three houses:
its own (bridge t1), the next one along A1 (t2) and the next one along A2 (t3). With psi(house) = exp(i k1 n1 + i k2 n2) (psi1, psi2):
    E psi2 = - h psi1,   E psi1 = - h* psi2,   h(k1, k2) = t1 + t2 exp(i k1) + t3 exp(i k2)."""
import numpy as np
from math import pi, sqrt

A1, A2 = sqrt(3) * np.array([.5, sqrt(3) / 2]), sqrt(3) * np.array([-.5, sqrt(3) / 2]); HOUSE = 3 * sqrt(3) / 2             # the area of one house
V = 1.5                                                                                                                      # the formula: 3 b t / (2 hbar). Used only in comparisons
B_NM, T_EV, HBAR, E, KB, C, EPS0, ME = .142, 3.0, 1.054571817e-34, 1.602176634e-19, 1.380649e-23, 299792458., 8.8541878128e-12, 9.1093837015e-31
TIP = np.array([4 * pi / (3 * sqrt(3)), 0.])                                                                                 # first valley; the second one stands at -TIP


def h(k1, k2, t=(1., 1., 1.)): return t[0] + t[1] * np.exp(1j * np.asarray(k1)) + t[2] * np.exp(1j * np.asarray(k2))


def steps(k): k = np.asarray(k, float); return k @ A1, k @ A2                                                                # angles of one step to the next house along A1, A2


def atoms(nx, ny):
    """a rectangular piece, nx houses wide and ny rows high. Positions x, y of the atoms [row][column][first, second]"""
    j, i = np.meshgrid(np.arange(ny), np.arange(nx), indexing='ij'); x = sqrt(3) * (i + (j % 2) / 2); y = 1.5 * j; return np.stack([x, x], -1), np.stack([y, y + 1.], -1)


def bridges(nx, ny, wrap=(False, False)):
    """list of bridges (number of a second atom, number of a first atom, dx, dy)"""
    n = lambda j, i, s: 2 * (j * nx + i) + s; j, i = (v.ravel() for v in np.meshgrid(np.arange(ny), np.arange(nx), indexing='ij')); out = [(n(j, i, 1), n(j, i, 0), 0 * i, 0 * i - 1.)]
    for right in (1, 0):
        i2 = i + (j % 2) + right - 1; j2 = j + 1; ok = np.ones(len(i), bool)
        if wrap[0]: i2 = i2 % nx
        else: ok &= (i2 >= 0) & (i2 < nx)
        if wrap[1]: j2 = j2 % ny
        else: ok &= j2 < ny
        out.append((n(j, i, 1)[ok], n(j2, i2, 0)[ok], np.full(ok.sum(), sqrt(3) / 2 * (1 if right else -1)), np.full(ok.sum(), .5)))
    return [np.concatenate([o[k] for o in out]) for k in range(4)]


def matrix(nx, ny, onsite=0., phase=None, wrap=(False, False)):
    """sparse matrix of the piece; phase(x, y, dx, dy) turns the clock on the way from the second atom at (x, y) to the first atom at (x + dx, y + dy)"""
    import scipy.sparse as S
    s, f, dx, dy = bridges(nx, ny, wrap); N = 2 * nx * ny; v = np.full(len(s), -1., complex)
    if phase is not None: x, y = (q.ravel() for q in atoms(nx, ny)); v = v * np.exp(1j * phase(x[s], y[s], dx, dy))
    H = S.csr_matrix((v, (f, s)), (N, N)); H = H + H.conj().T; return (H + S.diags(np.broadcast_to(onsite, (N,)).astype(complex))).tocsr()


def go(H, psi, time, bound):
    """exp(-i H time) psi, Chebyshev series; bound = something larger than every |energy|"""
    from scipy.special import jv
    z = bound * time; n = int(z + 12 * z**(1 / 3) + 20); a, b = psi, (H @ psi) / bound; out = jv(0, z) * a - 2j * jv(1, z) * b
    for k in range(2, n): a, b = b, 2 * (H @ b) / bound - a; out = out + 2 * (-1j)**k * jv(k, z) * b
    return out


def packet(x, y, nx, ny, k0, x0, y0, W, L, band=1, spinor=None, cut=4., M=33):
    """a cloud round (x0, y0), half length W along x, half width L along y, mean momentum k0, made of waves of ONE ladder only (band = +1 upper, -1 lower): every wave gets the state (1, -band h / |h|)
    that the bridges themselves give it. Columns of x and rows of y repeat, so the double sum is two matrix products."""
    qx, qy = np.linspace(-cut, cut, M) / (2 * W), np.linspace(-cut, cut, M) / (2 * L); QX, QY = np.meshgrid(qx, qy, indexing='ij'); g = np.exp(-(QX * W)**2 - (QY * L)**2 - 1j * QX * x0 - 1j * QY * y0)
    z = h(*steps(np.stack([k0[0] + QX, k0[1] + QY], -1))); u = [np.ones_like(z), -band * z / np.abs(z)] if spinor is None else [np.full_like(z, c) for c in spinor]; out = np.zeros((ny, nx, 2), complex); X, Y = x.reshape(ny, nx, 2), y.reshape(ny, nx, 2)
    for s in (0, 1):
        # the second atom of a house keeps the phase of its house: the wave is exp(i k . house) (psi1, psi2)
        Yh = Y[:, 0, 0]
        for par in (0, 1): out[par::2, :, s] = np.exp(1j * np.outer(Yh[par::2], k0[1] + qy)) @ (g * u[s]).T @ np.exp(1j * np.outer(k0[0] + qx, X[par, :, 0]))
    out = out.ravel(); return out / np.linalg.norm(out)
