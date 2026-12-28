#!/usr/bin/env python3
"""Problem session 4 (Lectures 7 and 8): every answer once more, by a way that does not use the formula of the solution.
  check.py [OUT.json]     prints formula against numerics; with a file name it also writes what the pictures need"""
import json, sys, time
import numpy as np
from scipy.spatial import ConvexHull
OUT = sys.argv[1] if len(sys.argv) > 1 else None
rng = np.random.default_rng(4); out = {}; PI = np.pi; t0 = time.time()
H, HBAR, QE, ME = 6.62607015e-34, 1.054571817e-34, 1.602176634e-19, 9.1093837e-31
R = lambda x, n=4: [R(v, n) for v in x] if np.ndim(x) else round(float(x), n)

# 1 ---------------------------------------------------------------- how many pentagons close a ball
print('1  points that repel each other on a ball, and the cells round them')
def cells(N, steps=1500):
    """N points on a ball, pushed apart; number of neighbours of each point = number of corners of its cell"""
    p = rng.normal(size=(N, 3)); p /= np.linalg.norm(p, axis=1)[:, None]; h = .3 / N**.5
    for s in range(steps):
        d = p[:, None] - p[None]; r2 = (d**2).sum(-1) + np.eye(N); f = (d / r2[..., None]**1.5).sum(1); f -= (f * p).sum(1)[:, None] * p; m = np.linalg.norm(f, axis=1).max(); p += f / m * h * (1 - s / steps); p /= np.linalg.norm(p, axis=1)[:, None]
    tri = ConvexHull(p).simplices; return p, tri, np.bincount(tri.ravel(), minlength=N)
ball = []
for N in (32, 72, 132, 200, 300):
    p, tri, deg = cells(N); n = {k: int((deg == k).sum()) for k in range(4, 9)}; ball.append([N] + [n[k] for k in range(4, 9)]); s = sum((6 - k) * v for k, v in n.items()); assert s == 12 and sum(n.values()) == N
    print(f'   {N:3d} cells: 4 corners {n[4]}, 5 corners {n[5]}, 6 corners {n[6]}, 7 corners {n[7]}   sum of (6 - corners) = {s}')
p, tri, deg = cells(32, 3000); c = p[tri].mean(1); c /= np.linalg.norm(c, axis=1)[:, None]; fac = []                             # the football: corners = middles of the triangles, faces = cells
for i in range(32):
    k = [a for a in range(len(tri)) if i in tri[a]]; u = c[k[0]] - p[i] * (c[k[0]] @ p[i]); u /= np.linalg.norm(u); w = np.cross(p[i], u); fac.append(sorted(k, key=lambda a: np.arctan2(c[a] @ w, c[a] @ u)))
print(f'   the ball of 32 cells has {len(tri)} corners, {sum(map(len, fac)) // 2} edges, {sum(len(f) == 5 for f in fac)} pentagons'); out['ball'] = {'rows': ball, 'corner': R(c), 'face': fac}

# 2 ---------------------------------------------------------------- an ant measures the curvature of its ball
print('2  the ant'); R0 = 6371.
def ring(r, n=720, m=400):
    """length of the closed line through the ends of n straight walks of length r, each of m small steps that are pressed back on the ball"""
    a = 2 * PI * np.arange(n) / n; x = np.tile([0., 0., R0], (n, 1)); v = np.stack([np.cos(a), np.sin(a), 0 * a], 1); h = r / m
    for _ in range(m): x = x + v * h; x *= R0 / np.linalg.norm(x, axis=1)[:, None]; q = x / R0; v = v - (v * q).sum(1)[:, None] * q; v /= np.linalg.norm(v, axis=1)[:, None]
    return np.linalg.norm(x - np.roll(x, 1, 0), axis=1).sum() * (1 + (PI / n)**2 / 6)
ant = []
for r in (500, 1000, 2000, 4000, 6000, 8000, 10007.5):
    L = ring(r); K = 3 * (2 * PI * r - L) / PI / r**3; ant.append([r, R(L, 1), R(K * R0**2, 4)]); print(f'   radius {r:7.0f} km: circle {L:8.1f} km, on paper {2 * PI * r:8.1f}, missing {2 * PI * r - L:7.1f};  curvature that the ant finds x R^2 = {K * R0**2:.4f}   formula of the circle {2 * PI * R0 * np.sin(r / R0):8.1f}')
out['ant'] = ant

# 3 ---------------------------------------------------------------- a push forward, a slip sideways: only the Schroedinger equation in momentum space
print('3  the slip in one Bloch round'); s0 = np.eye(2); sx, sy, sz = np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1., -1.]).astype(complex); G = 96; ky = 2 * PI * np.arange(G) / G
def dv(x, y, dl): return np.stack([np.sin(x) + 0 * y, np.sin(y) + 0 * x, dl + np.cos(x) + np.cos(y)], -1)
def slip(dl, sg, T=400., n=16000):
    """mean shift sideways of a packet at each ky after the forward momentum went once round (sg = direction): change of i <psi| d/dky psi>"""
    d = dv(0 * ky, ky, dl); L = np.linalg.norm(d, axis=-1); m = d / L[:, None]; psi = np.stack([-(m[:, 0] - 1j * m[:, 1]), 1 + m[:, 2]], 1); bad = 1 + m[:, 2] < 1e-9; psi[bad] = [1, 0]; psi = psi / np.linalg.norm(psi, axis=1)[:, None]; p0 = psi.copy(); h = T / n; om = 2 * PI / T * sg
    for i in range(n): d = dv(0 * ky + om * (i + .5) * h, ky, dl); L = np.linalg.norm(d, axis=-1); c, s = np.cos(L * h), np.sin(L * h) / L; a, b = psi[:, 0], psi[:, 1]; psi = np.stack([c * a - 1j * s * (d[:, 2] * a + (d[:, 0] - 1j * d[:, 1]) * b), c * b - 1j * s * ((d[:, 0] + 1j * d[:, 1]) * a - d[:, 2] * b)], 1)
    f = lambda p: np.angle((p.conj() * np.roll(p, -1, 0)).sum(1)); q = -(f(psi) - f(p0)); return (q + PI) % (2 * PI) - PI, q                         # phase of neighbours: - i-derivative times dky
rows = []
for dl in (-1., 1., 3.):
    a, _ = slip(dl, 1); b, _ = slip(dl, -1); y = (a - b) / 2 / (2 * PI / G); y = (y + G / 2) % G - G / 2; rows.append([dl, R(y, 4)]); print(f'   delta = {dl:4.1f}: slip between {y.min():.3f} and {y.max():.3f} cells, mean {y.mean():.4f}   (sum over the band / dky)')
out['slip'] = {'ky': R(ky / PI, 4), 'rows': rows}
print(f'   round h/(eEa) for 1e3 V/m and 0.5 nm: {H / (QE * 1e3 * .5e-9):.2e} s, mean speed {.5e-9 / (H / (QE * 1e3 * .5e-9)):.3f} m/s')

# 4 ---------------------------------------------------------------- the ceiling of the gap: electrons in a magnetic field on a fine net, with and without a crystal
print('4  the ceiling'); rho = 1 / (.4e-9)**2; print(f'   one electron in (0.4 nm)^2: ceiling {2 * PI * HBAR**2 * rho / ME / QE:.2f} eV, over 26 meV: {2 * PI * HBAR**2 * rho / ME / QE / .026:.0f}')
def gap(V, L=36, ne=4, nf=4):
    """gap above ne electrons on a net of L x L places with nf flux quanta (hopping 1 = hbar^2/2 m d^2) and four wells of depth V, in units of the ceiling 2 pi hbar^2 rho / m = 4 pi ne / L^2"""
    ix = lambda x, y: (x % L) * L + y % L; M = np.zeros((L * L, L * L), complex); f = nf / L**2
    for x in range(L):
        for y in range(L):
            i = ix(x, y); M[i, i] = 4 - V * (np.cos(2 * PI * 2 * x / L) + np.cos(2 * PI * 2 * y / L)) / 2
            M[ix(x + 1, y), i] -= np.exp(-2j * PI * nf / L * y * (x == L - 1)); M[ix(x, y + 1), i] -= np.exp(2j * PI * f * x)
    A = M + M.conj().T - np.diag(np.diag(M)); w = np.linalg.eigvalsh(A); return [(w[n] - w[n - 1]) / (4 * PI * ne / L**2) for n in range(1, ne + 3)]
ce = []
for v in (0, .01, .02, .03, .04, .05, .06, .07, .08, .1, .12, .15):                                          # number C = electrons that the filled band gains when one flux quantum is added (Streda); -1 = too close to the closing
    g = gap(v)[3]; q = gap(v, nf=5); z = gap(v, nf=3); a, b = int(q[4] > q[3]), int(z[2] > z[3]); C = a if a == b else -1; ce.append([v, R(g, 3), C]); print(f'   depth {v:.2f}: gap / ceiling = {g:.3f}   number {C if C >= 0 else 'not clear'}'); assert C <= 0 or g < 1
out['ceil'] = ce

# 5 ---------------------------------------------------------------- a row with one atom more
print('5  the row with one more first atom'); M = 9; zer = []
for k in range(300):
    t = rng.uniform(.3, 1.7, 2 * M); Hm = np.diag(-t, 1); Hm = Hm + Hm.T; w, u = np.linalg.eigh(Hm); i = np.argmin(abs(w)); v = u[:, i]; a = v[::2]; pr = np.prod(t[::2] / t[1::2]); zer.append([abs(w[i]), abs(v[1::2]).max(), abs(abs(a[-1] / a[0]) / pr - 1)])
    if k < 2 or (k > 2 and len(out.get('odd', [])) < 2 and pr > 30): out.setdefault('odd', []).append({'t': R(t, 2), 'p': R(v**2, 4), 'w': R(w, 3), 'ratio': R(pr, 3)})
z = np.array(zer).max(0); print(f'   300 rows of 19 atoms with random bridges: largest |E| of the middle level {z[0]:.1e}, largest amplitude on a second atom {z[1]:.1e}, largest error of the product {z[2]:.1e}')
ex = np.array([.5, 1.] * M); Hm = np.diag(-ex, 1); w, u = np.linalg.eigh(Hm + Hm.T); i = np.argmin(abs(w)); out['odd'].insert(0, {'t': R(ex, 2), 'p': R(u[:, i]**2, 4), 'w': R(w, 3), 'ratio': R(np.prod(ex[::2] / ex[1::2]), 5)})
ex = np.array([1., .5] * M); Hm = np.diag(-ex, 1); w, u = np.linalg.eigh(Hm + Hm.T); i = np.argmin(abs(w)); out['odd'].insert(1, {'t': R(ex, 2), 'p': R(u[:, i]**2, 4), 'w': R(w, 3), 'ratio': R(np.prod(ex[::2] / ex[1::2]), 1)})

# 6 ---------------------------------------------------------------- a third bridge: levels at zero energy in open rows, against the map
print('6  a third bridge'); N = 160; wrong = 0; pts = []
for k in range(400):
    t2, t3 = rng.uniform(0, 3), rng.uniform(0, 2)
    if min(abs(t2 - 1 - t3), abs(t3 - 1) if t2 < 1 + t3 else 9) < .08: continue
    A = np.eye(N) + t2 * np.eye(N, k=1) + t3 * np.eye(N, k=2); s = np.linalg.svd(A, compute_uv=False); n0 = int((s < 1e-3).sum()); want = 1 if t2 > 1 + t3 else 2 if t3 > 1 else 0; wrong += n0 != want; pts.append([R(t2, 2), R(t3, 2), n0])
print(f'   {len(pts)} open rows of {N} cells: pairs of end states differ from the map in {wrong}'); out['map'] = pts
def walk(t, T=60., N=121):
    """mean chiral displacement of one electron that starts on a first atom in the middle, averaged over the time"""
    A = t[0] * np.eye(N) + t[1] * np.eye(N, k=1) + t[2] * np.eye(N, k=2); Z = np.zeros((N, N)); w, u = np.linalg.eigh(np.block([[Z, A.T], [A, Z]])); m = np.arange(N) - N // 2; c = u[N // 2]; r = []
    for s in np.linspace(5, T / 2, 200): q = u @ (np.exp(-1j * w * s) * c); P = abs(q)**2; r.append(2 * ((P[:N] - P[N:]) * m).sum())
    return np.mean(r)
print(f'   counter for the bridges 0.5, 0.5, 2: {walk((.5, .5, 2.), 40):.2f}')

# 7 ---------------------------------------------------------------- round the closing point: phase from places on a ring, no momentum
print('7  phase along a way'); N = 60
def phase(t1, t2, m):
    """phase of the filled lower half of a ring of N cells: ln det of <i| exp(2 pi i cell / N) |j>"""
    Hm = np.zeros((2 * N, 2 * N)); i = np.arange(N); Hm[2 * i, 2 * i] = m; Hm[2 * i + 1, 2 * i + 1] = -m; Hm[2 * i, 2 * i + 1] = Hm[2 * i + 1, 2 * i] = -t1; j = (2 * i + 2) % (2 * N); Hm[2 * i + 1, j] = Hm[j, 2 * i + 1] = -t2
    w, u = np.linalg.eigh(Hm); o = u[:, :N]; return np.angle(np.linalg.det(o.T @ (np.exp(2j * PI * np.repeat(i, 2) / N)[:, None] * o))), w[N] - w[N - 1]
s0 = phase(0, 1, 50.)[0]; cur = []
for m in (0, .25, .5, 1, 1.5, 2, 3, 4): a = (phase(0, 1, m)[0] - s0) % (2 * PI); f = PI * (1 - m / np.sqrt(1 + m * m)); a = 2 * PI - a if abs(2 * PI - a - f) < abs(a - f) else a; cur.append([m, R(a / PI)]); print(f'   difference {m:4.2f}: phase {a / PI:.4f} pi   formula {f / PI:.4f} pi')
th = np.linspace(0, 2 * PI, 97); q = [phase(1 + np.cos(t) / 2, 1 - np.cos(t) / 2, np.sin(t)) for t in th]; ph = np.unwrap([v[0] for v in q]); ph -= ph[0]; print(f'   once round the closing point: phase changes by {ph[-1] / 2 / PI:.4f} turns, smallest gap {min(v[1] for v in q):.2f}'); out['hole'] = {'cur': cur, 'th': R(th / PI), 'ph': R(np.abs(ph) / PI), 'gap': R([v[1] for v in q], 3)}
q = [phase(1.9 + .3 * np.cos(t), .5 - .3 * np.cos(t), .6 * np.sin(t)) for t in th]; p2 = np.unwrap([v[0] for v in q]); out['hole']['ph2'] = R((p2 - p2[0]) / PI); print(f'   a round that does not contain it: {(p2[-1] - p2[0]) / 2 / PI:.4f} turns')
print(f'{time.time() - t0:.0f} s')
if OUT: json.dump(out, open(OUT, 'w'), separators=(',', ':'))
