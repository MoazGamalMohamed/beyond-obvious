"""check.py [OUT.json] : every answer of problem session 16 (Lectures 31 and 32), computed once more by a way that does not use the formula of the solution.
1 moire    two sheets of points laid on each other: distance between the places where they agree, for several angles
2 lines    two bands with a doubled cell in a growing magnetic field: number of levels below the gap
3 ring     electrons that walk along the edge from contact to contact: voltage between two contacts far from the current
4 pacific  a hill of water on the equator followed in time: speed and height profile of the pulse that goes east
5 planets  waves in a band of water with a given rotation: branches that cross the gap, and their direction
6 magnon   all energies of a finite honeycomb magnet: smallest distance between its two halves
7 loops    a row in which every hop goes to the right: states at the right wall"""
import json, sys, time
import numpy as np
from scipy.spatial import cKDTree
OUT, t0 = {}, time.time(); rng = np.random.default_rng(16)
def say(n, *a): print(n, *[x if isinstance(x, str) else np.array(x).round(4).tolist() if np.ndim(x) else float('%.4g' % x) for x in a], '| %.0f s' % (time.time() - t0), flush=True)

# 1 ---- moire: triangular lattices with constants a and 1.018 a; centres = places where an atom of one sheet lies on an atom of the other
A0, DEL = .246, .018
def sheet(a, deg, R): n = int(R / a * 1.3) + 2; i, j = np.meshgrid(np.arange(-n, n + 1), np.arange(-n, n + 1)); t = np.radians(deg); x, y = a * (i + j / 2), a * 3 ** .5 / 2 * j; P = np.c_[(np.cos(t) * x - np.sin(t) * y).ravel(), (np.sin(t) * x + np.cos(t) * y).ravel()]; return P[(P ** 2).sum(1) < R * R]
def period(deg, R=32.):
    P, Q = sheet(A0, 0, R), sheet(A0 * (1 + DEL), deg, R + 1); d = cKDTree(Q).query(P)[0]; w = np.exp(-(d / .03) ** 2); near = np.where(d < .035)[0]; C = []; left = set(near.tolist()); T = cKDTree(P)
    while left:
        i = min(left, key=lambda k: d[k]); g = [j for j in T.query_ball_point(P[i], 3.)]; left -= set(g); C.append((P[g] * w[g][:, None]).sum(0) / w[g].sum())
    C = np.array(C); k = np.argmin((C ** 2).sum(1)); r = np.sort(np.hypot(*(C - C[k]).T))[1:7]; return float(np.mean(r))
form = lambda deg: (1 + DEL) * A0 / np.sqrt(2 * (1 + DEL) * (1 - np.cos(np.radians(deg))) + DEL ** 2)
deg = [0., .4, .7, 1., 1.5, 2., 3.]; per = [period(x) for x in deg]; say('1 distance between places of agreement, nm', per, 'formula', [form(x) for x in deg]); assert all(abs(p / form(x) - 1) < .02 for p, x in zip(per, deg)); OUT['moire'] = dict(deg=deg, a=per)

# 2 ---- lines: two orbitals on a torus of 12 x 12 cells with F flux quanta in all, a potential that differs from column to column
sx, sy, sz = np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])
def below(F, m, V, L=12):
    H = np.zeros((2 * L * L,) * 2, complex); at = lambda x, y: 2 * ((x % L) * L + y % L); f = F / (L * L)
    for x in range(L):
        for y in range(L):
            i = at(x, y); H[i:i + 2, i:i + 2] = m * sz + np.diag(V) * (-1) ** x; px = np.exp(-2j * np.pi * f * L * y) if x == L - 1 else 1; j = at(x + 1, y); T = px * (sz - 1j * sx) / 2; H[j:j + 2, i:i + 2] += T; H[i:i + 2, j:j + 2] += T.conj().T
            j = at(x, y + 1); T = np.exp(2j * np.pi * f * x) * (sz - 1j * sy) / 2; H[j:j + 2, i:i + 2] += T; H[i:i + 2, j:j + 2] += T.conj().T
    return np.linalg.eigvalsh(H)
def follow(m, V, last):                                                                        # the widest gap within three levels of the last one
    R = []
    for F in range(9): e = below(F, m, V); g = np.diff(e); lo = last - 3; last = lo + int(np.argmax(g[lo - 1:last + 3])); R.append(last)
    return R
OUT['lines'] = {}
for k, m, V, slope in (('crystal', -1., (0, -2.8), 1), ('charge', -1.8, (2., 2.), 0)): R = follow(m, V, 72); OUT['lines'][k] = R; say('2', k, 'levels below the gap for 0 ... 8 flux quanta', R, 'slope', (R[-1] - R[0]) / 8, 'start', R[0] / 144); assert R == [72 + slope * F for F in range(9)]

# 3 ---- ring: contacts 1 2 3 4 on a circle, every electron leaves a contact to the left or to the right with equal chance; in at 1, out at 2
N = 200000; pos = np.zeros(N, int); hit = np.zeros(4); hit[0] = N
while len(pos): pos = (pos + rng.choice([-1, 1], len(pos))) % 4; pos = pos[pos != 1]; hit += np.bincount(pos, minlength=4)
v = hit / N / 2; say('3 voltages at 1 2 3 4 for one unit of current', v, 'between 4 and 3', v[3] - v[2], 'ohm for g = 3/2', (v[3] - v[2]) * 25812.807 / 1.5); assert abs(v[3] - v[2] - .25) < .01; OUT['ring'] = v.tolist()

# 4 ---- pacific: shallow water on a rotating sphere near the equator, units: length (c/beta)^1/2, time (c beta)^-1/2; spectral in x, differences in y
c, OM, RE = 2.4, 2 * np.pi / 86164.1, 6.371e6; beta = 2 * OM / RE; L0, T0 = (c / beta) ** .5, (c * beta) ** -.5
nx, ny = 288, 145; X = np.linspace(-14, 34, nx, endpoint=False); Y = np.linspace(-6, 6, ny); dy = Y[1] - Y[0]; kx = 2 * np.pi * np.fft.fftfreq(nx, X[1] - X[0]); YY = Y[None]
dx_ = lambda a: np.fft.ifft(1j * kx[:, None] * np.fft.fft(a, axis=0), axis=0).real
def dy_(a): r = np.zeros_like(a); r[:, 1:-1] = (a[:, 2:] - a[:, :-2]) / 2 / dy; r[:, 0], r[:, -1] = (a[:, 1] - a[:, 0]) / dy, (a[:, -1] - a[:, -2]) / dy; return r
def rate(s): u, v, h = s; r = np.array([-dx_(h) + YY * v, -dy_(h) - YY * u, -dx_(u) - dy_(v)]); r[1][:, [0, -1]] = 0; return r
h = np.exp(-(X[:, None] / 1.5) ** 2 / 2 - YY ** 2 / 2); s = np.array([0 * h, 0 * h, h]); dt, snap, t, track = .02, [], 0., []
for i in range(1601):
    if i % 310 == 0: snap.append(s[2].copy())
    if i % 50 == 0 and i >= 500: e = s[2][:, ny // 2] * (X > .55 * t); j = int(np.argmax(e)); p = np.polyfit(X[j - 2:j + 3], e[j - 2:j + 3], 2); track.append([t, -p[1] / 2 / p[0]])
    a = rate(s); b = rate(s + dt / 2 * a); d = rate(s + dt / 2 * b); g = rate(s + dt * d); s = s + dt / 6 * (a + 2 * b + 2 * d + g); t += dt
tr = np.array(track); sp = np.polyfit(tr[:, 0], tr[:, 1], 1)[0]; j = int(np.argmin(abs(X - tr[-1, 1]))); q = s[2][j] / s[2][j].max(); there = np.interp(1e7 / L0, tr[:, 1], tr[:, 0]) * T0 / 86400; hw = np.interp(-.5, -q[ny // 2:], Y[ny // 2:])
say('4 L0 km', L0 / 1e3, 'speed over c', sp, 'half height at km', hw * L0 / 1e3, 'days until the crest has gone 10^4 km', there); assert abs(there - 48.2) < 1.5; assert abs(sp - 1) < .02 and abs(hw - (2 * np.log(2)) ** .5) < .05; m = np.max(np.abs(snap[0])); OUT['pacific'] = dict(L0=L0 / 1e3, speed=sp, half=hw * L0 / 1e3, days=there, t=[.02 * 310 * i for i in range(6)], x=X[::4].round(3).tolist(), y=Y[::6].round(3).tolist(), h=[(100 * a[::4, ::6] / m).round().astype(int).tolist() for a in snap])

# 5 ---- planets: branches through the gap for f = y, -y, |y| ; states near the outer walls are not counted
def levels(f, k, L=8., n=90):
    y = np.linspace(-L, L, n); d = y[1] - y[0]; m = (y[1:] + y[:-1]) / 2; F = f(m); i = np.arange(n - 1); H = np.zeros((3 * n - 1,) * 2); H[np.arange(n), n + np.arange(n)] = k
    for s, q in ((0, -1), (1, 1)): H[2 * n + i, i + s] = -F / 2; H[2 * n + i, n + i + s] = -q / d
    e, w = np.linalg.eigh(H + H.T); p = w[:n] ** 2 + w[n:2 * n] ** 2; return e, p[abs(y) < L / 2].sum(0) + (w[2 * n:][abs(m) < L / 2] ** 2).sum(0)
def count(f, mid=.8, pic=False):
    K = np.linspace(-4, 4, 41); E = [levels(f, k) for k in K]; up = down = 0
    for (a, na), (b, nb) in zip(E[:-1], E[1:]): here = na + nb > 1; up += int(((a < mid) & (b >= mid) & here).sum()); down += int(((a >= mid) & (b < mid) & here).sum())
    return up, down, [[round(float(k), 2), [round(float(x), 2) for x, p in zip(e, n) if p > .6 and -.01 < x < 3.6]] for k, (e, n) in zip(K, E)]
OUT['planets'] = {}
for k, f, want in (('earth', lambda y: y, (2, 0)), ('back', lambda y: -y, (0, 2)), ('even', abs, (0, 0))): r = count(f); say('5', k, 'branches to the east and to the west', r[:2]); assert r[:2] == want; OUT['planets'][k] = dict(n=r[:2], e=r[2])

# 6 ---- magnon: honeycomb magnet with 18 x 18 cells on a torus, exchange J (JS = 2 meV), second-neighbour coupling D that prefers a turn
def honey(DJ, L=18, JS=2.):
    H = np.zeros((2 * L * L,) * 2, complex); at = lambda i, j, s: 2 * ((i % L) * L + j % L) + s
    for i in range(L):
        for j in range(L):
            a, b = at(i, j, 0), at(i, j, 1); H[a, a] = H[b, b] = 3 * JS
            for p, q in ((0, 0), (-1, 0), (0, -1)): H[a, at(i + p, j + q, 1)] -= JS; H[at(i + p, j + q, 1), a] -= JS
            for p, q in ((1, 0), (-1, 1), (0, -1)):
                for s, z in ((0, 1), (1, -1)): r, o = at(i + p, j + q, s), at(i, j, s); H[r, o] += 1j * z * DJ * JS; H[o, r] -= 1j * z * DJ * JS
    e = np.linalg.eigvalsh(H); return float(e[L * L] - e[L * L - 1]), float(e[0])
ds = [0, .025, .05, .075, .1]; r = [honey(d) for d in ds]; say('6 gap in meV', [x[0] for x in r], 'formula', [6 * 3 ** .5 * d * 2 for d in ds], 'lowest energy', [x[1] for x in r], 'kelvin at the last', r[-1][0] / .08617); assert all(abs(x[0] - 12 * 3 ** .5 * d) < 1e-6 for x, d in zip(r, ds)); OUT['magnon'] = dict(d=ds, gap=[x[0] for x in r], kelvin=r[-1][0] / .08617)

# 7 ---- loops: 60 places, hops of one step (1/2) and of two steps (1), all to the right; states that solve (H - E) psi = 0 up to a tiny rest
n = 60; H = .5 * np.eye(n, k=-1) + np.eye(n, k=-2); OUT['loops'] = {}
for E in (0., 1.2, 1.7):
    U, S, V = np.linalg.svd(H - E * np.eye(n)); z = int((S < 1e-3).sum()); w = (abs(V[n - z:]) ** 2).sum(0) if z else np.zeros(n); side = float(w[n - 15:].sum() / max(z, 1)); k = np.linspace(0, 2 * np.pi, 4001); g = .5 * np.exp(-1j * k) + np.exp(-2j * k) - E; W = float(np.diff(np.unwrap(np.angle(g)))[:].sum() / 2 / np.pi)
    say('7 energy', E, 'states', str(z), 'share in the last quarter', side, 'turns of the curve', W, 'smallest values', S[-3:]); OUT['loops'][str(E)] = dict(n=z, side=side, turns=round(W), w=[round(float(x), 4) for x in w[-24:]])
assert [OUT['loops'][k]['n'] for k in ('0.0', '1.2', '1.7')] == [2, 1, 0]
if len(sys.argv) > 1: json.dump(OUT, open(sys.argv[1], 'w'), default=float)
print('all checks passed in %.0f s' % (time.time() - t0))
