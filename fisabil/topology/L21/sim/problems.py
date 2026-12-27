"""problems.py OUT.json : small independent tests of the theorems and of the problems of Lecture 21.
1 count   the border of three crystals, four borders drawn by lot, five energies of the gap: how many lines cross the energy between k = 0 and pi; always odd or always even?
2 longer  the same border described with houses twice and three times as long: the same answer?
3 knots   the bridge between two partners at a knot, and between two states of the same border away from it, for random matrices that keep time reversal
4 ring    the places of the packets against the operator of the place on a ring of N houses: one packet of every kind in every house, at y + whole number
5 table   the theorem of the middle: W(k_x) = w(-k_x, 0) w(-k_x, pi)^+ in the parallel frame, and the place of a pair from two Pfaffians
6 clocks  the frame turned by a random smooth clock that winds once round the row: the four signs flip two by two, the product stays
7 centre  exp(2 pi i y) = xi(0) xi(pi) for crystals with a centre of symmetry, and y2 = -y1 at every k_x
8 arrow   crystals that keep the arrow, with Chern number 1, 2, 3 for the arrow up: the way of its packet in a whole turn, the distance between the two partners at half a turn, and odd or even
9 pfaff   Pf^2 = det for random antisymmetric matrices 4 x 4, and Pf of two blocks = product of the two
10 opening two sheets, two lines of the border that cross outside the knots: twice the element of the bridge between the two states there, against the gap that the whole strip shows
11 strong two sheets that are even by themselves, and a bridge between them that grows until two clouds change their order at one of the four points: even, then odd"""
import json, sys
import numpy as np
from model import *
import flow

out = {}; rng = np.random.default_rng(21); J = lambda x, n=3: float(f'{x:.{n}g}')


def border_count(h, W, on, mu, N=721):
    """border states of the upper border that pass the energy mu between k = 0 and pi: the charge of the filled states in the upper half jumps by one each time."""
    q = next(iter(h.values())).shape[0]; Q = []
    for k in np.linspace(0, np.pi, N):
        e, v = np.linalg.eigh(strip(h, k, W, on)); f = v[:, e < mu]; Q.append(float((abs(f[:W * q // 2]) ** 2).sum()))
    d = np.diff(Q); return int(np.rint(np.abs(d)).sum()), float(np.abs(d - np.rint(d)).max())


def longer(h, n):
    """the same crystal with n cells along the edge joined into one: the order of the orbitals stays arrow first."""
    q = next(iter(h.values())).shape[0] // 2; g = {}; ix = np.array([[c * 2 * q + s * q + j for c in range(n) for j in range(q)] for s in (0, 1)]).ravel()
    for (a, b), x in h.items():
        for c in range(n):
            t = c + b; d = (a, t // n); y = g.setdefault(d, np.zeros((2 * q * n,) * 2, complex)); r = t % n; y[r * 2 * q:(r + 1) * 2 * q, c * 2 * q:(c + 1) * 2 * q] += x
    return {d: y[np.ix_(ix, ix)] for d, y in g.items()}


def smooth(h, k2, M):
    """frame u(k1, k2) for k2 on a whole turn at k1 = 0, smooth and closed, then carried parallel to k1 = pi. Returns u[k1 index 0..M, k2 index]."""
    L = len(k2); k1 = np.pi * np.arange(M + 1) / M; u = filled(h, k1[:, None], k2[None, :]).copy()
    for j in range(1, L): u[0, j] = u[0, j] @ unit(u[0, j].conj().T @ u[0, j - 1])                       # parallel round the row k1 = 0
    V = unit(u[0, 0].conj().T @ u[0, L - 1]); e, x = np.linalg.eig(V); x = unit(x); a = np.angle(e)
    for j in range(L): u[0, j] = u[0, j] @ (x @ np.diag(np.exp(-1j * a * j / L)) @ x.conj().T)             # spread what is left over the row, so that the frame closes
    for i in range(1, M + 1): u[i] = u[i] @ np.array([unit(u[i, j].conj().T @ u[i - 1, j]) for j in range(L)])
    return u


# 1 and 2
C = dict(odd=flow.odd(), even=flow.even_(), two=flow.two()); R = {}
for name, h in C.items():
    n = next(iter(h.values())).shape[0]; g = 2 * np.pi * np.arange(24) / 24; E = np.linalg.eigvalsh(bloch(h, g[:, None], g[None, :])); lo, hi = E[..., n // 2 - 1].max(), E[..., n // 2].min(); W = 20; T = []
    for b in range(4):
        on = {i: (lambda x: (x + x.conj().T) / 2)(even(rng, n // 2)) * (.6 if b else 0) for i in (0, 1)}; on[W - 1] = .41 * (hi - lo) * np.eye(n)
        T.append([border_count(h, W, on, lo + f * (hi - lo), 241)[0] for f in (.3, .4, .5, .6, .7)])
    R[name] = T; print('count', name, T, ' odd or even:', sorted({x % 2 for t in T for x in t}))
out['count'] = R; out['longer'] = {name: [crossings([places(longer(h, n), k, 40) for k in np.linspace(0, np.pi, 81)])[0] for n in (1, 2, 3)] for name, h in C.items() if name != 'two'}; print('houses 1, 2, 3 times as long:', out['longer'])

# 3
z = []; o = []
for _ in range(300):
    n = 3; H = even(rng, n); H = (H + H.conj().T) / 2; e, v = np.linalg.eigh(H); X = even(rng, n); X = (X + X.conj().T) / 2; a = v[:, 0]; b = turn(n) @ a.conj(); z.append(abs(b.conj() @ X @ a)); o.append(abs(v[:, 2].conj() @ X @ a))
out['bridge'] = [J(max(z)), J(np.median(o))]; print('bridge between two partners %.0e, between two that are not partners (middle value) %.2f' % (max(z), np.median(o)))

# 4
N = 60; d = 0
for h in (C['odd'], C['even']):
    for k in np.linspace(0, np.pi, 7):
        n = next(iter(h.values())).shape[0]; k1 = 2 * np.pi * np.arange(N) / N; u = filled(h, k1, k); m = u.shape[-1]; y = np.arange(N); Bm = (np.exp(1j * k1[None, :, None, None] * y[:, None, None, None]) * u[None]).transpose(0, 2, 1, 3).reshape(N * n, N * m) / np.sqrt(N)
        a = np.sort(np.mod(np.angle(np.linalg.eigvals(Bm.conj().T @ (np.repeat(np.exp(2j * np.pi * y / N), n)[:, None] * Bm))) * N / (2 * np.pi), N)); p = np.array([w + j for w in places(h, k, N) for j in range(N)]); d = max(d, np.abs((a[:, None] - p[None] + N / 2) % N - N / 2).min(1).max(), np.abs((a[:, None] - p[None] + N / 2) % N - N / 2).min(0).max())
out['ring'] = J(d); print('packets on a ring of %d houses against the places: %.0e house' % (N, d))

# 5, 6
L = 48; M = 48; k2 = 2 * np.pi * np.arange(L) / L; t5 = t5b = 0; flips = []
for s in range(40):
    x = chance(np.random.default_rng([21, s]), 2, size=.6); a = 1.5; h = {d: x[d] + sandwich(rng.uniform(-9, 1), a, 1.5 * a).get(d, 0) for d in x}
    if gap(h)[0] < .8: continue
    U = turn(2); u = smooth(h, k2, M); w = lambda i, j: u[i, (-j) % L].conj().T @ U @ u[i, j].conj()                 # <u(-k)| film of u(k)>, at k1 = 0 (i = 0) and k1 = pi (i = M)
    for j in (3, 11, 0, L // 2):
        k1 = 2 * np.pi * np.arange(2 * M) / (2 * M); q = filled(h, k1, k2[j]); Wd = np.eye(2, dtype=complex); f = u[0, j]
        for i in range(1, 2 * M + 1): g = q[i % (2 * M)]; Wd = unit(g.conj().T @ (q[i - 1] if i > 1 else f)) @ Wd
        Wd = unit(f.conj().T @ q[0]) @ Wd; t5 = max(t5, np.abs(Wd - w(0, (-j) % L) @ w(M, (-j) % L).conj().T).max())
    P = [[pf(w(i, j)) for j in (0, L // 2)] for i in (0, M)]
    for j, k in ((0, 0.), (1, np.pi)): t5b = max(t5b, np.abs(np.exp(2j * np.pi * places(h, k, 2 * M)) - P[0][j] / P[1][j] / abs(P[0][j] / P[1][j])).max())

    def signs(turns):
        S = []
        for i in (0, M):
            D = np.array([np.linalg.det(w(i, j)) * np.exp(-1j * (phase(j, turns) + phase((-j) % L, turns, back=True))) for j in range(L // 2 + 1)]); r = np.exp(1j * np.unwrap(np.angle(D)) / 2); S += [r[0] / (pf(w(i, 0)) * np.exp(-1j * phase(0, turns))), r[-1] / (pf(w(i, L // 2)) * np.exp(-1j * phase(L // 2, turns)))]
        return np.sign(np.real(S)).astype(int)
    c = rng.normal(size=4); phase = lambda j, turns, back=False: (turns * (2 * np.pi * j / L - (2 * np.pi if back and j else 0)) + c[0] * np.sin(2 * np.pi * j / L) + c[1] * np.cos(2 * np.pi * j / L) + c[2])
    a0, a1 = signs(0), signs(1); flips.append([a0.tolist(), a1.tolist(), int(np.prod(a0)), int(np.prod(a1)), 1 - 2 * midpoint(h, 48, 61)[0]])
out['table'] = [J(t5), J(t5b)]; print('W against the two tables: %.0e, place of a pair against two Pfaffians: %.0e, crystals %d' % (t5, t5b, len(flips)))
same = sum(f[2] == f[3] == f[4] for f in flips); turned = {tuple(int(x != y) for x, y in zip(f[0], f[1])) for f in flips}; out['clocks'] = dict(crystals=len(flips), same=same, turned=[list(t) for t in turned]); print('clocks: product the same and right for', same, 'of', len(flips), '; which signs flipped (0,0) (0,pi) | (pi,0) (pi,pi):', turned)

# 7
t7 = t7b = 0; n7 = 0
for s in range(60):
    h, P = chance(np.random.default_rng([77, s]), 2, size=.7, centre=True); a = 1.5; h = {d: h[d] + sandwich(rng.uniform(-9, 1), a, 1.5 * a).get(d, 0) for d in h}
    if gap(h)[0] < .6: continue
    n7 += 1; xi = lambda a, b: np.sign(np.linalg.eigvalsh((lambda u: u.conj().T @ np.diag(P) @ u)(filled(h, a, b)))[0]); t7 = max(t7, *(np.abs(np.exp(2j * np.pi * places(h, k, 60)) - xi(0, k) * xi(np.pi, k)).max() for k in (0, np.pi))); t7b = max(t7b, *(abs((places(h, k, 60).sum() + .5) % 1 - .5) for k in (.4, 1.3, 2.6)))
out['centre'] = [n7, J(t7), J(t7b)]; print('centre: %d crystals, exp(2 pi i y) against the product of two signs %.0e, y1 + y2 against a whole number %.0e' % (n7, t7, t7b))


# 8
def keeps_arrow(C, m=-1.):
    """arrow up: needle that covers the sphere C times: d = (Re, Im of (sin k1 - i sin k2)^C, m + 2 (2 - cos k1 - cos k2)); arrow down: its film."""
    G = 64; k = 2 * np.pi * np.arange(G) / G; a, b = np.meshgrid(k, k, indexing='ij'); z = (np.sin(a) - 1j * np.sin(b)) ** C; Mz = m + 2 * (2 - np.cos(a) - np.cos(b)); H = np.zeros((G, G, 2, 2), complex); H[..., 0, 0], H[..., 1, 1], H[..., 0, 1], H[..., 1, 0] = Mz, -Mz, z, z.conj(); F = np.fft.fft2(H, axes=(0, 1)) / G ** 2; h = {}     # matrix of the step d: average of H exp(+i k d)
    for x in range(-C, C + 1):
        for y in range(-C, C + 1):
            c = F[(-x) % G, (-y) % G]
            if np.abs(c).max() > 1e-12: h[(x, y)] = np.kron((s0 + sz) / 2, c) + np.kron((s0 - sz) / 2, c.conj())
    return h


T = []
for c in (1, 2, 3):
    h = keeps_arrow(c); up = {d: x[:2, :2] for d, x in h.items()}; dn = {d: x[2:, 2:] for d, x in h.items()}; K = np.linspace(0, 2 * np.pi, 241); a, b = (np.unwrap([np.angle(loop(g, k, 80)[0, 0]) for k in K]) / (2 * np.pi) for g in (up, dn)); Y = [places(h, k, 80) for k in K[:121]]; T.append([c, J(keeps(h, 2), 1), round(float(a[-1] - a[0]), 6), round(float((a[120] - a[0]) - (b[120] - b[0])), 6), crossings(Y)[0], midpoint(h, 60, 61)[0]])
    print('arrow kept: needle covers the sphere', c, 'times; packet with arrow up moves in a whole turn', T[-1][2], '; distance of the partners at half a turn', T[-1][3], '; odd or even', T[-1][4], T[-1][5])
out['arrow'] = T

# 9
p = []; q = []
for _ in range(200):
    a = rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4)); a = a - a.T; b = rng.normal(size=(2, 2)); b = b - b.T; c = np.zeros((6, 6), complex); c[:4, :4] = a; c[4:, 4:] = b; p.append(abs(pf(a) ** 2 - np.linalg.det(a)) / abs(np.linalg.det(a))); q.append(abs(pf(c) - pf(a) * pf(b)) / abs(pf(a) * pf(b)))
out['pfaff'] = [J(max(p)), J(max(q))]; print('Pfaffian squared against the determinant %.0e, two blocks %.0e' % (max(p), max(q)))

# 10
Wd = 24; sheet = [sandwich(-1.5, 1., 1.3, bia=.2, rashba=.35, tilt=x) for x in (.2, -.2)]


def upper(h, k):
    """the lines of the upper border in the gap, with their states"""
    e, u, v = flow.border(h, k, Wd, states=True); a, b = flow.bands(h, k); s = (u > .5) & (e > a + .01) & (e < b - .01); return e[s], v[:, s]


lo, hi = .1, .25                                                                                          # the falling line of the first sheet meets the rising line of the second
for _ in range(40):
    k = (lo + hi) / 2
    if upper(sheet[0], k)[0][0] > upper(sheet[1], k)[0][1]: lo = k
    else: hi = k
bridge = .1 / .28 * kr(s0, s0) + 1j * kr(sx, sz); el = abs(upper(sheet[1], k)[1][:, 1].conj() @ kr(np.eye(Wd), bridge) @ upper(sheet[0], k)[1][:, 0]); cs = (.01, .03, .12, .24, .36); g = [flow.edge_gap(flow.twin(c, .1 * c / .28), np.linspace(0, np.pi, 41)) for c in cs]
out['opening'] = dict(k=J(k, 4), element=J(el, 4), c=cs, gap=[J(x, 4) for x in g], theory=[J(2 * c * el, 4) for c in cs]); print('two lines cross at k = %.4f, element of the bridge %.4f; gap measured' % (k, el), out['opening']['gap'], 'and twice the element', out['opening']['theory'])
# 11
PB = kr(kr(s0, sx), sz); T = []                                                                           # the centre lies between the two sheets: it exchanges them and turns the clouds
for t in (0, .2, .4, .55, .65, .8, 1., 1.2):
    h = stack([sandwich(.6, 1., 1.3)] * 2, t * kr(s0, sz)); s = []
    for a, b in ((0, 0), (np.pi, 0), (0, np.pi), (np.pi, np.pi)): x = np.linalg.eigvalsh((lambda u: u.conj().T @ PB @ u)(filled(h, a, b))); s.append(int(np.sign(np.prod(np.sign(np.sort(x)[::2])))))
    T.append([t, J(gap(h, 48)[0]), s, midpoint(h)[0], crossings([places(h, k, 60) for k in np.linspace(0, np.pi, 81)])[0]])
out['strong'] = T; print('two even sheets and a stronger and stronger bridge [bridge, gap, signs of the pairs, middle, crossings]:', T)
json.dump(out, open(sys.argv[1], 'w'))
