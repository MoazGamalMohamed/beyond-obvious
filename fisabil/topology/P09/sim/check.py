"""check.py [OUT.json]: every answer of problem session 9 (Lectures 17 and 18), computed once more by a way that does not use the formula of the solution.
Every line prints  what | computed | formula.  With OUT.json the numbers behind the moving pictures of the film are written as well."""
import json, sys, numpy as np
from scipy.sparse import coo_matrix, csc_matrix, identity
from scipy.sparse.linalg import splu
from scipy.ndimage import gaussian_filter
E0, HB, KB, ME, H = 1.602176634e-19, 1.054571817e-34, 8.617333e-5, 9.1093837e-31, 6.62607015e-34
S0, SX, SY, SZ = np.eye(2, dtype=complex), np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1., -1]).astype(complex)
K = np.kron; out = {}
def say(what, a, b): print(f'{what:<64} {a:>12.5g} {b:>12.5g}')
smooth = lambda z: np.where(z <= 0, 0., np.where(z >= 1, 1., np.sin(np.pi / 2 * np.clip(z, 0, 1)) ** 2))

# 1. a spinning disc whose rod is pushed: Newton's law for the angular momentum, free to nod; and an electron in a magnet with spin-orbit coupling: Schroedinger's equation
m, R, w0, l, F = .1, .03, 200., .05, .1; L3, I1 = m * R * R / 2 * w0, m * R * R / 4
def top(L3, T=.36, dt=2e-5):
    n, L = np.array([0., 0, 1]), np.array([0., 0, L3]); log = []                     # rate of n: the part of L across the rod, divided by I1
    push = lambda t: F * smooth(t / .06) * smooth((.30 - t) / .06)
    f = lambda t, n, L: (np.cross(L, n) / I1, np.cross(l * n, np.array([push(t), 0, 0])))
    for i in range(int(T / dt)):
        t = i * dt; a = f(t, n, L); b = f(t + dt / 2, n + dt / 2 * a[0], L + dt / 2 * a[1]); c = f(t + dt / 2, n + dt / 2 * b[0], L + dt / 2 * b[1]); d = f(t + dt, n + dt * c[0], L + dt * c[1])
        n = n + dt / 6 * (a[0] + 2 * b[0] + 2 * c[0] + d[0]); L = L + dt / 6 * (a[1] + 2 * b[1] + 2 * c[1] + d[1])
        if i % 300 == 0: log.append([t, l * n[0], l * n[1], float(push(t))])
    return np.array(log)
g = top(L3); mid = (g[:, 0] > .1) & (g[:, 0] < .2); v = np.polyfit(g[mid, 0], g[mid, 2], 1)[0]; say('1  top: speed of the tip to the side, m/s', abs(v), l * l * F / L3); say('   top: place forward at the end, mm (0: it does not go along the push)', 1e3 * g[-1, 1], 0)
back = top(-L3); say('   disc turned the other way: ratio of the two shifts', back[-1, 2] / g[-1, 2], -1); out['top'] = np.round(g * [1, 1e3, 1e3, 1], 4).tolist()
lam, J, EF, a = .1, .1, 1e5, .3; hb = .6582119                                       # eV nm, eV, V/m, nm; hbar in eV fs
def sheet(kx, ky, J=J, M=0.): return -J * SZ + lam / a * (np.sin(kx * a) * SY - np.sin(ky * a) * SX)
def pushed(K1, J=J, force=EF * 1e-9, rise=300., dt=.05, hold=0., turn=1):
    """state at k = 0 carried to k = K1 by a force (eV / nm); returns momentum, shift to the side in nm, speed to the side in nm/fs"""
    u = np.array([1, 0], complex) if J > 0 else np.array([0, 1], complex); k = y = t = 0.; o = []; vy = -lam * SX
    while k < K1:
        f = force * smooth(t / rise); q = k + f * dt / 2 / hb; h = sheet(q, 0, J); e, U = np.linalg.eigh(h); step = lambda dt: (U * np.exp(-1j * e * dt / hb)) @ (U.conj().T @ u); mu = step(dt / 2); s = float((mu.conj() @ (vy @ mu)).real) / hb
        u = step(dt); y += s * dt; k += f * dt / hb; t += dt; o.append([k, y, s])
    return np.array(o)
o = pushed(.05); say('   electron: speed to the side, m/s (0.1 eV nm, 0.1 eV, 1e5 V/m)', abs(o[-1, 2]) * 1e6, E0 * EF / HB * lam ** 2 / (2 * J * J) * 1e-18); say('   free electron: speed forward after 1e-14 s, m/s', E0 * EF / ME * 1e-14, 176)
out['electron'] = dict(side=abs(o[-1, 2]) * 1e6)

# 2. the shift to the side after a push from 0 to K: lattice with a = 0.3 nm
th = lambda K, J=J: lam / (2 * J) * lam * K / np.hypot(lam * K, J); out['shift'] = {}
for j in (.1, .2):
    o = pushed(5., j, force=2e-3, rise=20.); out['shift'][str(j)] = np.round(o[::max(1, len(o) // 90), :2] * [1, -1 if o[-1, 1] < 0 else 1], 4).tolist()
    for K1 in (1., 2., 4.): i = np.searchsorted(o[:, 0], K1); say(f'2  shift, nm: magnet {j} eV, momentum from 0 to {K1} per nm', abs(o[i, 1]), th(K1, j))
    say('   never more than', abs(o[:, 1]).max(), lam / 2 / j)

# 3. a bar of iron: electrons on a circle of speeds, thrown from direction to direction by impurities and heat (Boltzmann's equation, 720 directions), with a side speed from curvature or with impurities that throw more to the left
rho, sH = 10e-6, 1e3; say('3  Hall resistivity, micro-ohm cm', 1e6 * np.linalg.inv(np.array([[1 / rho, sH], [-sH, 1 / rho]]))[1, 0], sH * rho ** 2 * 1e6); say('   angle between current and field, degrees', np.degrees(np.arctan2(sH, 1 / rho)), .57)
def boltz(rate, skew, own, N=720):
    """conductivities (unit: the longitudinal one at rate 1) when a collision turns the direction by d with weight 1 + skew sin d"""
    a = np.arange(N) * 2 * np.pi / N; W = rate * (1 + skew * np.sin(a[:, None] - a[None])) / N; C = np.diag(W.sum(0)) - W; g = np.linalg.lstsq(C, np.cos(a), rcond=None)[0]                      # force along x
    sxx, syx = 2 * (g * np.cos(a)).mean(), 2 * (g * np.sin(a)).mean() + own; r = np.linalg.inv(np.array([[sxx, -syx], [syx, sxx]])); return r[0, 0], abs(r[1, 0])
c = 1e3 * 10e-6                                                                       # Hall conductivity over the longitudinal one at 10 micro-ohm cm
own1, own2 = boltz(1, 0, c), boltz(2, 0, c); sk1, sk2 = boltz(1, 2 * c, 0), boltz(2, 2 * c, 0)
say('   twice as many collisions: Hall resistivity grows by (curvature)', own2[1] / own1[1], 4); say('   the same (skew scattering)', sk2[1] / sk1[1], 2); say('   and the resistivity itself', own2[0] / own1[0], 2)
both = [boltz(r, .6 * c, .7 * c) for r in (.4, .6, .8, 1, 1.3, 1.6, 2)]; x = np.array([b[0] for b in both]); y = np.array([b[1] for b in both]) / x; q = np.polyfit(x, y, 1); say('   both together: slope of ratio against resistivity', q[0], .7 * c); say('   both together: where the line meets the axis', q[1], .3 * c)
out['iron'] = dict(rho=np.round(10 * x, 3).tolist(), ratio=np.round(100 * y, 4).tolist())   # micro-ohm cm; percent

# 4. which symmetry remains? sheets of Lecture 17: curvature of all occupied states from the matrix alone
e = lambda a: np.asarray(a, float)[..., None, None]; P1, P2 = np.diag([1., 0]).astype(complex), np.diag([0, 1.]).astype(complex)
def arrow(t, p): t, p = np.radians([t, p]); return np.array([np.sin(t) * np.cos(p), np.sin(t) * np.sin(p), np.cos(t)])
def ferro(kx, ky, n, s=.5, J=1.): kx, ky = e(kx), e(ky); return -2 * (np.cos(kx) + np.cos(ky)) * S0 - J * (n[0] * SX + n[1] * SY + n[2] * SZ) + s * (np.sin(kx) * SY - np.sin(ky) * SX)
def pair(kx, ky, n, t1=1., t2=.2, t=.1, J=2.5, s=.5, pull=1.):
    """two atoms in a cell, opposite arrows; t1 along x for the first atom and along y for the second; pull: bridges along x stronger (the crystal is squeezed along x)"""
    kx, ky = e(kx), e(ky); h = -J * K(P1 - P2, n[0] * SX + n[1] * SY + n[2] * SZ) + 0 * kx
    h = h - 2 * pull * np.cos(kx) * K(t1 * P1 + t2 * P2, S0) - 2 * np.cos(ky) * K(t2 * P1 + t1 * P2, S0)
    for a in (1, -1):
        for b in (1, -1): h = h + np.exp(.5j * (kx * a + ky * b)) * K(SX, -t * S0 + 1j * s * (SX * b - SY * a) / 2 ** .5)
    return h
def hall(Hk, mu, N=160, T=.02, spin=None):
    k = -np.pi + (np.arange(N) + .5) * 2 * np.pi / N; X, Y = np.meshgrid(k, k, indexing='ij'); d = 1e-5; E, U = np.linalg.eigh(Hk(X, Y)); V = np.conj(np.swapaxes(U, -1, -2)); vx, vy = (V @ (Hk(X + d * a, Y + d * b) - Hk(X - d * a, Y - d * b)) @ U / (2 * d) for a, b in ((1, 0), (0, 1)))
    D = E[..., :, None] - E[..., None, :]; f = 1 / (1 + np.exp(np.clip((E - mu) / T, -60, 60))); w = np.where(abs(D) > 1e-9, (f[..., :, None] - f[..., None, :]) / np.where(abs(D) > 1e-9, D, 1) ** 2, 0)
    s = -(vx * np.swapaxes(vy, -1, -2) * w).sum().imag * 2 * np.pi / N ** 2; mz = (np.einsum('...ai,ab,...bi->...i', U.conj(), spin, U).real * f).sum() / N ** 2 if spin is not None else 0; return float(s), float(mz)
two, tz = lambda n, **q: (lambda x, y: pair(x, y, n, **q)), K(S0, SZ); cases = [('ferromagnet, arrows upright', lambda x, y: ferro(x, y, arrow(0, 0)), -3.5, SZ), ('ferromagnet, arrows in the sheet', lambda x, y: ferro(x, y, arrow(90, 20)), -3.5, SZ), ('antiferromagnet, arrows leaning', two(arrow(55, 0), t1=.6, t2=.6), -4.5, tz),
         ('altermagnet, upright', two(arrow(0, 0)), -4.5, tz), ('altermagnet, leaning towards the diagonal', two(arrow(55, 45)), -4.5, tz), ('altermagnet, leaning towards x', two(arrow(55, 0)), -4.5, tz), ('altermagnet, leaning towards y', two(arrow(55, 90)), -4.5, tz), ('altermagnet, upright, squeezed along x', two(arrow(0, 0), pull=1.1), -4.5, tz), ('the same without spin-orbit coupling', two(arrow(0, 0), pull=1.1, s=0.), -4.5, tz)]
out['sym'] = []
for name, Hk, mu, sp in cases: s, mz = hall(Hk, mu, spin=sp); out['sym'].append([name, s, mz]); print(f'4  {name:<46} Hall {s:+.4f} e2/h   sum of the arrows {mz:+.4f}')

# 5. how many floors: energies at the middle, and the Chern number from phases on tiles
def film(kx, ky, J, N, s=.6, t1=.5, t2=1., t3=.8):
    kx, ky = np.broadcast_arrays(kx, ky); H0 = e(s * np.sin(kx)) * K(SZ, SY) - e(s * np.sin(ky)) * K(SZ, SX) + e(t1 + t3 * (2 - np.cos(kx) - np.cos(ky))) * K(SX, S0) - J * K(S0, SZ); h = np.zeros(kx.shape + (4 * N, 4 * N), complex); up = K(np.array([[0, 1], [0, 0]], complex), S0)
    for n in range(N):
        h[..., 4 * n:4 * n + 4, 4 * n:4 * n + 4] = H0
        if n < N - 1: h[..., 4 * n + 4:4 * n + 8, 4 * n:4 * n + 4] = t2 * up; h[..., 4 * n:4 * n + 4, 4 * n + 4:4 * n + 8] = t2 * up.T
    return h
def chern(Hk, occ, N=20):
    k = np.arange(N) * 2 * np.pi / N + .013; x, y = np.meshgrid(k, k, indexing='ij'); E, U = np.linalg.eigh(Hk(x, y)); U = U[..., :occ]; r = lambda A, a: np.roll(A, -1, a); link = lambda A, B: (lambda d: d / abs(d))(np.linalg.det(np.swapaxes(A.conj(), -1, -2) @ B)); a, b = link(U, r(U, 0)), link(U, r(U, 1)); return float(-np.angle(a * r(b, 0) * r(a, 1).conj() * b.conj()).sum() / (2 * np.pi))
tz_ = lambda N, t1=.5: float(np.sort(abs(np.linalg.eigvalsh(film(0., 0., 0., N, t1=t1))))[0]); out['floors'] = {}
for t1, Js in ((.5, (.12, .3)), (.8, (.12,)), (1.2, (.12,))):
    row = [[N, tz_(N, t1), abs(1 - t1 ** 2) * t1 ** N, *[chern(lambda x, y: film(x, y, J, N, t1=t1), 2 * N) for J in Js]] for N in range(1, 9)]; out['floors'][str(t1)] = row
    for r in row: print(f'5  r = {t1}, floors {r[0]}: coupling of the faces {r[1]:.4f} (law {r[2]:.4f})   Chern number', ' '.join(f'at J = {j}: {c:+.2f}' for j, c in zip(Js, r[3:])))

# 6. leak and heat: Fermi's step over all energies, current allowed only above the activation energy; the two meters are the inverse of a matrix
say('6  half of 28 meV, in kelvin', .014 / KB, 162); say('   divided by the measured 0.41 K', .014 / KB / .41, 400)
def leak(T0, T): x = np.linspace(-60, 60, 240001); return float((np.where(abs(x) > T0 / T, 1 / (4 * np.cosh(x / 2) ** 2), 0)).sum() * (x[1] - x[0]) / 2)
for T0, T in ((.41, 1.), (.41, .0445), (709., 77.)): say(f'   leak at {T} K, activation energy {T0} K (unit e2/h)', leak(T0, T), np.exp(-T0 / T))
s = 1e-4; r = np.linalg.inv(np.array([[s, -1], [1, s]])); say('   leak 1e-4: the meter along the bar', r[0, 0], 1e-4); say('   and what the Hall meter loses', 1 - abs(r[0, 1]), 1e-8); s = .1; r = np.linalg.inv(np.array([[s, -1], [1, s]])); say('   leak 0.1: along', r[0, 0], .1); say('   Hall loses', 1 - abs(r[0, 1]), .01)
out['leak'] = {str(T0): [[float(T), leak(T0, T)] for T in np.geomspace(.03, 300, 60)] for T0 in (.41, 162., 709.)}

# 7. a wall across a bar: Schroedinger's equation for the scattering between six wires
S, T3, TW, J0, G0 = .6, .8, .12, .4, 1.6; TX, TY = S / 2j * K(SZ, SY) - T3 / 2 * K(SX, S0), -S / 2j * K(SZ, SX) - T3 / 2 * K(SX, S0)
def bar(J, L=66, W=32, w=6, hill=None):
    ix = lambda x, y: x * W + y; n = L * W; x, y = np.meshgrid(np.arange(L), np.arange(W), indexing='ij'); X, Y, D = [], [], []
    def put(i, j, M): a, b = np.nonzero(abs(M).max(0)); X.append((4 * i[:, None] + a).ravel()); Y.append((4 * j[:, None] + b).ravel()); D.append(M[:, a, b].ravel())
    J = np.broadcast_to(J, (L, W)).ravel(); i = np.arange(n); u = np.zeros((2, n)) if hill is None else hill; put(i, i, (TW + 2 * T3) * K(SX, S0)[None] - J[:, None, None] * K(S0, SZ) + u[0][:, None, None] * K(P1, S0) + u[1][:, None, None] * K(P2, S0))
    for dx, dy, T in ((1, 0, TX), (0, 1, TY)): a = ix(x[:L - dx, :W - dy], y[:L - dx, :W - dy]).ravel(); b = ix(x[dx:, dy:], y[dx:, dy:]).ravel(); put(a, b, np.repeat(T[None], len(a), 0)); put(b, a, np.repeat(T.conj().T[None], len(a), 0))
    M = csc_matrix(coo_matrix((np.concatenate(D), (np.concatenate(X), np.concatenate(Y))), shape=(4 * n, 4 * n))); a, b = L // 5 - w // 2, 4 * L // 5 - w // 2
    side = lambda x0, up: np.array([ix(x, y) for x in range(x0, x0 + w) for y in ((W - 1, W - 2) if up else (0, 1))]); wires = [i[:W], side(a, 1), side(b, 1), i[-W:], side(b, 0), side(a, 0)]; o = [(4 * q[:, None] + np.arange(4)).ravel() for q in wires]; d = np.zeros(4 * n)
    for q in o: d[q] = G0
    lu = splu(csc_matrix((.5j * d, (np.arange(4 * n),) * 2), shape=(4 * n, 4 * n)) - M, permc_spec='MMD_AT_PLUS_A', options=dict(SymmetricMode=True, DiagPivotThresh=.01)); T = np.zeros((6, 6))
    for j, q in enumerate(o):
        r = np.zeros((4 * n, len(q)), complex); r[q, np.arange(len(q))] = 1; G = lu.solve(r)
        for i2, p in enumerate(o): T[i2, j] = 0 if i2 == j else G0 ** 2 * np.sum(abs(G[p]) ** 2)
    return T
def meters(T): G = np.diag(T.sum(1)) - T; V = np.zeros(6); V[[0, 1, 2, 4, 5]] = np.linalg.lstsq(G[:, [0, 1, 2, 4, 5]], np.array([1., 0, 0, -1, 0, 0]), rcond=None)[0]; return V
def hills(L, W, seed, h, r=2.):
    o = []
    for q in (0, 1): z = gaussian_filter(np.random.default_rng([seed, q]).normal(size=(L, W)), r, mode='wrap').ravel(); u = np.empty(L * W); u[np.argsort(z)] = (np.arange(L * W) + .5) / (L * W); o.append(h * (2 * u - 1))
    return np.array(o)
V = meters(bar(J0)); say('7  one direction: along the upper side, h/e2', V[1] - V[2], 0); say('   one direction: Hall', V[1] - V[5], -1); say('   one direction: between the two ends', V[0] - V[3], 1); Ts = []; out['wall'] = []
for seed in range(32):
    z = gaussian_filter(np.random.default_rng(seed).normal(size=72), 3)[20:52]; z = np.round(z / z.std() * 2.5); X = np.arange(66)[:, None] - 32.5 - z[None]; T = bar(np.where(X < 0, -J0, J0), hill=hills(66, 32, seed, .3)); V = meters(T); top_, low = V[1] - V[2], V[5] - V[4]; p = T[5, 1] / (T[5, 1] + T[4, 1]); Ts.append(T); out['wall'].append([float(p), float(top_), float(low), float(V[0] - V[3])])
w = np.array(out['wall']); say('   every wall: difference of the two sides, smallest', (w[:, 1] - w[:, 2]).min(), 2); say('   every wall: difference of the two sides, largest', (w[:, 1] - w[:, 2]).max(), 2); say('   walls with a negative resistance below', (w[:, 2] < 0).sum(), (w[:, 0] < .5).sum()); say('   share that comes back: mean and spread', w[:, 0].mean(), w[:, 0].std()); say('   largest miss of 1 / (1 - p) for the upper side', abs(w[:, 1] * (1 - w[:, 0]) - 1).max(), 0)
V = meters(np.mean(Ts, 0)); say('   mean wall: upper and lower side', V[1] - V[2], V[5] - V[4])
I = 100e-9; say('   heat, clean bar, 100 nA, watt', I * I * H / E0 ** 2, 2.6e-10)
# electrons of a channel at voltage V fill the energies 0 ... eV; a wall that mixes two such channels half and half leaves every energy between them half filled; how much energy is set free when each channel settles into a full step again?
x = np.linspace(0, 1, 100001); half = np.trapezoid(.5 * x, x); say('   energy set free at the wall over I^2 h/e^2', 2 * (half - np.trapezoid(np.where(x < .5, x, 0), x)) * 4, 1)
if len(sys.argv) > 1: json.dump(out, open(sys.argv[1], 'w')); print('written')
