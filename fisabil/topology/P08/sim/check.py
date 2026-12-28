#!/usr/bin/env python3
"""Problem session 8 (Lectures 15 and 16): every answer once more, from the bridges of the honeycomb, by a way that does not use the formula of the solution.
  check.py [OUT.json]     prints formula against numerics; with a file name it also writes what the pictures need"""
import json, os, sys, time
for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS'): os.environ.setdefault(v, '1')
import numpy as np
from scipy.optimize import minimize
from scipy.sparse import coo_matrix, diags
from scipy.sparse.linalg import eigsh
OUT = sys.argv[1] if len(sys.argv) > 1 else None
out = {}; PI = np.pi; S3 = np.sqrt(3); t0 = time.time()
R = lambda x, n=4: [R(v, n) for v in x] if np.ndim(x) else round(float(x), n)
E, HB, ME, KB = 1.602176634e-19, 1.054571817e-34, 9.1093837e-31, 1.380649e-23
b, t = .142, 3.; V = 1.5 * b * t                                                                          # bridge (nm), hopping (eV), hbar v (eV nm)
L2 = lambda B: HB / (E * max(B, 1e-9)) * 1e18                                                                        # square of the magnetic length, nm^2
h = lambda k1, k2, t3=1.: 1 + np.exp(1j * k1) + t3 * np.exp(1j * k2)                                      # sum of the three bridges, in units of t

# 1 ---------------------------------------------------------------- the two tips meet
print('1  third bridge stronger: where do the bands touch?')
def zeros(t3, n=60):
    k = 2 * PI * (np.arange(n) + .5) / n - PI; A, B = np.meshgrid(k, k, indexing='ij'); f = abs(h(A, B, t3)); found = []
    for i in np.argsort(f.ravel())[:14]:
        r = minimize(lambda p: abs(h(p[0], p[1], t3)), (A.flat[i], B.flat[i]), method='Nelder-Mead', options=dict(xatol=1e-9, fatol=1e-12)); p = np.angle(np.exp(1j * r.x))
        if all(abs(np.exp(1j * p) - np.exp(1j * q)).max() > 1e-3 for q, _ in found): found.append((p, r.fun))
    return found
def turn(p, t3, r=.05): a = np.linspace(0, 2 * PI, 400); return round(np.unwrap(np.angle(h(p[0] + r * np.cos(a), p[1] + r * np.sin(a), t3)))[[0, -1]] @ [-1, 1] / 2 / PI)
out['heads'] = []
for t3 in (1., 1.25, 1.5, 1.75, 1.95):
    z = [p for p, f in zeros(t3) if f < 1e-6]; z.sort(key=lambda p: -p[0]); out['heads'].append(R([t3, *z[0], *z[1]])); print(f'   t3 = {t3}: {len(z)} points at', *(f'({np.degrees(p[0]):.1f}, {np.degrees(p[1]):.1f})' for p in z), f' formula k1 = {np.degrees(np.arccos(t3**2 / 2 - 1)):.1f};  turns of h around them', *(turn(p, t3) for p in z))
gap = [[x, 2 * min(f for _, f in zeros(x))] for x in (1.8, 1.9, 2., 2.1, 2.2, 2.4, 2.6)]; out['gap'] = R(gap); print('   gap / t against t3:', R(gap, 3))
A1, A2 = S3 * b * np.array([.5, S3 / 2]), S3 * b * np.array([-.5, S3 / 2]); D1 = A1 - 2 * A2; u1 = D1 / np.linalg.norm(D1); u2 = np.array([-u1[1], u1[0]])
e = lambda q, u: t * abs(h(q * u @ A1, PI + q * u @ A2, 2.)); q = .02
print(f'   at t3 = 2t: along the strong bridge energy / q = {e(q, u1) / q / V:.4f} hbar v (formula 2);  across it energy / q^2 = {e(q, u2) / q**2:.5f}, formula {.75 * t * b * b:.5f} eV nm^2')
out['meet'] = [[R(s * x, 3), R(e(s * x, u1)), R(e(s * x, u2), 5)] for s in (-1, 1) for x in (np.linspace(4, 0, 17) if s < 0 else np.linspace(.25, 4, 16))]

# 2 ---------------------------------------------------------------- ladders at 45 tesla
print('2  first step at 45 T')
def sheet(B, rows, layers=1, g1=0., k=None):
    """a wide strip of the honeycomb in a field, plane wave along the strip: chain of atoms, bridge t, then two bridges 2 t cos(...). Energies near 0 of the states that sit in the middle"""
    y = 1.5 * b * np.arange(rows); y -= y.mean(); k = 4 * PI / (3 * S3 * b) if k is None else k; per = 2 * layers; N = per * rows; d1, d3, dl = np.zeros(N), np.zeros(N), np.zeros(N)
    rowsM, colsM, val = [], [], []
    def add(i, j, v): rowsM.extend(i); colsM.extend(j); val.extend(np.broadcast_to(v, len(i)))
    r = np.arange(rows)
    for l in range(layers):
        z = y + l * b; A, Bb = per * r + 2 * l, per * r + 2 * l + 1; add(A, Bb, -t); add(Bb[:-1], A[1:], -2 * t * np.cos((k + (z[:-1] + 1.25 * b) / L2(B)) * S3 / 2 * b))
    if layers == 2: add(per * r + 1, per * r + 2, g1)
    H = coo_matrix((val, (rowsM, colsM)), shape=(N, N)); H = (H + H.T).tocsc(); w, v = eigsh(H, k=30, sigma=1e-4, which='LM'); m = abs(np.repeat(y, per)) < .25 * (y[-1] - y[0]); z = np.where(abs(w) < 1e-6)[0]
    if len(z): v[:, z] = v[:, z] @ np.linalg.eigh(v[m][:, z].T @ v[m][:, z])[1]                              # states of equal energy: sort them by their place (middle or edge)
    s = (v[m]**2).sum(0) > .9; o = np.argsort(w[s]); return w[s][o]
def parabola(B, M, a=.1, W=60.): x = np.arange(-W / 2, W / 2, a); c = HB**2 / (2 * M * ME) / E * 1e18; return np.sort(eigsh(diags([2 * c / a**2 + c * x**2 / L2(B)**2, np.full(len(x) - 1, -c / a**2), np.full(len(x) - 1, -c / a**2)], [0, 1, -1]).tocsc(), k=4, sigma=0, which='LM')[0])
E1 = lambda B: V * np.sqrt(2 / L2(B)); wc = lambda B, M: HB * B / (M * ME); w = sheet(45, 300); w = w[w > -1e-3]; g = parabola(45, .067)
print(f'   graphene: formula {E1(45):.4f} eV = {E1(45) * E / KB:.0f} K; strip {w[1] - w[0]:.4f}, levels / first', R(w[:5] / w[1], 3)); print(f'   GaAs: formula {wc(45, .067):.4f} eV = {wc(45, .067) * E / KB:.0f} K; chain', R(np.diff(g)))
v = V * E * 1e-9 / HB; print(f'   v = {v:.3e} m/s; equal at {2 * (.067 * ME * v)**2 / (E * HB):.0f} T'); out['steps'] = [[B, R(E1(B)), R(wc(B, .067))] for B in range(0, 61, 2)]; out['lev'] = R(w[:6]); out['ga'] = R(g)
out['dots2'] = [[B, R((lambda w: w[w > 1e-3][0])(sheet(B, 420))), R(np.diff(parabola(B, .067, .15, 90.))[0])] for B in (15, 30, 45, 60)]; print('   steps of the strip and of the chain at 15, 30, 45, 60 T', out['dots2'])

# 3 ---------------------------------------------------------------- a barrier that disappears
print('3  barrier 0.2 eV, 100 nm, electron 0.08 eV')
en, V0, D = .08, .2, 100.
def through(th, D=D, V0=V0, f=1.):
    """atoms in a row across the barrier, plane wave along it; the wave is carried from atom to atom. No spinor, no matching rule. f < 1: a finer honeycomb with the same speed"""
    b, t = globals()['b'] * f, globals()['t'] / f
    qy = en / V * np.sin(th); c = 2 * t * np.cos((4 * PI / (3 * S3 * b) + qy) * S3 / 2 * b); n = round(D / (1.5 * b))
    def M(U): e = en - U; P = np.array([[0, 1], [-c / t, -e / t]]); Q = np.array([[0, 1], [-t / c, -e / c]]); return Q @ P             # (last atom, this atom) -> one row further
    lam, u = np.linalg.eig(M(0)); cur = (u[0].conj() * u[1]).imag; i = np.argmax(cur); j = 1 - i
    X = np.linalg.solve(u, np.linalg.matrix_power(M(V0), n) @ u)                             # waves out = X waves in
    r = -X[j, i] / X[j, j]; tr = X[i, i] + X[i, j] * r; T = abs(tr)**2; return T if abs(T + abs(r)**2 - 1) < 1e-6 else 1 / 0
def kl(th): q, Q = en / V, (V0 - en) / V; Qx = np.sqrt(Q * Q - (q * np.sin(th))**2 + 0j); return float(1 / (np.cos(Qx * D)**2 + ((-Q - q * np.sin(th)**2) / (Qx * np.cos(th)) * np.sin(Qx * D))**2).real)
a = np.radians(np.arange(0, 89.01, .5)); T = np.array([through(x) for x in a]); F = np.array([kl(x) for x in a]); i = np.where((T[1:-1] > T[2:]) & (T[1:-1] > T[:-2]))[0] + 1
print('   rows of atoms: complete passage at', [(R(np.degrees(a[j]), 1), R(T[j], 4)) for j in i], f' at 0 degrees {T[0]:.5f};  formula: {np.degrees(np.arcsin(np.sqrt(((V0 - en) / V)**2 - (5 * PI / D)**2) / (en / V))):.1f} degrees; largest distance of the two curves {abs(T - F).max():.3f}')
aa = np.radians(np.arange(50, 60, .1)); print('   honeycomb four times finer, same speed: complete passage at', R(np.degrees(aa[np.argmax([through(x, f=.25) for x in aa])]), 1)); print('   Qx D / pi from', R(D * (V0 - en) / V / PI, 2), 'to', R(D / V / PI * np.sqrt((V0 - en)**2 - en**2), 2)); out['T'] = [[R(np.degrees(x), 1), R(y), R(z)] for x, y, z in zip(a, T, F)]

# 4 ---------------------------------------------------------------- two layers
print('4  two layers: levels in a field, four atoms a cell'); g1 = .39; M = g1 / (2 * V**2); Bb = 2.
w = sheet(Bb, 1900, 2, g1); z = w[abs(w) < 2e-3]; p = w[w > 2e-3]; w0 = 1 / (M * L2(Bb)); print(f'   {Bb:.0f} T: energies near zero {R(z, 5)}; others / hbar wc', R(p[:4] / w0, 3), ' formula', R([np.sqrt(n * (n - 1)) for n in (2, 3, 4, 5)], 3), f'  hbar wc = {w0 * 1e3:.2f} meV, mass {M * HB**2 / E * 1e18 / ME:.4f} m_e')
z1 = sheet(Bb, 1900); print('   one layer: levels near zero', (abs(z1) < 2e-3).sum()); out['two'] = R(w * 1e3, 2); out['one'] = R(z1 * 1e3, 2)
def wall2(D, U=.2, en=.05):
    """straight at a wall: four atoms a cell, amplitudes carried from row to row; inside the wall every atom is raised by U. Returns the part that passes"""
    c = -2 * t * np.cos(2 * PI / 3); n = round(D / (1.5 * b))                                            # straight at the wall: hoppings -t and +t in turn
    def M(e):                                                                                            # (B1, B2 of the last row, A1, A2 of this row) -> the same one row further
        B1 = np.array([c, 0, -e, 0]) / t; B2 = (c * np.eye(4)[1] + g1 * B1 - e * np.eye(4)[3]) / t; return np.array([B1, B2, (e * B1 + t * np.eye(4)[2] - g1 * np.eye(4)[3]) / c, (e * B2 + t * np.eye(4)[3]) / c])
    lam, u = np.linalg.eig(M(en)); cur = c * ((u[0].conj() * u[2]) + (u[1].conj() * u[3])).imag; run = abs(abs(lam) - 1) < 1e-6; right = [i for i in range(4) if (run[i] and cur[i] > 0) or abs(lam[i]) < 1 - 1e-6]; left = [i for i in range(4) if i not in right]
    X = np.linalg.solve(u, np.linalg.matrix_power(M(en - U), n) @ u); k = [i for i in right if run[i]][0]                                       # out = X in; in: wave k coming, waves `left` going back; out: only waves `right`
    r = np.linalg.solve(X[np.ix_(left, left)], -X[left, k]); T = abs(X[k, k] + X[k, left] @ r)**2; rr = [abs(r[a])**2 for a, i in enumerate(left) if run[i]][0]; assert abs(T + rr - 1) < 1e-5; return T
out['wall'] = [[d, wall2(d)] for d in (1, 2, 3, 5, 7, 10, 15, 20)]; print('   straight at a wall of 0.2 eV, part that passes:', [(d, f'{x:.1e}') for d, x in out['wall']], f"; decay length of the probability {-10 / np.log(out['wall'][-1][1] / out['wall'][-3][1]):.2f} nm, from the four atoms {V / 2 / np.sqrt(.15 * (g1 - .15)):.2f} nm")

# 5 ---------------------------------------------------------------- a walk on the map
print('5  Haldane sheet, shortcut 0.1 t, m = 0.3 t')
def haldane(k1, k2, m, s, ph):
    H = np.zeros(np.shape(k1) + (2, 2), complex); f = [(1, -1), (0, 1), (-1, 0)]
    for n, l in f:
        x = np.exp(1j * (n * k1 + l * k2)); u = -s * np.exp(1j * ph) * x.conj(); d = -s * np.exp(1j * ph) * x; H[..., 0, 0] += u + u.conj(); H[..., 1, 1] += d + d.conj()
    H[..., 0, 0] += m; H[..., 1, 1] -= m; H[..., 1, 0] = -h(k1, k2); H[..., 0, 1] = H[..., 1, 0].conj(); return H
def chern(m, s, ph, n=60):
    k = 2 * PI * (np.arange(n) + .5) / n; U = np.linalg.eigh(haldane(*np.meshgrid(k, k, indexing='ij'), m, s, ph))[1][..., 0]; o = lambda a, c: (a.conj() * c).sum(-1); X, Y = np.roll(U, -1, 0), np.roll(U, -1, 1)
    XY = np.roll(X, -1, 1); return -np.angle(o(U, X) * o(X, XY) * o(XY, Y) * o(Y, U)).sum() / 2 / PI
K = np.array([2 * PI / 3, -2 * PI / 3]); gapat = lambda p, m, s, ph: (lambda e: e[1] - e[0])(np.linalg.eigvalsh(haldane(np.array(p[0]), np.array(p[1]), m, s, ph))); out['walk'] = []
for d in range(0, 361, 5): p = np.radians(d); out['walk'].append(R([d, gapat(K, .3, .1, p), gapat(-K, .3, .1, p), chern(.3, .1, p)], 3))
f = np.radians(np.arange(0, 360, .1)); gk, gp = (np.array([gapat(s * K, .3, .1, p) for p in f]) for s in (1, -1)); mn = lambda g: [round(float(np.degrees(f[i])), 1) for i in range(1, len(f) - 1) if g[i] < g[i - 1] and g[i] < g[i + 1] and g[i] < .01]
print('   gap closes at K for', mn(gk), ' at K-prime for', mn(gp), f' formula arcsin {np.degrees(np.arcsin(.3 / (.3 * S3))):.1f}'); print('   Chern number at 0, 60, 90, 180, 270:', [R(chern(.3, .1, np.radians(d)), 3) for d in (0, 60, 90, 180, 270)], ' smaller gap', [R(min(gapat(K, .3, .1, np.radians(d)), gapat(-K, .3, .1, np.radians(d))), 3) for d in (0, 60, 90)])
ks = 2 * PI * np.arange(90) / 90; full = lambda d: (lambda e: (e[..., 1] - e[..., 0]).min())(np.linalg.eigvalsh(haldane(*np.meshgrid(ks, ks, indexing='ij'), .3, .1, np.radians(d)))); print('   smallest distance of the bands over the whole zone at 0, 60, 90:', [R(full(d), 3) for d in (0, 60, 90)])

# 6 ---------------------------------------------------------------- light that turns
print('6  circular light: a full round, moment by moment'); hv = .6582                                    # speed 10^6 m/s
def light(F, W0, n=4000):
    """phase that the state at the tip collects in one round of the light; honeycomb with bridges, speed 10^6 m/s"""
    tt = hv / (1.5 * b); dk = F * 1e-9 / W0; U = np.eye(2, dtype=complex); T = 2 * PI / W0; dt = T / n; k0 = np.array([4 * PI / (3 * S3 * b), 0.])
    for j in range(n):
        a = 2 * PI * (j + .5) / n; k = k0 + dk * np.array([np.cos(a), np.sin(a)]); x = -tt * h(k @ A1, k @ A2); H = np.array([[0, np.conj(x)], [x, 0]]); e = abs(x) + 1e-30; U = (np.cos(e * dt) * np.eye(2) - 1j * np.sin(e * dt) * H / e) @ U
    q = np.angle(np.linalg.eigvals(U)) / T; g = abs(q[0] - q[1]); return min(g, W0 - g)
def th(F, W0): W = F * 1e-9 * hv / W0; return W, 2 * (np.sqrt(W0**2 / 4 + W * W) - W0 / 2), 2 * W * W / W0
for F, W0, s in ((2.6e7, .191, ''), (1.3e7, .191, ' half the field'), (2.6e7, .382, ' twice the photon energy')): W, g, ap = th(F, W0); print(f'   {F:.1e} V/m, {W0} eV: W = {W:.4f}, gap {g:.4f} eV, fast approximation {ap:.4f}, full round {light(F, W0):.4f}{s}')
out['light'] = [[F, R(th(F * 1e7, .191)[1]), R(th(F * 1e7, .191)[2]), R(light(F * 1e7, .191, n=1500))] for F in (0, .4, .8, 1.3, 1.7, 2.1, 2.6, 3)]

# 7 ---------------------------------------------------------------- a narrow strip
print('7  strip of the Haldane sheet: how much do the two edges feel each other?')
def strip(N, s, ph=PI / 2):
    """strip with armchair edges, N lines of atoms, momentum 0 along the strip: the distance between the two edge levels"""
    pts = [(j, i) for j in range(N) for i in range(2)]; w = S3 / 2; pos = np.array([(j * w, 1.5 * (j % 2) + i) for j, i in pts]); n = len(pts); H = np.zeros((n, n), complex)
    for a in range(n):
        for c in range(n):
            for sh in (-3, 0, 3):
                d = pos[c] + (0, sh) - pos[a]; r = np.hypot(*d); same = pts[a][1] == pts[c][1]
                if abs(r - 1) < 1e-6 and not same: H[c, a] -= 1
                if abs(r - S3) < 1e-6 and same: along = any(abs(np.angle(np.exp(1j * (np.arctan2(d[1], d[0]) - x)))) < .1 for x in (0, 2 * PI / 3, 4 * PI / 3)); H[c, a] -= s * np.exp(1j * ph * (1 if along == (pts[a][1] == 0) else -1))
    e = np.linalg.eigvalsh(H); return e[N] - e[N - 1], (N + 1) * w
out['strip'] = []
for s in (.1, .05):
    L = [strip(N, s)[::-1] for N in (8, 14, 20, 26, 32, 38, 50, 62)]; x, y = np.array(L).T; ok = y > 1e-10; sl = -1 / np.polyfit(x[ok][-4:], np.log(y[ok][-4:]), 1)[0]; print(f'   shortcut {s} t: distance of the two levels falls with length {sl:.3f} b, formula hbar v / m = {1.5 / (3 * S3 * s):.3f} b; values', [f'{p:.1e}' for p in y]); out['strip'].append([s, R(x * b, 3), [float(f'{p:.3e}') for p in y]])
xi = V / (3 * S3 * .1 * t); print(f'   xi = {xi:.2f} nm, width for 1e-9: {xi / 2 * np.log(1e9):.1f} nm;  Hamburg: xi = {hv / .0355:.1f} nm, width {hv / .0355 / 2 * np.log(1e9):.0f} nm')
print(f'done, {time.time() - t0:.0f} s')
if OUT: json.dump(out, open(OUT, 'w'))
