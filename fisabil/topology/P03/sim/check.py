#!/usr/bin/env python3
"""Problem session 3 (Lectures 5 and 6): every answer once more, by a way that does not use the formula of the solution.
  check.py [OUT.json]     prints formula against numerics; with a file name it also writes what the pictures need"""
import json, sys, time
import numpy as np
from scipy.optimize import brentq
OUT = sys.argv[1] if len(sys.argv) > 1 else None
rng = np.random.default_rng(3); out = {}; PI = np.pi; t0 = time.time()
H, HBAR, QE, ME = 6.62607015e-34, 1.054571817e-34, 1.602176634e-19, 9.1093837e-31
R = lambda x, n=4: [R(v, n) for v in x] if np.ndim(x) else round(float(x), n)


def chain(psi, u, F, dt, n):
    """n steps of the Schroedinger equation on an open row of atoms (hopping t = 1): site energies u - F j, fourth order in dt"""
    j = np.arange(len(psi)); e = u - F * (j - len(psi) / 2)
    def rhs(p):
        q = e * p; q[1:] -= p[:-1]; q[:-1] -= p[1:]; return -1j * q
    for _ in range(n):
        a = rhs(psi); b = rhs(psi + dt / 2 * a); c = rhs(psi + dt / 2 * b); d = rhs(psi + dt * c); psi = psi + dt / 6 * (a + 2 * b + 2 * c + d)
    return psi


# 1 ---------------------------------------------------------------- width of the band and the effective mass
print('1  neighbours, width and mass')
def finite(L, D):
    """lowest and highest energy of a square (D = 2) or cube (D = 3) of L^D atoms, in units of t"""
    one = np.diag(-np.ones(L - 1), 1); one = one + one.T; Hm = 0
    for d in range(D):
        m = np.eye(1)
        for k in range(D): m = np.kron(m, one if k == d else np.eye(L))
        Hm = Hm + m
    w = np.linalg.eigvalsh(Hm); return w[-1] - w[0]
size = []
for D, Ls in ((1, (10, 40, 400)), (2, (6, 16, 32)), (3, (4, 7, 10))):
    for L in Ls: size.append([D, L, R(finite(L, D), 3)]); print(f'   {D} dimensions, {L:3d}^{D} atoms: width {size[-1][2]:.3f} t   (endless crystal {4 * D} t)')
N, F = 1601, .003; j = np.arange(N); psi = np.exp(-(j - 400.)**2 / 4 / 40**2).astype(complex); psi /= np.linalg.norm(psi); tr = []; x0 = 400.; snap = []
for k in range(31): P = abs(psi)**2; tr.append([k * 20., R((P * j).sum() - x0, 3)]); snap.append(R(P[200:1500].reshape(-1, 10).sum(1) * 1e3, 1)); psi = chain(psi, 0., F, .04, 500)
tt = np.array(tr); s = tt[:, 0] <= 100; acc = 2 * (tt[s, 0]**2 * tt[s, 1]).sum() / (tt[s, 0]**4).sum(); mstar = HBAR**2 / (2 * QE * (.25e-9)**2)
print(f'   packet at the bottom of the band under a steady force: acceleration / force = {acc / F:.3f} (free particle of mass 1/2 in these units: 2.000)'); print(f'   mass for t = 1 eV, a = 0.25 nm: {mstar:.2e} kg = {mstar / ME:.2f} electron masses')
out['band'] = {'size': size, 'tr': tr, 'F': F, 'snap': snap}

# 2 ---------------------------------------------------------------- one different atom in the row
print('2  one different atom'); N = 1200; c = 600; j = np.arange(N); tra = []; film = None
for u in (0., 1., 2., 4.):
    for ka in (.15 * PI, .3 * PI, .5 * PI, .7 * PI, .85 * PI):
        v = 2 * np.sin(ka); T = 560 / v; sg = 45.; psi = np.exp(-(j - (c - 280.))**2 / 4 / sg**2 + 1j * ka * j); psi /= np.linalg.norm(psi); e = np.zeros(N); e[c] = u; n = int(T / .1); P = [abs(psi)**2]; keep = u == 2. and ka == .5 * PI; m = 60 if keep else 1
        for _ in range(m): psi = chain(psi, e, 0., T / m / max(1, round(n / m)), max(1, round(n / m))); P.append(abs(psi)**2) if keep else None
        q = float((abs(psi)**2)[c + 1:].sum()); th = 1 / (1 + (u / (2 * np.sin(ka)))**2); tra.append([u, R(ka / PI, 2), R(q, 4)]); print(f'   u = {u:.0f} t, ka = {ka / PI:.2f} pi: crossed {q:.3f}   formula {th:.3f}')
        if keep: film = R(np.array(P)[:, 100:1100:5] * 1e4, 1)
out['atom'] = {'tr': tra, 'film': film}

# 3 ---------------------------------------------------------------- Paris, and a balance for gravity
print('3  caesium atoms in a row of light, seen from the moving row'); M, a, acc, ER = 2.21e-25, 426e-9, .85, 2.07e3 * H; f = M * acc * a / ER
def bands(U, k, n=9):
    """energies at the quasimomentum k (in pi/a) in the potential U sin^2(pi x/a), in recoil energies"""
    g = np.arange(-n, n + 1); return np.linalg.eigvalsh(np.diag((k + 2 * g)**2 + U / 2) - U / 4 * (np.eye(2 * n + 1, k=1) + np.eye(2 * n + 1, k=-1)))
wid = lambda U: bands(U, 1.)[0] - bands(U, 0.)[0]; U = brentq(lambda U: wid(U) - .55, .2, 12); W, S = 256, 16; x = (np.arange(W * S) - W * S / 2) / S; dx = 1 / S; k = 2 * PI * np.fft.fftfreq(len(x), dx); V = U * np.sin(PI * x)**2
def sway(f, turns=1.25, n=60):
    """mean place of a packet of the lowest band under the force f (E_R per well), against time in units h/E_R"""
    p = np.exp(-x**2 / 4 / 12**2).astype(complex); dt = .004
    for _ in range(3000): p = p * np.exp(-V * dt / 2); p = np.fft.ifft(np.exp(-(k / PI)**2 * dt) * np.fft.fft(p)); p *= np.exp(-V * dt / 2); p /= np.linalg.norm(p)
    T = turns / f; ns = int(T * 2 * PI / .02 / n) + 1; h = T * 2 * PI / n / ns; A = np.exp(-1j * (V - f * x) * h / 2); K = np.exp(-1j * (k / PI)**2 * h); r = [[0., float((abs(p)**2 * x).sum())]]
    for q in range(n):
        for _ in range(ns): p = A * np.fft.ifft(K * np.fft.fft(A * p))
        r.append([T * (q + 1) / n, float((abs(p)**2 * x).sum())])
    return np.array(r)
TB = H / (M * acc * a); rows = []; from scipy.interpolate import CubicSpline
for name, fac in (('one', 1.), ('two', 2.)):
    r = sway(f * fac); r[:, 1] -= r[0, 1]; s = CubicSpline(r[:, 0], r[:, 1]); g = np.linspace(.6 / f / fac, 1.25 / f / fac, 4000); tb = g[np.argmin(s(g))] / (ER / H); far = s(np.linspace(0, r[-1, 0], 4000)).max() * a; rows.append([R(r[:, 0] / (ER / H) * 1e3, 3), R(r[:, 1] * a * 1e6, 3)])
    print(f'   push x {fac:.0f}: back after {tb * 1e3:.2f} ms (h/Fa = {TB / fac * 1e3:.2f} ms), farthest {far * 1e6:.2f} micrometre (width of the band / force = {.55 * ER / (M * acc * fac) * 1e6:.2f})')
gT = M * 9.81 * a / H; print(f'   depth of the light for the width 0.55: {U:.2f} E_R;  row upright: {gT:.0f} oscillations per second'); out['paris'] = {'rows': rows, 'U': R(U, 3)}

# 4 ---------------------------------------------------------------- coverings of the sphere by the vector d, and two ways between two insulators
print('4  the number of each material, and two ways'); G = 48; q = 2 * PI * np.arange(G) / G; X, Y = np.meshgrid(q, q)
D = lambda b, s=0.: np.stack([-b * np.sin(X + PI * s), b * np.sin(Y + PI * s), 1 + b * (np.cos(X + PI * s) + np.cos(Y + PI * s))], -1)
def tri(a, b, c): d = lambda u, v: (u * v).sum(-1); return 2 * np.arctan2(d(a, np.cross(b, c)), 1 + d(a, b) + d(b, c) + d(c, a))
def cover(d): m = d / np.linalg.norm(d, axis=-1, keepdims=True); r = lambda i, j: np.roll(m, (-i, -j), (0, 1)); return float((tri(m, r(0, 1), r(1, 1)) + tri(m, r(1, 1), r(1, 0))).sum() / 4 / PI)
num = [[R(b, 2), round(cover(D(b)))] for b in np.arange(-1.45, 1.46, .1)]; print('   b : number ', ' '.join(f'{b:.2f}:{n}' for b, n in num)); assert all(n == (abs(b) > .5) for b, n in num)
g1 = [[R(s, 3), R(np.linalg.norm(D(1 - 2 * s), axis=-1).min(), 3)] for s in np.linspace(0, 1, 81)]; g2 = [[R(s, 3), R(np.linalg.norm(D(1., s), axis=-1).min(), 3)] for s in np.linspace(0, 1, 81)]
print(f'   straight way: smallest |d| {min(v for _, v in g1):.3f};  way of the shifted momentum: {min(v for _, v in g2):.3f}, and its end differs from the material b = -1 by {abs(D(1., 1.) - D(-1.)).max():.1e}'); out['way'] = {'num': num, 'g1': g1, 'g2': g2}

# 5 ---------------------------------------------------------------- a cat of point masses that bends its back
print('5  the cat bends its back')
rot = lambda ax, f: np.array({'x': [[1, 0, 0], [0, np.cos(f), -np.sin(f)], [0, np.sin(f), np.cos(f)]], 'z': [[np.cos(f), -np.sin(f), 0], [np.sin(f), np.cos(f), 0], [0, 0, 1]]}[ax])
def bend(beta, kap, n=400):
    """turn of the whole cat after one round of the bend. A half is a rod of point masses along x with ratio kap of its two moments of inertia; angular momentum from places and velocities only"""
    l, r = 1., 1.; ph = np.arange(6) * PI / 3; h = np.sqrt((2 * kap - 1) * r * r / 2)                     # two rings of radius r at +-h from the middle: I_par = 12 r^2, I_perp = 6 r^2 + 12 h^2
    B = np.array([[s * h, r * np.cos(p), r * np.sin(p)] for s in (1, -1) for p in ph]); c = np.linspace(0, 2 * PI, n + 1)
    def place(ch):
        """bend towards the direction y of space; the halves turn round their own axes by -ch, no twist between them"""
        P = []
        for s in (1, -1): Q = B @ rot('x', -ch).T + [s * l, 0, 0]; P.append(Q @ rot('z', s * beta).T)
        P = np.concatenate(P); return P - P.mean(0)
    turn = 0.
    for i in range(n):
        A, C = place(c[i]), place(c[i + 1]); m = (A + C) / 2; dv = C - A; L = (m[:, 1] * dv[:, 2] - m[:, 2] * dv[:, 1]).sum(); I = (m[:, 1]**2 + m[:, 2]**2).sum(); turn -= L / I
    return turn - 2 * PI
form = lambda b, k: -2 * PI * (1 - np.cos(b) / (np.cos(b)**2 + k * np.sin(b)**2)); cat = []
for kap in (1., 1.5):
    for bd in range(0, 86, 5): b = np.radians(bd); v = bend(b, kap); cat.append([kap, bd, R(np.degrees(-v), 2)]); assert abs(v - form(b, kap)) < 2e-3, (kap, bd, v, form(b, kap))
bs = np.arccos(np.sqrt(7) - 2); print(f'   ratio 1.0, bend 50 deg: {-np.degrees(bend(np.radians(50), 1.)):.1f} deg (cap {360 * (1 - np.cos(np.radians(50))):.1f}); ratio 1.5, bend {np.degrees(bs):.1f} deg: {-np.degrees(bend(bs, 1.5)):.1f} deg'); out['cat'] = cat

# 6 ---------------------------------------------------------------- Foucault without a formula: Newton on a turning Earth, and a vector carried round a circle of latitude
print('6  the pendulum of Foucault'); fou = []
for lam in (10, 30, 48.85, 70, 90):
    l = np.radians(lam); Om, w0 = 2 * PI, 2 * PI * 150; f = Om * np.sin(l); y = np.array([1., 0., 0., 0.]); n = 60000; h = 1. / n
    rhs = lambda y: np.array([y[2], y[3], -w0**2 * y[0] + 2 * f * y[3], -w0**2 * y[1] - 2 * f * y[2]]); best = [0, 0]; Q = []
    for i in range(n):
        a1 = rhs(y); a2 = rhs(y + h / 2 * a1); a3 = rhs(y + h / 2 * a2); a4 = rhs(y + h * a3); y = y + h / 6 * (a1 + 2 * a2 + 2 * a3 + a4)
        if i % 20 == 0: Q.append(y[:2].copy())
    Q = np.array(Q); w = 60; an = [];                                                                       # direction of the swing: long axis of the points of three swings
    for i in range(0, len(Q) - w, 10): C = Q[i:i + w].T @ Q[i:i + w]; an.append(.5 * np.arctan2(2 * C[0, 1], C[0, 0] - C[1, 1]))
    an = np.unwrap(np.array(an) * 2) / 2; tot = (an[-1] - an[0]) * len(Q) / (10 * (len(an) - 1))
    p = lambda s: np.array([np.cos(l) * np.cos(s), np.cos(l) * np.sin(s), np.sin(l)]); v = np.array([0., 1., 0.]); K = 20000
    for i in range(1, K + 1): r = p(2 * PI * i / K); v = v - r * (v @ r); v /= np.linalg.norm(v)
    car = np.degrees(np.arctan2(v @ [-np.sin(l), 0, np.cos(l)], v[1])); fou.append([lam, R(-np.degrees(tot), 1), R(-car % 360 if lam != 90 else 360, 1)]); print(f'   latitude {lam:5.2f}: Newton {-np.degrees(tot):6.1f} deg a day, carried vector {fou[-1][2]:6.1f}   360 sin = {360 * np.sin(l):6.1f}')
out['fou'] = fou

# 7 ---------------------------------------------------------------- the cone without approximation
print('7  phase of a state that comes back'); sx, sy, sz = np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1., -1.]).astype(complex); con = []
for deg in (60,):
    th = np.radians(deg)
    for g in (.8, .4, .2, .1, .05):                                                                        # g = hbar omega / Delta, Delta = 2 |d|, |d| = 1, hbar = 1
        om = 2 * g; T = 2 * PI / om; dp = np.array([np.sin(th), 0, np.cos(th) - om / 2]); L = np.linalg.norm(dp); w, u = np.linalg.eigh(dp[0] * sx + dp[2] * sz); psi = u[:, 1].astype(complex); p0 = psi.copy(); n = 4000; h = T / n; tot = 0.; last = psi
        for i in range(n):
            s = om * (i + .5) * h; d = [np.sin(th) * np.cos(s), np.sin(th) * np.sin(s), np.cos(th)]; psi = np.cos(h) * psi - 1j * np.sin(h) * (d[0] * sx + d[1] * sy + d[2] * sz) @ psi
        ov = np.vdot(p0, psi); want = -PI - L * T; left = -(-T - PI * (1 - np.cos(th)) - np.angle(ov)); left = (left + PI) % (2 * PI) - PI; con.append([g, R(left, 4), R(-PI / 2 * g * np.sin(th)**2, 4)]); assert abs(abs(ov) - 1) < 1e-4 and abs(np.exp(1j * want) - ov) < 1e-3
        print(f'   hbar omega / Delta = {g:4.2f}: comes back {abs(ov):.5f};  phase beyond the dynamical and the geometric one {left:8.4f}   next term {con[-1][2]:8.4f}')
out['cone'] = con
print(f'{time.time() - t0:.0f} s')
if OUT: json.dump(out, open(OUT, 'w'), separators=(',', ':'))
