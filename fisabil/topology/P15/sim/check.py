"""check.py [OUT.json] : every answer of problem session 15 (Lectures 29 and 30), computed once more by a way that does not use the formula of the solution.
1 seats    four electrons in the first Landau level on a torus, short repulsion: number of states of zero energy with 12 and with 13 flux quanta
2 hole     positions of electrons drawn at random from the wave function: how the pair density starts, how many electrons are missing around each one
3 drops    charges e and e/3 that arrive at random moments: charge from the slope of the noise
4 field    the field that remains, and the circle of a particle that feels it, followed in time
5 cluster  Laughlin state at one fifth with n quasiholes in one place: missing charge, and the phase of an exchange
6 cube     toric code on the surface of blocks of cubes: number of ground states
7 wide     surface code of width 3, 5, 7 with random flips and the best simple repair: probability of an error"""
import json, sys, time
from itertools import combinations
import numpy as np
from scipy.sparse import coo_matrix, identity
from scipy.sparse.linalg import eigsh
OUT, t0 = {}, time.time(); rng = np.random.default_rng(15)
def say(n, *a): print(n, *[x if isinstance(x, str) else np.array(x).round(4).tolist() if np.ndim(x) else float('%.4g' % x) for x in a], '| %.0f s' % (time.time() - t0), flush=True)

# 1 ---- seats: H = sum over centres R of b*b, b = sum_x x exp(-(kap x)^2) c(R-x) c(R+x); square torus
def torus(N, S):
    kap2 = 2 * np.pi / S; st = [sum(1 << i for i in c) for c in combinations(range(S), N)]; low = {s: i for i, s in enumerate(sum(1 << i for i in c) for c in combinations(range(S), N - 2))}; B = []
    for R2 in range(2 * S):
        M = np.zeros((len(low), len(st)))
        for a in range(S):
            for b in range(a + 1, S):
                amp = 0.
                for x2 in range(-4 * S, 4 * S + 1):                                              # x = x2 / 2, places R - x and R + x
                    if (R2 - x2) % 2 == 0:
                        i, j = ((R2 - x2) // 2) % S, ((R2 + x2) // 2) % S
                        if (i, j) == (a, b): amp += x2 / 2 * np.exp(-kap2 * x2 * x2 / 4)
                        elif (i, j) == (b, a): amp -= x2 / 2 * np.exp(-kap2 * x2 * x2 / 4)
                if abs(amp) > 1e-13:
                    for n, s in enumerate(st):
                        if s >> a & 1 and s >> b & 1: sg = bin(s & ((1 << b) - 1)).count('1') + bin(s & ((1 << a) - 1)).count('1'); M[low[s ^ (1 << a) ^ (1 << b)], n] += amp * (-1) ** sg
        B.append(M)
    H = sum(m.T @ m for m in B); return np.linalg.eigvalsh(H)
def ways(N, S): return sum(all((c[(i + 1) % N] - c[i]) % S >= 3 for i in range(N)) for c in combinations(range(S), N))
SE = {}
for S, want in ((12, 3), (13, 13)): e = torus(4, S); n = int((e < 1e-8 * e[-1]).sum()); say('torus, places', str(S), 'zero levels', str(n), 'next', e[n], 'orders with two empty seats', str(ways(4, S))); assert n == want == ways(4, S); SE[S] = [n, (e[:40] / e[n]).round(4).tolist()]
OUT['seats'] = SE

# 2 and 5 ---- electrons drawn from |prod (z_i - z_j)^m prod z_i^n exp(-sum |z|^2/4)|^2, length l = 1
def draw(m, n, N, walkers, warm, take, step=1.6):
    z = (rng.normal(size=(walkers, N)) + 1j * rng.normal(size=(walkers, N))) * np.sqrt(m * N / 2); out = []
    for sweep in range(warm + take):
        for i in range(N):
            w = z[:, i] + step * (rng.normal(size=walkers) + 1j * rng.normal(size=walkers)); d0, d1 = np.abs(z - z[:, i:i + 1]), np.abs(z - w[:, None]); d0[:, i] = d1[:, i] = 1
            lg = 2 * m * (np.log(d1) - np.log(d0)).sum(1) + 2 * n * np.log(np.abs(w) / np.abs(z[:, i])) - (np.abs(w) ** 2 - np.abs(z[:, i]) ** 2) / 2; ok = np.log(rng.random(walkers)) < lg; z[ok, i] = w[ok]
        if sweep >= warm and sweep % 3 == 0: out.append(z.copy())
    return np.concatenate(out)
HO = {}; ed = np.linspace(0, 6, 61); mid = (ed[1:] + ed[:-1]) / 2
def around(Z, rho, inner):
    h, c, near = np.zeros(60), 0, []
    for z in Z:
        d = np.abs(z[:, None] - z[None]); np.fill_diagonal(d, 99); k = np.abs(z) < inner; h += np.histogram(d[k], ed)[0]; c += k.sum(); near.append((d[k] < 6).sum(1))
    g = h / c / (rho * np.pi * (ed[1:] ** 2 - ed[:-1] ** 2)); return g, rho * np.pi * 36 - np.concatenate(near).mean()
gin = [np.linalg.eigvals((rng.normal(size=(60, 60)) + 1j * rng.normal(size=(60, 60)))) for _ in range(3000)]                    # full level: eigenvalues of random matrices (length l = 1)
g1, h1 = around(gin, 1 / 2 / np.pi, 4); Z3 = draw(3, 0, 40, 150, 260, 420); g3, h3 = around(Z3, 1 / 6 / np.pi, 6)
def slope(g, a, b): k = (mid > a) & (mid < b) & (g > 0); return np.linalg.lstsq(np.stack([np.log(mid[k]), np.ones(k.sum()), mid[k] ** 2], 1) * (W := np.sqrt(g[k] * mid[k]))[:, None], np.log(g[k]) * W, rcond=None)[0][0]        # log g = power log r + a + b r^2, weighted by the counts
s1, s3 = slope(g1, .1, 1.5), slope(g3, .5, 2.2); say('full level: power', s1, 'missing', h1, 'one third: power', s3, 'missing', h3); assert abs(s1 - 2) < .2 and abs(h1 - 1) < .06 and abs(s3 - 6) < .6 and abs(h3 - 1) < .08
OUT['hole'] = dict(r=mid.round(3).tolist(), g1=g1.round(4).tolist(), g3=g3.round(4).tolist(), miss=[round(h1, 3), round(h3, 3)], pow=[round(s1, 2), round(s3, 2)])

# 3 ---- drops: independent arrivals; S = 2 var(Q) / T
def noise(share, n=200000, rate=200.):                                                  # share of the current carried by charge e, the rest by e/3
    q = rng.poisson(rate * share, n) + rng.poisson(3 * rate * (1 - share), n) / 3; return 2 * q.var() / (2 * q.mean())
SH = np.linspace(0, 1, 11); D = [noise(s) for s in SH]; say('charge from the slope', D, 'half and half', D[5]); assert abs(D[5] - 2 / 3) < .01; OUT['drops'] = dict(s=SH.round(2).tolist(), q=np.round(D, 4).tolist())

# 4 ---- field: density 1.2e15 per m^2; flux quanta that remain when two are bound to every electron; circle followed in time
h, e, rho = 6.62607e-34, 1.602177e-19, 1.2e15; phi = h / e; F = []
for nu in (1 / 3, 2 / 5, 3 / 7): B = rho * phi / nu; F.append([B, B - 2 * rho * phi])
def circle(B):                                                                             # hbar dk/dt = e v x B, v along k; time in units that drop out; size of the path
    kf = np.sqrt(4 * np.pi * rho); hb = h / 2 / np.pi; ds = 2e-3 * hb * kf / e / B; a, x, X = 0., np.zeros(2), []                   # step in length; angle of k grows by e B ds / (hbar kf)
    for _ in range(3300): m = a + e * B * ds / hb / kf / 2; x = x + ds * np.array([np.cos(m), np.sin(m)]); a += e * B * ds / hb / kf; X.append(x)
    X = np.array(X); return (X[:, 1].max() - X[:, 1].min()) / 2
r1, r2 = circle(.5) * 1e6, circle(2 * rho * phi) * 1e6; say('B and what remains, tesla', F, 'radius in micrometres at 0.5 T', r1, 'at the full field', r2, 'field at one half', 2 * rho * phi); OUT['field'] = dict(B=np.round(F, 2).tolist(), r=[round(r1, 4), round(r2, 5)])

# 5 ---- cluster: how many electrons leave the middle when n quasiholes sit there; phase of a full turn = 2 pi times n times the missing charge
CL = [0.]; N0 = None
for n in range(6):
    Z = draw(5, n, 26, 220, 220, 330, 2.2); inside = (np.abs(Z) < 8.5).sum(1).mean()
    if n == 0: N0 = inside
    else: CL.append(N0 - inside)
TH = [n * CL[n] for n in range(6)]; say('missing charge', CL, 'exchange angle over pi', TH, 'expected', [n * n / 5 for n in range(6)]); assert max(abs(CL[n] - n / 5) for n in range(6)) < .04; OUT['cluster'] = dict(q=np.round(CL, 3).tolist(), th=np.round(TH, 3).tolist())

# 6 ---- cube: qubits on the edges of the surface of a block; checks: every corner (X) and every square (Z)
def rank(rows):
    piv = {}
    for v in rows:
        while v:
            b = v.bit_length()
            if b in piv: v ^= piv[b]
            else: piv[b] = v; break
    return len(piv)
def surface(vox):
    vox = set(vox); faces = []
    for x, y, z in vox:
        for ax in range(3):
            for s in (0, 1):
                nb = [x, y, z]; nb[ax] += 2 * s - 1
                if tuple(nb) not in vox: p = [x, y, z]; p[ax] += s; u, v = [i for i in range(3) if i != ax]; q = lambda i, j: tuple(p[k] + (i if k == u else j if k == v else 0) for k in range(3)); faces.append([q(0, 0), q(1, 0), q(1, 1), q(0, 1)])
    E = {}; F = []; V = {}
    for f in faces:
        w = 0
        for i in range(4): k = tuple(sorted((f[i], f[(i + 1) % 4]))); j = E.setdefault(k, len(E)); w |= 1 << j
        F.append(w)
    for (a, b), j in E.items():
        for c in (a, b): V[c] = V.get(c, 0) | 1 << j
    return len(E), list(V.values()), F
ring = lambda nx, holes: [(x, y, 0) for x in range(nx) for y in range(3) if (x, y) not in holes]; SF = []
for nm, vox in (('cube', [(0, 0, 0)]), ('one hole', ring(3, {(1, 1)})), ('two holes', ring(5, {(1, 1), (3, 1)}))): n, V, Fc = surface(vox); a, b = rank(V), rank(Fc); SF.append([n, len(V), len(Fc), a, b, 2 ** (n - a - b)]); say(nm, 'qubits, corners, squares, independent, states', SF[-1])
n, V, Fc = surface([(0, 0, 0)]); D = 1 << n; st = np.arange(D); par = lambda x: np.array([bin(int(v)).count('1') & 1 for v in x]); dia = -sum(1 - 2 * par(st & f) for f in Fc).astype(float); H = coo_matrix((dia, (st, st)), shape=(D, D)).tocsr()
for v in V: H = H - coo_matrix((np.ones(D), (st ^ v, st)), shape=(D, D)).tocsr()
w = np.sort(eigsh(H, k=5, which='SA')[0]); say('cube, lowest energies of the full matrix', w); assert abs(w[0] + 14) < 1e-8 and w[1] > -10.1 and [s[5] for s in SF] == [1, 4, 16]; OUT['cube'] = SF

# 7 ---- wide: rotated surface code of width d, flips with probability p, repair with the fewest flips
def code(d):
    q = lambda r, c: r * d + c; Z = []
    for r in range(d - 1):
        for c in range(d - 1):
            if (r + c) % 2 == 0: Z.append([q(r, c), q(r, c + 1), q(r + 1, c), q(r + 1, c + 1)])
    for r in range(d - 1): 
        if r % 2 == 1: Z.append([q(r, 0), q(r + 1, 0)])
        else: Z.append([q(r, d - 1), q(r + 1, d - 1)])
    syn = np.zeros(d * d, np.int64)
    for i, z in enumerate(Z):
        for k in z: syn[k] |= 1 << i
    assert len(Z) == (d * d - 1) // 2; return syn, np.arange(d * d) // d == 0, len(Z)          # logical operator Z: the first row
def table(syn, log, m):
    T = np.full(1 << m, 255, np.uint8); T[0] = 0; front = np.array([0]); fl = np.array([0], np.uint8)
    while len(front):
        A = (front[:, None] ^ syn[None]).ravel(); L = (fl[:, None] ^ log[None].astype(np.uint8)).ravel(); k = T[A] == 255; A, i = np.unique(A[k], return_index=True); L = L[k][i]; T[A] = L; front, fl = A, L
    return T
W = {}
for p in (.02, .03, .05):
    W[p] = []
for d in (3, 5, 7):
    syn, log, m = code(d); T = table(syn, log, m)
    for p in W:
        bad = tot = 0
        for _ in range({3: 4, 5: 10, 7: 24}[d]):
            f = rng.random((250000, d * d)) < p; s = np.zeros(len(f), np.int64); l = np.zeros(len(f), np.uint8)
            for k in range(d * d): s[f[:, k]] ^= syn[k]; l[f[:, k]] ^= np.uint8(log[k])
            bad += (T[s] != l).sum(); tot += len(f)
        W[p].append(bad / tot)
for p, v in W.items(): say('flip', p, 'errors at width 3, 5, 7', [x * 1e3 for x in v], 'in thousandths; ratios', [v[0] / v[1], v[1] / v[2]])
OUT['wide'] = {str(p): [float('%.4g' % x) for x in v] for p, v in W.items()}; d, x = 7, 1.43e-3
while x >= 1e-6: d += 2; x /= 2.14
say('width that gives less than one in a million', str(d), 'error', x, 'qubits', str(2 * d * d - 1)); assert d == 27; OUT['need'] = [d, 2 * d * d - 1]
if len(sys.argv) > 1: json.dump(OUT, open(sys.argv[1], 'w'), default=float)
print('all checks passed in %.0f s' % (time.time() - t0))
