#!/usr/bin/env python3
"""Problem session 7 (Lectures 13 and 14): every answer once more, by a way that does not use the formula of the solution.
  check.py [OUT.json]     prints formula against numerics; with a file name it also writes what the pictures need"""
import json, os, sys, time
for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS'): os.environ.setdefault(v, '1')
import numpy as np
OUT = sys.argv[1] if len(sys.argv) > 1 else None
out = {}; PI = np.pi; t0 = time.time()
R = lambda x, n=4: [R(v, n) for v in x] if np.ndim(x) else round(float(x), n)
E, H, KB = 1.602176634e-19, 6.62607015e-34, 1.380649e-23
SX, SY, SZ = np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1. + 0j, -1])
S = np.array([SX, SY, SZ])
ham = lambda d: np.tensordot(np.moveaxis(np.array(d), 0, -1), S, 1)                                       # d has shape (3, ...)
def crystal(kx, ky, dl, so=1.): return -2 * so * np.sin(kx), 2 * so * np.sin(ky), dl / 2 + 2 * (np.cos(kx) + np.cos(ky))     # the crystal of Lecture 13, hopping 1
def tiles(U):
    """flux of the Berry curvature through every tile of a closed mesh; U[i, j] = columns of the filled states; sign as in the lectures: F = -2 Im <du/dkx|du/dky>"""
    li = lambda A, B: (lambda z: z / abs(z))(np.linalg.det(np.einsum('ijak,ijal->ijkl', A.conj(), B))); X, Y = np.roll(U, -1, 0), np.roll(U, -1, 1); a, b = li(U, X), li(U, Y); return -np.angle(a * np.roll(b, -1, 0) / np.roll(a, -1, 1) / b)
def mesh(n, m=None): k = 2 * PI * np.arange(n) / n; q = 2 * PI * np.arange(m or n) / (m or n); return np.meshgrid(k, q, indexing='ij')

# 1 ---------------------------------------------------------------- numbers of a sheet, and a crystal that is really pushed
print('1  a sheet of 1 mm, cell 0.5 nm, 1 mV'); L, a, V, gap = 1e-3, .5e-9, 1e-3, .010; TB = H / (E * V * a / L)
print(f'   work on one cell {V * a / L:.1e} eV, round {TB:.2e} s, electrons over the line {L / a:.0e}, current {L / a * E / TB:.2e} A;  work = gap at {gap * L / a:.0f} V')
def push(dl, F, n=48, steps=None):
    """Schroedinger equation of all states of the lower band while a force F to the right turns kx once; returns how many cells they moved upward (sum over a column of momenta) and how much left the band"""
    kx, ky = mesh(n); st = steps or max(4000, int(60 * 2 * PI / F)); dt = 2 * PI / F / st; u = np.linalg.eigh(ham(crystal(kx, ky, dl)))[1][..., 0]; y = 0.
    for s in range(st):
        d = np.array(crystal(kx + F * (s + .5) * dt, ky, dl)); r = np.sqrt((d**2).sum(0)); h = ham(d / r); u = np.cos(r * dt)[..., None] * u - 1j * np.sin(r * dt)[..., None] * np.einsum('ijab,ijb->ija', h, u)
        vy = 2 * np.cos(ky)[..., None, None] * SY - 2 * np.sin(ky)[..., None, None] * SZ; y += dt * np.einsum('ija,ijab,ijb->', u.conj(), vy, u).real / n / n
    w = np.linalg.eigh(ham(crystal(kx, ky, dl)))[1][..., 1]; return y, (abs(np.einsum('ija,ija->ij', w.conj(), u))**2).mean()
out['push'] = []
for F in (.05, .2, 1., 3.): y, p = push(4., F, 24, None if F < 1 else 3000); out['push'].append(R([F, y, p])); print(f'   crystal at delta = 4, gap {2 * 2:.0f}: work on one cell {F:4} t: moved upward {y:+.4f} cells in a round, part that left the band {p:.1e}')

# 2 ---------------------------------------------------------------- the sum over all bands
print('2  Chern numbers of all bands')
def harper(kx, k, p, q):
    """square lattice with p/q flux quanta a cell, large cell of q columns; kx = phase over the large cell"""
    h = np.zeros(kx.shape + (q, q), complex); x = np.arange(q)
    for j in x: h[..., j, j] = -2 * np.cos(2 * PI * p * j / q + k)
    for j in x: i = (j + 1) % q; ph = np.exp(-1j * kx) if i == 0 else 1.; h[..., i, j] -= ph; h[..., j, i] -= np.conj(ph)
    return h
def bands(p, q, n=24, m=None):
    kx, k = mesh(n, m or n * max(1, q // 2)); w, u = np.linalg.eigh(harper(kx, k, p, q)); return w, [int(round(tiles(u[..., :r]).sum() / 2 / PI)) for r in range(1, q)]
for p, q in ((1, 3), (2, 5)): w, C = bands(p, q); D = np.diff([0] + C + [0]); print(f'   flux {p}/{q}: below the gaps {C}, each band {D.tolist()}, sum {D.sum()}')
kx, k = np.array([[.7]]), np.array([[1.9]]); e = 1e-5; h = harper(kx, k, 1, 3)[0, 0]; w, u = np.linalg.eigh(h); vx, vy = [(harper(kx + a, k + b, 1, 3)[0, 0] - harper(kx - a, k - b, 1, 3)[0, 0]) / 2 / e for a, b in ((e, 0), (0, e))]; vx, vy = u.conj().T @ vx @ u, u.conj().T @ vy @ u
F2 = np.array([[-2 * (vx[n, m] * vy[m, n]).imag / (w[n] - w[m])**2 if n != m else 0. for m in range(3)] for n in range(3)]); print('   what band n takes from band m at one momentum:', F2.round(4).tolist(), 'sum', f'{F2.sum():.0e}'); out['take'] = R(F2, 3)

# 3 ---------------------------------------------------------------- the mirror of time
print('3  curvature at k and at -k')
def pair(kx, ky, M=.7): f = 1 + np.exp(1j * kx) + np.exp(1j * ky); return -f.real, -f.imag, M + 0 * kx                                     # two different atoms a cell, all bridges real
for name, d in (('all bridges real', pair), ('crystal of Lecture 13, delta = 4', lambda x, y: crystal(x, y, 4.))):
    n = 60; kx, ky = mesh(n); u = np.linalg.eigh(ham(d(kx, ky)))[1][..., :1]; T = tiles(u); M = np.roll(T[::-1, ::-1], 0, (0, 1)); print(f'   {name}: largest F(k) + F(-k) over largest F: {abs(T + M).max() / abs(T).max():.1e}, sum / 2 pi = {T.sum() / 2 / PI:+.4f}'); out['map' + ('R' if d is pair else 'C')] = np.round(T[::2, ::2] / abs(T).max(), 2).tolist()
h1, h2 = [ham(crystal(np.array([.8 * s]), np.array([1.7 * s]), 4.))[0] for s in (1, -1)]; print('   H(-k) - H(k)* of the crystal, only the part with sin kx is left:', (h2 - h1.conj()).round(3).tolist(), 4 * np.sin(.8).round(4))
u = np.linalg.eigh(ham((lambda a, b, c: (-a, b, c))(*crystal(kx, ky, 4.))))[1][..., :1]; print(f'   sign of that part turned: {tiles(u).sum() / 2 / PI:+.4f}')

# 4 ---------------------------------------------------------------- change by two
print('4  the crystal of Lecture 13 while delta grows'); out['steps'] = []
for dl in np.arange(-10, 10.1, 1.): u = np.linalg.eigh(ham(crystal(kx, ky, dl + 1e-9)))[1][..., :1]; g = 2 * np.sqrt((np.array(crystal(kx, ky, dl))**2).sum(0)); out['steps'].append([dl, R(tiles(u).sum() / 2 / PI), R(g.min())])
print('  ', [(int(a), int(round(b)), c) for a, b, c in out['steps']])
for dl in (-8., 0., 8.): g = np.sqrt((np.array(crystal(kx, ky, dl))**2).sum(0)); print(f'   delta = {dl:+.0f}: gap closes at', [(int(round(kx[i, j] / PI)), int(round(ky[i, j] / PI))) for i, j in zip(*np.where(g < 1e-9))], '(units of pi)')

def two(x, y, dl, e=.2): return -2 * np.sin(x), 2 * np.sin(y), dl / 2 + 2 * ((1 + e) * np.cos(x) + (1 - e) * np.cos(y))             # hopping to the right stronger than hopping upward
D = np.arange(-9.95, 10, .1); out['two'] = [[int(round(tiles(np.linalg.eigh(ham(f(kx, ky, d)))[1][..., :1]).sum() / 2 / PI)) for d in D] for f in (crystal, two)]
for n, C in zip(('hoppings equal', 'hopping 1.2 t to the right, 0.8 t upward'), out['two']): print(f'   {n}: C changes at', [(round(float(D[i] + .05), 2), C[i], C[i + 1]) for i in range(len(D) - 1) if C[i] != C[i + 1]])

# 5 ---------------------------------------------------------------- one half
print('5  half a flux quantum a cell')
def sheet(L, p, q):
    N = L * L; h = np.zeros((N, N)); i = lambda x, y: (x % L) * L + y % L
    for x in range(L):
        for y in range(L): h[i(x + 1, y), i(x, y)] = h[i(x, y), i(x + 1, y)] = -1; s = -(-1.)**x; h[i(x, y + 1), i(x, y)] = h[i(x, y), i(x, y + 1)] = s
    return np.linalg.eigvalsh(h)
w = sheet(24, 1, 2); out['half'] = R(w, 3); c = 2 * PI * np.arange(24) / 24; g = np.sort(np.concatenate([s * 2 * np.sqrt(np.cos(c[:12, None])**2 + np.cos(c[None])**2).ravel() for s in (-1, 1)])); print(f'   sheet of 24 x 24 cells, all {len(w)} levels against the formula: largest difference {abs(w - g).max():.1e};  from {w[0]:.4f} to {w[-1]:.4f}, 2 sqrt 2 = {8**.5:.4f};  states at zero {np.sum(abs(w) < 1e-9)}')
dk = .01; lo = np.linalg.eigvalsh(harper(np.array([[PI + 2 * dk]]), np.array([[PI / 2]]), 1, 2))[0, 0]; print(f'   near the touching point: energy over angle {lo[1] / dk:.4f} t;  velocity for t = 1 eV, a = 0.25 nm: {lo[1] / dk * .25e-9 / (H / 2 / PI / E):.2e} m/s')

# 6 ---------------------------------------------------------------- three sevenths
print('6  flux 3/7'); w, C = bands(3, 7, 24); r = np.arange(1, 7); s = (r - 3 * np.array(C)) / 7; print(f'   below the gaps C = {C}, s = {s.tolist()}, bands {np.diff([0] + C + [0]).tolist()}'); lohi = [[w[..., j].min(), w[..., j].max()] for j in range(7)]; out['b37'] = R(lohi); out['C37'] = C; b3 = bands(1, 3, 48)[0]; out['b13'] = R([[b3[..., j].min(), b3[..., j].max()] for j in range(3)]); print('   gaps', [round(float(b[0] - a[1]), 4) for a, b in zip(lohi, lohi[1:])])
def spectrum(p, q): kx, k = np.array([[0., PI], [0., PI]]), np.array([[0., 0.], [PI / q, PI / q]]); w = np.linalg.eigvalsh(harper(kx, k, p, q)); return [[w[..., j].min(), w[..., j].max()] for j in range(q)]
from math import gcd
out['fly'] = [[p / q, *R(b, 3)] for q in range(2, 26) for p in range(1, q) if gcd(p, q) == 1 for b in spectrum(p, q)]

# 7 ---------------------------------------------------------------- the laboratory
print('7  two layers of graphene, new cell of 25 nm'); a0 = .246; th = 2 * np.arcsin(a0 / 2 / 25); print(f'   angle {np.degrees(th):.3f} degrees')
g = np.arange(-130, 131); i, j = np.meshgrid(g, g); P = np.stack([a0 * (i + j / 2), a0 * j * 3**.5 / 2], -1).reshape(-1, 2); c, s = np.cos(th), np.sin(th); Q = P @ np.array([[c, -s], [s, c]]); B = np.array([[a0, a0 / 2], [0, a0 * 3**.5 / 2]]); f = np.linalg.solve(B, Q.T); d = f - np.round(f); m = np.minimum.reduce([np.hypot(*(B @ (d + np.array([[x], [y]])))) for x in (-1, 0, 1) for y in (-1, 0, 1)]); rad = np.hypot(*Q.T); ok = (m < .02) & (rad > 5) & (rad < 30); print(f'   nearest places where the atoms of the two layers meet again: {rad[ok][np.argsort(m[ok])[:6]].round(1).tolist()} nm')
A = 25e-9**2 * 3**.5 / 2; B1 = H / E / A; print(f'   one flux quantum a cell at {B1:.2f} T, 1/3 at {B1 / 3:.2f} T, 1/4 at {B1 / 4:.2f} T')
w, _ = bands(1, 3, 48); g = w[..., 1].min() - w[..., 0].max(); print(f'   first gap at 1/3: {g:.4f} t (3 - sqrt 3 = {3 - 3**.5:.4f}), for t = 2 meV {2 * g:.2f} meV = {2 * g * 1e-3 * E / KB:.0f} K')
print(f'   1 K = {KB / E * 1e3:.3f} meV = {KB / E * 1e3 / 2:.3f} t;  1.27 t = {1.27 * 2:.2f} meV')
print(f'{time.time() - t0:.0f} s')
if OUT: json.dump(out, open(OUT, 'w'), separators=(',', ':'))
