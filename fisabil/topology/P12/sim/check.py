"""check.py [OUT.json] : every answer of problem session 12 (Lectures 23 and 24), computed once more by a way that does not use the formula of the solution.
1 the flux of the curvature out of a small box round a touching point, and the place of the point from a search for the smallest gap
2 the same for a point whose vector d turns twice; a perturbation splits it, unless a quarter turn is a symmetry
3 the levels of a plate of the crystal of Lecture 23 in a magnetic field (no word about orbits is put in): how fast do they pass a fixed energy when 1/B grows?
4 the current of all filled states of that crystal in a magnetic field: at rest, and with two Fermi levels
5 electrons counted on a mesh, the levels of a matrix of ladder operators, and pump against leak followed in time
6 the voltage on a plate from the conservation of charge, for the anisotropy and resistivity that the solution found
7 the pion: matrix elements of E.B between the pion and every pair of photons of a large box, added one by one"""
import json, sys, time
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as sl
from scipy.optimize import minimize
from crystal import sx, sy, sz, s0, building, bloch, link, P
from balance import sigma
import jet

pi = np.pi; T0 = time.time(); rng = np.random.default_rng(12); OUT = {}; SG = np.array([sx, sy, sz])
e, h = 1.602176634e-19, 6.62607015e-34; hbar = h / 2 / pi
def say(n, *a): print(n, *[x if isinstance(x, str) else np.array(x).round(4).tolist() if np.ndim(x) else float('%.4g' % x) for x in a], flush=True)
def dot(d): return np.einsum('...i,ijk->...jk', d, SG)


def box_flux(f, c=(0, 0, 0), r=.5, n=24):
    """flux of the curvature of the lower state (in units of 2 pi) out of a cube of half width r round c"""
    t = np.linspace(-r, r, n + 1); s = 0.
    for a in range(3):
        b, d = [(1, 2), (2, 0), (0, 1)][a]
        for sign in (1, -1):
            K = np.zeros((n + 1, n + 1, 3)); K[..., a] = sign * r; K[..., b], K[..., d] = np.meshgrid(t, t, indexing='ij'); u = np.linalg.eigh(f(K + np.array(c)))[1][..., :1]; x, y = link(u[:-1], u[1:]), link(u[:, :-1], u[:, 1:])
            s += sign * -np.angle(x[:, :-1] * y[1:] * x[:, 1:].conj() * y[:-1].conj()).sum() / (2 * pi)
    return float(s)


def touch(f, starts=40, size=.4):
    """all places where the two levels touch, found by going down the gap from random starts"""
    g = lambda q: float(np.diff(np.linalg.eigvalsh(f(np.array(q))))[0]); found = []
    for _ in range(starts):
        r = minimize(g, rng.uniform(-size, size, 3), method='Nelder-Mead', options=dict(xatol=1e-10, fatol=1e-12, maxiter=3000))
        if r.fun < 1e-7 and not any(np.linalg.norm(r.x - p) < 1e-3 for p in found): found.append(r.x)
    return sorted(found, key=lambda p: tuple(p.round(4)))


# ---- 1 ----
V = np.array([[1, 0, 1], [0, 2, 0], [1, 0, -1.]]); f = lambda q: dot(.2 * (q @ V.T)); shift = np.array([.02, .04, 0]); g = lambda q: f(q) + dot(shift)
say('1  what runs out of the point:', box_flux(f), '| solution -1'); say('   place after the perturbation, 1/nm:', touch(g), '| solution (-0.05, -0.1, -0.05)')
c = [round(box_flux(lambda q, U=np.linalg.qr(rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2)))[0]: U.conj().T @ g(q) @ U, touch(g)[0], .2)) for _ in range(12)]; say('   twelve random bases, charge after the perturbation:', c)
# ---- 2 ----
D = lambda q, x=0.: dot(np.stack([q[..., 0] ** 2 - q[..., 1] ** 2 + x, 2 * q[..., 0] * q[..., 1], q[..., 2]], -1)); two = touch(lambda q: D(q, .04)); say('2  charge of the double point:', box_flux(D), '| solution 2')
say('   with d = 0.04 a: places:', two, '| solution (0, -0.2, 0) and (0, 0.2, 0)'); say('   charges:', [box_flux(lambda q: D(q, .04), p, .12) for p in two], 'both together:', box_flux(lambda q: D(q, .04)), '| solution 1, 1 and 2')
R = np.array([[0, -1, 0], [1, 0, 0], [0, 0, 1.]]); q = rng.uniform(-1, 1, (5, 3)); say('   quarter turn is a symmetry of the double point, error:', np.abs(sz @ D(q) @ sz - D(q @ R.T)).max()); n = []
for keep in (True, False):
    row = []
    for _ in range(12): x = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2)); x = .02 * (x + x.conj().T); x = (x + sz @ x @ sz) / 2 if keep else x; row.append(len(touch(lambda q: D(q) + x, 14)))
    n.append(row)
say('   number of touching points, twelve random perturbations that keep the quarter turn:', n[0], ' that do not:', n[1])
# ---- 3 ----
K = float(np.arccos(-.25)); Q = 2 * pi - 2 * K; v = P['s']


def levels(L, W=20):
    """levels of the plate near 0.08 (below the first level that circles inside), flux 1/L through every tile, B across the plate"""
    H = sp.csr_matrix((L * W * 4,) * 2, dtype=complex); X, Y = np.meshgrid(np.arange(L), np.arange(W), indexing='ij')
    for (dx, dy, dz), m in building(1.).items(): ok = (Y + dy >= 0) & (Y + dy < W); x, y = X[ok], Y[ok]; H = H + sp.kron(sp.csr_matrix((np.exp(2j * pi / L * dz * (x + dx / 2)), (((x + dx) % L) * W + y + dy, x * W + y)), shape=(L * W,) * 2), sp.csr_matrix(m), format='csr')
    E = np.sort(sl.eigsh(sp.csc_matrix(H), k=12, sigma=.08, return_eigenvectors=False)); return E


LL = np.arange(60, 141, 10); at = .1; N = []; W = 20
for L in LL: E = levels(int(L)); E = E[E > 0]; N.append(float(np.interp(at, E, np.arange(len(E)) + .5)))                                 # how many levels lie between the points and the energy `at`
slope = np.polyfit(LL, N, 1)[0]; way = W + Q * LL / 2 / pi; round_ = np.polyfit(LL, at * (way - 2 * np.sqrt(LL / 2 / pi)) / pi / v, 1)[0]; OUT['orbit'] = dict(L=LL.tolist(), N=N)
say('3  levels that pass the energy when 1/B grows by one cell:', slope, '| formula Q E / (2 pi^2 v), sharp corners:', Q * at / 2 / pi ** 2 / v, ' corners cut by one magnetic length:', round_)
Fr = .8e9 * .192 * e / (pi * e * 8.8e5); say('   the experiment: F, tesla:', Fr, '| measured 61.5;  thickness for one more level, nm:', pi * hbar * 8.8e5 / (.192 * e) * 1e9, ' half of the way in the crystal at, tesla:', hbar * .8e9 / (e * 150e-9))
# ---- 4 ----
J, q = 1., 16; kz = 2 * pi * (np.arange(2400) + .5) / 2400 - pi


def field(q, kz):
    H = np.zeros((len(kz), 4 * q, 4 * q), complex)
    for (dx, dy, dz), M in building(J).items():
        for x in range(q): y = (x + dx) % q; H[:, 4 * y:4 * y + 4, 4 * x:4 * x + 4] += (np.exp(-1j * kz * dz) * np.exp(-2j * pi / q * (x + dx / 2) * dy))[:, None, None] * M
    return H


E = np.concatenate([np.linalg.eigvalsh(field(q, z)) for z in np.array_split(kz, 24)]); vel = (np.roll(E, -1, 0) - np.roll(E, 1, 0)) / (2 * (kz[1] - kz[0])); fermi = lambda m: 1 / (np.exp(np.clip((E - m) / .005, -300, 300)) + 1); flow = lambda m: float((vel * fermi(m)).sum() / len(kz) / q)
say('4  current at rest, per cell, for five Fermi levels:', [flow(m) for m in (-.3, -.1, 0., .15, .4)], '| solution 0'); mt = np.where(kz < 0, .05, -.05)[:, None]; got = flow(mt); say('   two Fermi levels, 0.1 apart: current / (phi 0.1 / 2 pi):', abs(got) / (.1 / 2 / pi / q) * 2 * pi / 2 / pi, '| solution 1')
say('   1 meV and 1 T, ampere for every square millimeter:', e * e / h / h * 1e-3 * e * 1e-6, '| solution 9.4'); i0 = len(kz) // 2; one = np.zeros(len(kz)); one[i0] = E[i0][np.abs(E[i0]).argmin()]                                                    # the single level that crosses the gap, followed step by step
for i in range(i0 + 1, len(kz)): g = 2 * one[i - 1] - one[i - 2] if i > i0 + 1 else one[i0]; one[i] = E[i][np.abs(E[i] - g).argmin()]
for i in range(i0 - 1, -1, -1): g = 2 * one[i + 1] - one[i + 2]; one[i] = E[i][np.abs(E[i] - g).argmin()]
OUT['band'] = dict(k=kz[::20].round(4).tolist(), E=one[::20].round(4).tolist())
# ---- 5 ----
v5, mu, B, Et, tc, tau = 5e5, .03 * e, 1., 1., 5e-12, 1e-13; l = np.sqrt(hbar / e / B); a = np.diag(np.sqrt(np.arange(1, 60)), 1); M = hbar * v5 * np.sqrt(2) / l * np.block([[0 * a, a], [a.T, 0 * a]]); E = np.linalg.eigvalsh(M); E1 = min(x for x in E if x > 1e-25)
kf = mu / hbar / v5; g = (np.arange(160) + .5) / 160 * 2.1 - 1.05; X = np.stack(np.meshgrid(g, g, g, indexing='ij'), -1) * kf; S = hbar * v5 * np.linalg.norm(X, axis=-1); n = float((S < mu).sum() * (2.1 * kf / 160) ** 3 / (2 * pi) ** 3)
say('5  first level, meV:', E1 / e * 1e3, ' as a temperature, K:', E1 / 1.380649e-23, '| solution 18, 210;  electrons at a point, 1/cm3:', n * 1e-6, '| solution 1.3e16'); pump = e * e / h / h * Et * B; x, dt, tr = 0., tc / 400, []
for k in range(3200): x += dt * (pump - x / tc); tr.append(x / n)
say('   pumped in a cubic millimeter in a second:', pump * 1e-9, '| solution 5.8e19;  share that has moved in the end:', x / n, '| solution 2.3e-5'); OUT['fill'] = [t * 1e5 for t in tr[::40]]
b = (E1 / mu) ** 2 / 2; s = [sigma(1., y, 1., tc / tau) for y in (0., b)]; say('   conductivity with the field / without:', s[1] / s[0], '| solution 2.25 (weak field)')
# ---- 6 ----
read = lambda u: (lambda x, y, v: [float(np.interp((jet.A - jet.LV) / 2, x, v[:, j]) - np.interp((jet.A + jet.LV) / 2, x, v[:, j])) for j in (len(y) // 2, -1)])(*jet.solve(u)); r1, r5 = read(1.), read(5.)
say('6  plate, resistivity 1, no field: middle and edge:', r1, '| table 1.85, 0.83;  anisotropy 5, resistivity 0.5:', [.5 * r for r in r5], '| read 1.72, 0.185'); m = np.array([1, 1.5, 2, 3, 5, 7, 10, 14, 17]); t = [read(x) for x in m]; OUT['meters'] = dict(u=m.tolist(), middle=[x[0] for x in t], edge=[x[1] for x in t])
L1, L5 = [jet.lines(u, 11, 40) for u in (1., 5.)]; OUT['lines'] = dict(x=L1[0].tolist(), one=L1[1].round(4).tolist(), five=L5[1].round(4).tolist())
# ---- 7 ----
al, mp, fp = 1 / 137.035999, 134.9768, 92.28


def width(nc, n0=26.):
    """natural units with the pion mass 1. A cube of side L with periodic walls; photons k and -k with every pair of linear polarizations; E and B of each photon from its vector potential, the integral over the cube is the volume. Golden rule with the sum over the modes, energy smeared over s"""
    L = 4 * pi * n0; s = .035; r = np.arange(-int(n0 * 1.3) - 1, int(n0 * 1.3) + 2); K = 2 * pi / L * np.stack(np.meshgrid(r, r, r, indexing='ij'), -1).reshape(-1, 3); w = np.linalg.norm(K, axis=1); ok = abs(2 * w - 1) < 5 * s; K, w = K[ok], w[ok]; k = K / w[:, None]
    p = np.cross(k, np.where(abs(k[:, :1]) < .6, [[1., 0, 0]], [[0, 1., 0]])); p /= np.linalg.norm(p, axis=1)[:, None]; pol = [p, np.cross(k, p)]; tot = 0.; amp = 1 / np.sqrt(2 * w * L ** 3); C = nc * (4 / 9 - 1 / 9) * al / (pi * fp / mp); par = 0.
    for i, a in enumerate(pol):
        for j, b in enumerate(pol):
            E1, B1, E2, B2 = w[:, None] * a, np.cross(K, a), w[:, None] * b, np.cross(-K, b); m = ((E1 * B2).sum(1) + (E2 * B1).sum(1)) * amp ** 2 * L ** 3 * C / np.sqrt(2 * L ** 3); tot += .5 * 2 * pi * (m ** 2 * np.exp(-(2 * w - 1) ** 2 / 2 / s ** 2) / np.sqrt(2 * pi) / s).sum(); par += (m ** 2).sum() * (i == j)
    return tot * mp * 1e6, float(par)


G = [width(c)[0] for c in (1, 2, 3, 4)]; say('7  width from the sum over the photons, eV, for 1, 2, 3, 4 colours:', G, '| solution 0.86, 3.45, 7.76, 13.8;  measured 7.80 +- 0.12'); say('   share of parallel polarizations:', width(3)[1], '| solution 0;  life, s:', 6.582119569e-16 / G[2], ' way of light, nm:', 6.582119569e-16 / G[2] * 299792458e9); OUT['pion'] = G
print('%.0f s' % (time.time() - T0))
if len(sys.argv) > 1: json.dump(OUT, open(sys.argv[1], 'w'))
