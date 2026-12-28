#!/usr/bin/env python3
"""Problem session 5 (Lectures 9 and 10): every answer once more, by a way that does not use the formula of the solution.
  check.py [OUT.json]     prints formula against numerics; with a file name it also writes what the pictures need"""
import json, sys, time
import numpy as np
from scipy.optimize import brentq
OUT = sys.argv[1] if len(sys.argv) > 1 else None
rng = np.random.default_rng(5); out = {}; PI = np.pi; t0 = time.time()
R = lambda x, n=4: [R(v, n) for v in x] if np.ndim(x) else round(float(x), n)
H_MEV_PS, E = 4.135667696, 1.602176634e-19                                                         # Planck's constant in meV ps, charge of the electron

def row(inner, outer, up=None, skip=None):
    """open row of N cells; bridges inner (inside a cell), outer (second atom of a cell to the first of the next), skip (second of n to the first of n + 2), energies up of the atoms"""
    N = len(inner); H = np.zeros((2 * N, 2 * N)); i = np.arange(N); H[2 * i, 2 * i + 1] = inner; j = i[:-1]; H[2 * j + 1, 2 * j + 2] = outer[:N - 1]
    if skip is not None: j = i[:-2]; H[2 * j + 1, 2 * j + 4] = skip[:N - 2]
    H = H + H.T; return H if up is None else H + np.diag(up)

# 1 ---------------------------------------------------------------- how far the state at the end reaches
print('1  the state at the end of a row, from all levels of a row of 40 cells')
def end(t1, t2, N=40): w, u = np.linalg.eigh(row(np.full(N, t1), np.full(N, t2))); k = np.argsort(abs(w))[:2]; v = u[:, k]; a = v[0]; s = v @ (a / np.linalg.norm(a)); return (s**2).reshape(N, 2).sum(1)
P = end(1, 3); c = np.cumsum(P); M = int(np.argmax(c > .999)) + 1; xi = -2 / np.polyfit(np.arange(8), np.log(P[:8]), 1)[0]; q = brentq(lambda t2: end(1, t2)[0] - .5, 1.1, 3)
print(f'   bridges 1 and 3: length {xi:.4f} cells (1/ln 3 = {1 / np.log(3):.4f}); probability in the first cells {np.round(c[:5], 5)}; more than 0.999 from {M} cells on')
print(f'   the first cell holds one half for the outer bridge {q:.4f} (square root of 2)'); out['end'] = {'P': R(P[:8], 5), 'half': R(end(1, 2**.5)[:8], 5), 'c': R(c[:8], 5)}

# 2 ---------------------------------------------------------------- from end to end: only the equation of motion
print('2  from one end to the other')
def cross(N, t1=2.5, t2=5.):
    w, u = np.linalg.eigh(row(np.full(N, t1), np.full(N, t2))); e = np.sort(abs(w))[0]; k = np.argsort(abs(w))[:2]; L = u[:, k] @ u[0, k]; L /= np.linalg.norm(L); c = u.T @ L; tm = np.linspace(0, .8 * H_MEV_PS / 2 / e, 1601); S = u[1::2]
    far = np.array([(abs(S @ (np.exp(-2j * PI * w * t / H_MEV_PS) * c))**2).sum() for t in tm]); mid = (abs(u[N - 1:N + 1] @ (np.exp(-2j * PI * np.outer(w, tm) / H_MEV_PS) * c[:, None]))**2).sum(0).max(); return e, tm, far, tm[np.argmax(far)], mid
for N in (5, 10): e, tm, far, best, mid = cross(N); print(f'   {N} cells: level {e:.4f} meV, largest probability {far.max():.4f} at the other end after {best:.2f} ps   h/4e = {H_MEV_PS / 4 / e:.2f} ps;  never more than {mid:.3f} on the two atoms in the middle'); out['cross%d' % N] = {'e': R(e, 5), 't': R(tm[::40], 3), 'p': R(far[::40], 4)}

# 3 ---------------------------------------------------------------- a bridge that skips a cell
print('3  two states on the same kind of atom')
sk = []
for t2 in (0, .1, .3, .5, .8, 1.1):
    N = 60; w = np.sort(abs(np.linalg.eigvalsh(row(np.full(N, .5), np.full(N, t2), skip=np.full(N, 1.))))); sk.append([t2, R(w[:6], 5)]); print(f'   middle bridge {t2:.1f}: four levels nearest to zero {w[:4].max():.1e}, the next {w[4]:.3f}')
out['skip'] = sk; w, u = np.linalg.eigh(row(np.full(60, .5), np.zeros(60), skip=np.full(60, 1.))); k = np.argsort(abs(w))[:4]; v = u[:, k]; f = lambda i: (lambda s: s / np.linalg.norm(s))(v @ v[i]); out['two'] = R([f(0)[:20], f(2)[:20]], 4); print('   amplitudes of the two states on the first atoms:', np.round(f(0)[:12:2], 3), np.round(f(2)[:12:2], 3))
wrong = 0
for _ in range(100): N = 60; j = lambda a: a * rng.uniform(.8, 1.2, N); w = np.sort(abs(np.linalg.eigvalsh(row(j(.5), j(.4), skip=j(1.))))); wrong += int(w[3] > 1e-6)
print(f'   100 rows with random bridges: rows without four levels at zero: {wrong}')

br = []
for a in (0, .05, .1, .15, .2): H = row(np.full(60, .5), np.full(60, .4), skip=np.full(60, 1.)); i = 2 * np.arange(59); H[i, i + 2] = H[i + 2, i] = a; w, u = np.linalg.eigh(H); k = np.argsort(abs(w))[:4]; k = [q for q in k if (u[:20, q]**2).sum() > .5]; br.append([a, R(np.sort(w[k]), 4) if a else [0., 0.]])
print('   a bridge between first atoms moves the two levels at the left end:', br); out['first'] = br

# 4 ---------------------------------------------------------------- charge at a border between two orders, atoms of different energy: electrons are counted, no field theory
print('4  charge at the border'); wall = []
def border(ratio, D=.06, n=1201, W=170):
    """row of n atoms, bridges 1 + D tanh(x / width) (-1)^j with the border in the middle, energies +- m; half the gap for m = 0 is Delta = 2 D; charge near the middle against the even filling"""
    x = np.arange(n) - (n - 1) / 2; s = (-1.)**np.arange(n); m = 2 * ratio * D; b = 1 + D * np.tanh((x[:-1] + .5) / (1 / D)) * s[:-1]; H = np.diag(m * s) + np.diag(-b, 1) + np.diag(-b, -1); w, u = np.linalg.eigh(H); mid = np.argmin(abs(w - m * np.sign(ratio + 1e-9)) + 10 * ((abs(u[abs(x) < 60])**2).sum(0) < .9)); res = []
    for full in (0, 1):
        occ = [k for k in range(n) if (w[k] < 0 and k != mid) or (k == mid and full)]; rho = (u[:, occ]**2).sum(1) - .5; g = 1 / (1 + np.exp((abs(x) - W) / 12)); res.append(-(rho * g).sum())
    return res, w[mid]
for r in (0, .3, 3**-.5, 1, 1.7, 3): (e, f), lv = border(r); F = np.arctan2(1, r) / PI; wall.append([R(r), R(e), R(f)]); print(f'   m/Delta = {r:.3f}: charge {e:+.4f} (level empty), {f:+.4f} (level full)   minus arctan(Delta/m)/pi = {-F:+.4f}, plus one {1 - F:+.4f}')
out['wall'] = wall

# 5, 7 ------------------------------------------------------------- the pump
def ring(t1, t2, m, N=40):
    H = np.zeros((2 * N, 2 * N)); i = np.arange(N); H[2 * i, 2 * i + 1] = -t1; j = (2 * i + 2) % (2 * N); H[2 * i + 1, j] = -t2; H = H + H.T; H[2 * i, 2 * i] = m; H[2 * i + 1, 2 * i + 1] = -m; return H
def turns(path, N=40, n=240):
    """electrons that cross every wall during a closed way (t1 - t2, m) = path(s), s from 0 to 1, t1 + t2 = 2: turn of the angle of all electrons on a ring"""
    pos = np.repeat(np.arange(N), 2) + np.tile([.25, .75], N); ph = []; gap = 9
    for s in np.linspace(0, 1, n + 1): x, y = path(s); w, u = np.linalg.eigh(ring(1 + x / 2, 1 - x / 2, y, N)); o = u[:, :N]; ph.append(np.angle(np.linalg.det(o.T @ (np.exp(2j * PI * pos / N)[:, None] * o)))); gap = min(gap, w[N] - w[N - 1])
    p = np.unwrap(ph); return (p[-1] - p[0]) / 2 / PI, gap, p
print('5  which way counts'); C, S = np.cos, np.sin; T = 2 * PI; W5 = {'circle, centre 0.5, radius 0.4': lambda s: (.5 + .4 * C(T * s), .4 * S(T * s)), 'circle, centre 0.5, radius 0.6': lambda s: (.5 + .6 * C(T * s), .6 * S(T * s)), 'figure of eight, point in the right loop': lambda s: (.6 * S(T * s) - .3, .5 * S(2 * T * s)), 'the second 30 degrees behind the first': lambda s: (.6 * C(T * s), .6 * C(T * s - PI / 6)), 'the second 30 degrees ahead': lambda s: (.6 * C(T * s), .6 * C(T * s + PI / 6))}
out['ways'] = []
for k, f in W5.items(): c, g, _ = turns(f); out['ways'].append(R(c, 3)); print(f'   {k}: {c:+.4f} electrons, smallest gap {g:.2f}')

# 6 ---------------------------------------------------------------- light to the right, electrons to the left
print('6  a sliding wave over a row of atoms'); sl = {}
def wave(p, q, V=1.5, M=12, n=240):
    """ring of q M atoms, energy V cos(2 pi p j / q - theta), M electrons; atoms that the electrons move in one round of theta, divided by q"""
    L = q * M; j = np.arange(L); K = -(np.roll(np.eye(L), 1, 0) + np.roll(np.eye(L), -1, 0)); ph = []
    for th in np.linspace(0, 2 * PI, n + 1): w, u = np.linalg.eigh(K + np.diag(V * np.cos(2 * PI * p * j / q - th))); o = u[:, :M]; ph.append(np.angle(np.linalg.det(o.T @ (np.exp(2j * PI * j / L)[:, None] * o))))
    z = np.unwrap(ph); return (z[-1] - z[0]) / 2 / PI, z / 2 / PI * q
for p, q in ((1, 3), (2, 3), (2, 5), (3, 5)): c, z = wave(p, q); sl[f'{p}/{q}'] = R(c, 3); print(f'   p/q = {p}/{q}: {c:+.4f} electrons per round;  C p - 1 = {round(c) * p - 1}, a multiple of {q}: {(round(c) * p - 1) % q == 0}')
out['slide'] = sl; out['move'] = {'a': R(wave(1, 3)[1][::8], 3), 'b': R(wave(2, 3)[1][::8], 3)}

# 7 ---------------------------------------------------------------- half a round in one half of the row: equation of motion for every electron
print('7  half a round on one side')
def half(N=40, T=240., n=4800, sg=1):
    """the right half of an open row goes from (t1 > t2) to (t1 < t2) through m > 0; Schroedinger equation; charge near the border at the end"""
    r = np.arange(N) >= N // 2; ra = np.repeat(r, 2); s2 = np.tile([1., -1.], N)
    def H(th): x = .8 * np.where(r, np.cos(th), 1.); o = .8 * np.where(np.arange(N) + 1 >= N // 2, np.cos(th), 1.); return row(-(1 + x / 2 * 1.), -(1 - o / 2 * 1.), sg * .8 * np.sin(th) * s2 * ra)
    w, u = np.linalg.eigh(H(0)); psi = u[:, :N].astype(complex); d = T / n; cur = [[0., 0.]]; x = np.arange(2 * N) + .5 - N; g = 1 / (1 + np.exp((abs(x) - 18) / 2.5))
    for i in range(n):
        th = PI * (lambda z: z * z * (3 - 2 * z))((i + .5) / n); w, u = np.linalg.eigh(H(th)) if i % 4 == 0 else (w, u); psi = u @ (np.exp(-1j * w * d)[:, None] * (u.T @ psi))
        if (i + 1) % 240 == 0: z = (i + 1) / n; cur.append([R(z * z * (3 - 2 * z), 4), R(-(((abs(psi)**2).sum(1) - .5) * g).sum(), 4)])
    return cur[-1][1], cur
(c, cu), (c2, cu2) = half(), half(sg=-1); ph = turns(lambda s: (.8 * C(PI * s), .8 * S(PI * s)), n=60)[2]; ph = (ph - ph[0]) / 2 / PI; print(f'   charge at the border {c:+.4f} e;  round in the other direction {c2:+.4f} e;  electrons that cross a wall of a closed ring in the same half round {ph[-1]:.4f}'); out['half'] = {'q': R([c, c2]), 'a': cu, 'b': cu2, 'ring': R(ph, 4)}
print(f'   gap 1 meV, round of 100 gap times: {1e12 / (100 * H_MEV_PS):.2e} rounds a second, current {E * 1e12 / (100 * H_MEV_PS):.2e} A')
print(f'{time.time() - t0:.0f} s')
if OUT: json.dump(out, open(OUT, 'w'), separators=(',', ':'))
