#!/usr/bin/env python3
"""Problem session 2 (Lectures 3 and 4): every answer once more, by a way that does not use the formula of the solution.
  check.py [OUT.json]     prints formula against numerics; with a file name it also writes what the pictures need
Problem 3 borrows the equation of motion of the moments from L03/sim/move.py (Landau, Lifshitz and Gilbert)."""
import json, os, sys, time
import numpy as np
from scipy.optimize import brentq, minimize
from scipy.special import ellipe, ellipk
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', '..', 'L03', 'sim'))
OUT = sys.argv[1] if len(sys.argv) > 1 else None; sys.argv = sys.argv[:1]
import move                                                                     # noqa: E402  (needs an empty argument list)
rng = np.random.default_rng(2); out = {}; PI = np.pi; t0 = time.time()


def area(a, b, c):
    """area with sign of the triangle a, b, c on the ball of radius one (last axis = components)"""
    dot = lambda u, v: (u * v).sum(-1)
    return 2 * np.arctan2(dot(a, np.cross(b, c)), 1 + dot(a, b) + dot(b, c) + dot(c, a))


def cover(m):
    """how many times a sheet m[y, x] covers the ball"""
    a, b, c, d = m[:-1, :-1], m[:-1, 1:], m[1:, 1:], m[1:, :-1]; return float((area(a, b, c) + area(a, c, d)).sum() / (4 * PI))


print('1  number of coverings from the moments alone (areas of triangles on the ball)')
x = np.linspace(-1.5, 1.5, 241); X, Y = np.meshgrid(x, x); r, ph = np.hypot(X, Y), np.arctan2(Y, X)
def shape(n, end):                                                              # core down; end = tilt of the far moments from the vertical: 0 up, pi/2 in the plane
    be = PI + (end - PI) * np.clip(r / 1.4, 0, 1); return np.stack([np.sin(be) * np.cos(n * ph), np.sin(be) * np.sin(n * ph), np.cos(be)], -1)
def turn():
    q = rng.normal(size=4); w, a, b, c = q / np.linalg.norm(q); return np.array([[1 - 2 * (b * b + c * c), 2 * (a * b - w * c), 2 * (a * c + w * b)], [2 * (a * b + w * c), 1 - 2 * (a * a + c * c), 2 * (b * c - w * a)], [2 * (a * c - w * b), 2 * (b * c + w * a), 1 - 2 * (a * a + b * b)]])
cnt = []
for name, n, end, Q in [('skyrmion', 1, 0, -1), ('two turns', 2, 0, -2), ('antiskyrmion', -1, 0, 1), ('meron', 1, PI / 2, -.5)]:
    m = shape(n, end); q = cover(m); q2 = max(abs(cover(m @ turn().T) - q) for _ in range(5)); cnt.append(round(q, 4)); print(f'   {name:13s} {q:+.6f}   by eye {Q:+.1f}   all moments turned together: changes by {q2:.0e}   all reversed: {cover(-m):+.4f}')
out['cover'] = cnt

print('2  size and energy of one skyrmion, the whole shape free (length J/D, energy J, field B_D = D^2/(J M))')
n = 900; edge = np.linspace(0, 1, n + 1) ** 1.6 * 34; rm = (edge[1:] + edge[:-1]) / 2; dr = np.diff(edge)
def parts(be, b):                                                               # energy of the shape be(r), straight between the points; exchange, screw, field and the derivative with respect to be
    bm = (be[1:] + be[:-1]) / 2; s = np.diff(be) / dr; w = 2 * PI * rm * dr; sn, cs = np.sin(bm), np.cos(bm)
    ex, ed, eb = w * .5 * (s * s + sn * sn / rm**2), w * (s + sn * cs / rm), w * b * (1 - cs)
    gb = w * (sn * cs / rm**2 + (cs * cs - sn * sn) / rm + b * sn) / 2; gs = w * (s + 1) / dr; g = np.zeros(n + 1); g[:-1] += gb - gs; g[1:] += gb + gs; return ex.sum(), ed.sum(), eb.sum(), g
be = PI * np.exp(-edge / 1.6); be[0], be[-1] = PI, 0.; rows = []; shapes = {}
def relax(be, b):
    def f(v): u = np.concatenate([[PI], v, [0.]]); a, c, d, g = parts(u, b); return a + c + d, g[1:-1]
    s = minimize(f, be[1:-1], jac=True, method='L-BFGS-B', options=dict(maxiter=60000, maxfun=80000, maxcor=60, ftol=1e-15, gtol=1e-9)); return np.concatenate([[PI], s.x, [0.]])
for b in (1.4, 1.2, 1.1, 1., .9, .85, .8, .75, .7, .65):
    be = relax(be, b); a, c, d, _ = parts(be, b); R = float(np.interp(0, np.cos(be), edge)); rows.append([b, round(R, 4), round(a + c + d, 4), round(c, 4), round(d, 4)]); shapes[str(b)] = [round(float(np.interp(q, edge, be)), 3) for q in np.linspace(0, 8, 65)]
    print(f'   B/B_D = {b:4.2f}: radius {R:.3f}  energy {a + c + d:+.4f}   E_D {c:+.3f}   E_D + 2 E_b = {c + 2 * d:+.4f}')
E = np.array([[q[0], q[2]] for q in rows])[::-1]; bc = float(brentq(lambda v: np.interp(v, E[:, 0], E[:, 1]), .7, .9)); k = np.polyfit(E[1:6, 0], E[1:6, 1], 3); bc = float(brentq(lambda v: np.polyval(k, v), .72, .9)); print(f'   the energy is zero at B/B_D = {bc:.4f}   (Lecture 3, from the differential equation: 0.801)')
out['size'] = {'rows': rows, 'bc': round(bc, 4), 'shape': shapes}

print('3  emergent field and direction of the motion')
h, e, kB = 6.62607015e-34, 1.602176634e-19, 1.380649e-23
for d in (90e-9, 3e-9, 2.8e-9): print(f'   distance {d * 1e9:4.1f} nm: cell {3**.5 / 2 * d * d * 1e18:.3g} nm^2, h/e = {h / e * 1e18:.0f} T nm^2, field {h / e / (3**.5 / 2 * d * d):.3g} T')
print(f'   problem: angle {np.degrees(np.arctan(1 / (.02 * 1.2))):.1f} degrees, tan = {1 / (.02 * 1.2):.1f}; 45 degrees at alpha = {1 / 1.2:.2f}')
pit, N = 36, 84; D = np.tan(2 * PI / pit); K = 2 * (PI * D / 4 / .82) ** 2; p = np.array([1., 0., 0.]); m = move.one(N, .16 * pit)[None]; move.run(m, D, K, 0., 1., 0., p, .1, 12000)
Q, _, Fx, Fy = move.numbers(m[0], p); d4 = lambda a: (8 * (np.roll(m[0], -1, a) - np.roll(m[0], 1, a)) - np.roll(m[0], -2, a) + np.roll(m[0], 2, a)) / 12; G = float((d4(0)**2).sum() + (d4(1)**2).sum()) / 2; ang = []; print(f'   skyrmion on the lattice: Q = {Q:.4f}, G/4pi = {G / 4 / PI:.3f}')
for al in (.05, .1, .2, .35, .6, .9, 1.3):
    s = .0006 if al < .3 else .0009; T = 1500; t, F = move.trip(m, D, K, 0., al, s, p, T, 24); k = 8; v = np.polyfit(t[k:, 0], t[k:, 1:], 1)[0]; f = np.array([Fx, Fy]); a = np.degrees(np.arctan2(f[0] * v[1] - f[1] * v[0], f @ v)); th = np.degrees(np.arctan2(-4 * PI * Q, al * G)); ang.append([al, round(float(a), 2)]); print(f'   alpha = {al:4.2f}: angle between velocity and force {a:6.2f}   from the balance of forces {th:6.2f}', flush=True)
    if al == .1: out['trip'] = [[round(float(u), 2) for u in q[1:]] for q in t]; out['push'] = [round(float(Fx), 3), round(float(Fy), 3)]
out['angle'] = {'G': round(G / 4 / PI, 4), 'rows': ang}

print('4  screw in a field: a row of moments, period and energy found by going downhill, against the pendulum')
P0 = 120; Ds = np.tan(2 * PI / P0); bD = Ds * Ds                                # pitch without field: 120 sites; field in units of D^2/J
def row(L, bd, guess=None):                                                     # one full turn on L sites; the first moment is held opposite to the field (half a turn), the last one is a full turn later
    b = bd * bD
    def f(v):
        u = np.concatenate([[PI], v, [3 * PI]]); d = np.diff(u); g = np.zeros(L + 1); a = np.sin(d) - Ds * np.cos(d); g[1:] += a; g[:-1] -= a; g[1:-1] += b * np.sin(u[1:-1]); return (1 - np.cos(d) - Ds * np.sin(d)).sum() + b * (1 - np.cos(u[:-1])).sum(), g[1:-1]
    u0 = PI + 2 * PI * np.arange(1, L) / L if guess is None else np.interp(np.arange(1, L) / L, np.linspace(0, 1, len(guess)), guess); s = minimize(f, u0, jac=True, method='L-BFGS-B', options=dict(maxiter=20000, maxfun=30000, maxcor=40, ftol=1e-15, gtol=1e-9)); return s.fun / L, np.concatenate([[PI], s.x, [3 * PI]])
def pend(bd): k = brentq(lambda k: k / ellipe(k * k) - 4 * bd**.5 / PI, 1e-9, 1 - 1e-14); return 4 * ellipk(k * k) * ellipe(k * k) / PI**2          # period over the period without field
per = []; prof = {}; L = P0; g = None
for bd in (0., .1, .2, .3, .4, .5, .55, .58, .6, .61):
    best = row(L, bd, g); step = max(1, L // 12)
    while step:
        for q in (L + step, L - step):
            c = row(q, bd, best[1])
            if c[0] < best[0] - 1e-14: best, L = c, q; break
        else: step //= 2
    e3 = [row(q, bd, best[1])[0] for q in (L - 1, L + 1)]; fin = L + .5 * (e3[0] - e3[1]) / (e3[0] + e3[1] - 2 * best[0]); g = best[1]; per.append([bd, round(fin / P0, 4)]); prof[str(bd)] = [round(float(v), 3) for v in np.interp(np.linspace(0, L, 121), np.arange(L + 1), g)]; print(f'   B/B_D = {bd:4.2f}: period {fin / P0:.4f}   pendulum {pend(bd) if bd else 1:.4f}', flush=True)
print(f'   the period has no limit at pi^2/16 = {PI**2 / 16:.4f}'); one = lambda bd: row(1000, bd)[0] * 1000; bz = brentq(one, .55, .7, xtol=1e-4); print(f'   energy of a single turn in a row of 1000 is zero at B/B_D = {bz:.4f}'); out['screw'] = {'rows': per, 'prof': prof, 'zero': round(float(bz), 4), 'line': [[round(float(v), 4), round(float(pend(v)), 4)] for v in np.concatenate([np.linspace(.005, .55, 40), PI**2 / 16 - np.geomspace(.06, 2e-4, 30)])]}

print('5  matrix [[5, 3], [3, -3]]')
H = np.array([[5., 3.], [3., -3.]]); w, U = np.linalg.eigh(H); print('   levels', np.round(w, 6), '  chance to find the lower state up', round(float(U[0, 0]**2), 6), '  amplitudes', np.round(U[:, 0], 4)); paths = []
def bloch(s): return np.array([2 * (s[0].conj() * s[1]).real, 2 * (s[0].conj() * s[1]).imag, abs(s[0])**2 - abs(s[1])**2])
for i in range(9):                                                              # downhill on the ball: s -> s - step (H - <H>) s
    s = rng.normal(size=2) + 1j * rng.normal(size=2); s /= np.linalg.norm(s); tr = []
    for j in range(161):
        if j % 4 == 0: tr.append([round(float(v), 3) for v in bloch(s)])
        s = s - .02 * (H @ s - (s.conj() @ H @ s).real * s); s /= np.linalg.norm(s)
    paths.append(tr)
print('   ends of nine ways downhill:', np.round(np.array([q[-1] for q in paths]).mean(0), 3), ' spread', np.array([q[-1] for q in paths]).std(0).max().round(4), '  -d/|d| = (-0.6, 0, -0.8)'); out['down'] = paths
a = np.array([1, 0], complex); c = np.array([np.cos(PI / 3), np.sin(PI / 3)], complex); print('   two states 60 degrees apart: chance', round(abs(a @ c)**2, 4), '  angle on the ball', round(float(np.degrees(np.arccos(bloch(a) @ bloch(c)))), 2))

print('6  neutron in a field'); gn = 1.83247171e8; v0, Lm = 2174., .02
print(f'   turns per second in one gauss {gn * 1e-4 / 2 / PI:.0f}; time {Lm / v0 * 1e6:.2f} microseconds; field for two turns {4 * PI * v0 / gn / Lm * 1e4:.1f} G'); sg = .02; M = 200000; v = v0 * (1 + sg * rng.normal(size=M)); con = []
def count(B):                                                                   # each neutron: a wave that is split, one half precesses (Schroedinger equation of a spin along x in a field along z), counted if a random number says so
    al = gn * B * Lm / v; am = .5 * (np.array([1, 1]) / 2**.5 + np.stack([np.exp(-.5j * al), np.exp(.5j * al)], 1) / 2**.5); return float((rng.random(M) < (abs(am)**2).sum(1)).mean())
B2 = 4 * PI * v0 / gn / Lm                                                     # the counter needs two turns of the spin for one period
for k in (1, 2, 4, 6, 8, 10, 14, 20):                                              # k periods = 2k turns
    f = np.array([count(B2 * (k + q)) for q in np.linspace(-.5, .5, 13)]); q = np.linspace(-.5, .5, 13); A = np.stack([np.ones(13), np.cos(2 * PI * q), np.sin(2 * PI * q)], 1); c = np.linalg.lstsq(A, f, rcond=None)[0]; V = np.hypot(c[1], c[2]) / c[0]; con.append([2 * k, round(float(V), 4)]); print(f'   after {2 * k:2d} turns: contrast {V:.3f}   exp(-(pi N s)^2 / 2) = {np.exp(-(PI * 2 * k * sg)**2 / 2):.3f}')
out['neutron'] = {'s': sg, 'con': con, 'curve': [[round(float(b), 3), round(count(B2 * b), 4)] for b in np.linspace(0, 20, 401)]}

print('7  the point with zeta^2')
def ball(c0, R, cc, n=60):                                                      # coverings of the ball of directions by d on a sphere of radius R round c0
    th, f = np.meshgrid(np.linspace(1e-6, PI - 1e-6, n), np.linspace(0, 2 * PI, 2 * n + 1), indexing='ij'); q = np.stack([np.sin(th) * np.cos(f), np.sin(th) * np.sin(f), np.cos(th)], -1) * R + np.array(c0); z = (q[..., 0] + 1j * q[..., 1])**2 + cc; d = np.stack([z.real, z.imag, q[..., 2]], -1); return -cover(d / np.linalg.norm(d, axis=-1, keepdims=True))
sgn = round(-1 * cover(np.stack([np.stack([np.sin(a) * np.cos(b), np.sin(a) * np.sin(b), np.cos(a)], -1) for a, b in [np.meshgrid(np.linspace(1e-6, PI - 1e-6, 60), np.linspace(0, 2 * PI, 121), indexing='ij')]][0])), 6); print('   hedgehog d = (x, y, z):', sgn)
pts = []
for cc in (0, -.25, -.25 * np.exp(1j), .5j, -1.):
    root = np.sqrt(-cc + 0j); a = [ball((s * root.real, s * root.imag, 0), .35 * abs(root), cc) * sgn for s in (1, -1)] if cc else [None, None]; big = ball((0, 0, 0), 2., cc) * sgn; pts.append([round(complex(cc).real, 4), round(complex(cc).imag, 4), *(None if q is None else round(q, 3) for q in a), round(big, 3)]); print(f'   c = {complex(cc):.2f}: round each point {["%.4f" % q if q is not None else "-" for q in a]}   round both {big:.4f}')
out['double'] = pts; print(f'{time.time() - t0:.0f} s')
if OUT: json.dump(out, open(OUT, 'w'), separators=(',', ':'))
