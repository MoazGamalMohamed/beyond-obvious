"""problems.py OUT.json : the numbers of the problems of Lecture 27, each found a second time without its formula

p1  how many numbers must vanish for a double level in a matrix of any size (von Neumann and Wigner): from the rank of the map (levels, turns) -> matrix
p2  rows of levels laid over each other: the share of near neighbours grows with the number of rows; compared with E_M(s) = E_1(s / M)^M
p3  a force out of counting: the mean change of a distance in a small random step, times the distance, for n = 2, 3, 5
p4  a magnet that lies in one plane does not break the reversal: nine spins, mean ratio <r> of neighbouring distances for three fields
p5  the three questions put to five matrices H(k): the program looks for T, C and S itself
p6  a system of four halves: energies and parity of the lowest state from the many-particle matrix, against the Pfaffian
p7  the sheet of Lecture 20 with first one and then both momenta covered: allowed masses and class at every step
p8  Chern number of superconductors made of singlet and of triplet pairs, by plaquettes: even, odd
p9  N cones on one surface: how many are left when all allowed masses are switched on at random
p10 heat of a cone: from the sum over its states; size of the surface that the measured heat needs, for the two cells of helium three
p11 second Chern number of a crystal of four dimensions, by plaquettes, against the count of the masses at sixteen points"""
import itertools
import json
import math
import os
import sys
import numpy as np
from classes import mat

R = {}; np.set_printoptions(precision=4, suppress=True); HERE = os.path.dirname(os.path.abspath(__file__))
herm = lambda X: (X + X.conj().T) / 2


# p1 ------------------------------------------------------------------------------------------------------------------------------------------------------------------
def p1(N, kind, rng):
    """dimension of the matrices of N levels (N pairs for 'pairs') and of those whose first two levels are equal: rank of the derivative of (levels, turn) -> matrix"""
    c = {'real': 1, 'complex': 1, 'pairs': 2}[kind]; D = c * N; J = np.kron(np.eye(N), 1j * mat('Y')) if kind == 'pairs' else None
    def allowed(X):                                                          # a hermitian matrix of the class
        X = herm(X)
        return X.real.astype(complex) if kind == 'real' else (X + J @ X.conj() @ J.conj().T) / 2 if kind == 'pairs' else X
    def turn(X):                                                             # generator of a turn that stays in the class
        X = (X - X.conj().T) / 2
        return X.real.astype(complex) if kind == 'real' else (X + J @ X.conj() @ J.conj().T) / 2 if kind == 'pairs' else X
    z = lambda: rng.normal(size=(D, D)) + 1j * rng.normal(size=(D, D)); E = rng.normal(size=N); K = 3 * D * D; flat = lambda M: np.concatenate([M.real.ravel(), M.imag.ravel()])
    rank = lambda V: int(np.linalg.matrix_rank(np.array(V), tol=1e-8)); total = rank([flat(allowed(z())) for _ in range(K)])
    E[1] = E[0]; H = np.kron(np.diag(E), np.eye(c)).astype(complex); steps = []
    for _ in range(K):
        e = rng.normal(size=N); e[1] = e[0]; A = turn(z()); steps.append(flat(np.kron(np.diag(e), np.eye(c)) + A @ H - H @ A))
    return total, rank(steps)


rng = np.random.default_rng(1); R['p1'] = {k: [[N, *p1(N, k, rng)] for N in (2, 3, 4)] for k in ('real', 'complex', 'pairs')}
for k, v in R['p1'].items():
    print('p1:', k.ljust(8), [f'{N} levels: {a} numbers, {b} with a double level, difference {a - b}' for N, a, b in v])


# p2 ------------------------------------------------------------------------------------------------------------------------------------------------------------------
def row(n, r):
    """levels of a real random matrix from the middle, in units of the mean distance"""
    X = r.normal(size=(n, n)); E = np.linalg.eigvalsh((X + X.T) / 2); x = np.clip(E / math.sqrt(4 * np.mean(E ** 2)), -1, 1); u = n * (.5 + (x * np.sqrt(1 - x * x) + np.arcsin(x)) / np.pi); u = u[np.abs(x) < .5]; return u - u[0]


def laid(M, count, r):
    """distances in M independent rows laid over each other, mean one"""
    out = []
    for _ in range(count):
        rows = [row(200, r) + r.uniform(0, 1) for _ in range(M)]; top = min(x[-1] for x in rows); s = np.diff(np.sort(np.concatenate([x[(x > 1) & (x < top)] for x in rows]))); out.append(s)
    s = np.concatenate(out); return s / s.mean()


E1 = lambda s: math.erfc(math.sqrt(math.pi) * s / 2); share = lambda M, s, h=1e-5: 1 + (E1((s + h) / M) ** M - E1((s - h) / M) ** M) / (2 * h); rng = np.random.default_rng(2); R['p2'] = {}
for M in (1, 2, 4, 8):
    s = laid(M, 1600 // M, rng); H = np.histogram(s, np.arange(0, 3.01, .1))[0] / len(s) / .1; R['p2'][M] = dict(count=len(s), below=float((s < .1).mean()), theory=share(M, .1), h=H.tolist()); print('p2: rows', M, ' share below 0.1:', round(R['p2'][M]['below'], 4), ' from E_1(s/M)^M:', round(share(M, .1), 4), ' of', len(s))
R['p2']['rain'] = 1 - math.exp(-.1)

# p3 ------------------------------------------------------------------------------------------------------------------------------------------------------------------
rng = np.random.default_rng(3); R['p3'] = {}
for n, name in ((2, 'real'), (3, 'complex'), (5, 'pairs')):                  # a level pair at distance s = 2 r; every independent number of the matrix makes a random step of size e
    S = (mat('X'), mat('Z')) if n == 2 else (mat('X'), mat('Y'), mat('Z')) if n == 3 else (mat('XI'), mat('YX'), mat('YY'), mat('YZ'), mat('ZI')); e = .05; out = []
    for r in (.5, .7, 1., 1.4, 2.):
        K = 400000; v = rng.normal(size=(K, n)) * e; v = np.concatenate([v, -v]); H = r * S[0] + np.einsum('ka,aij->kij', v, np.array(S)); E = np.linalg.eigvalsh(H); d = (E[:, -1] - E[:, 0]) / 2 - r; d = (d[:K] + d[K:]) / 2; out.append([r, float(d.mean() * 2 * r / e ** 2), float(d.std() / math.sqrt(K) * 2 * r / e ** 2)])
    R['p3'][n] = out; print('p3: n =', n, ' mean step x 2 r / e^2 at r = 0.5 ... 2:', [round(x[1], 3) for x in out], '+-', round(max(x[2] for x in out), 3))


# p4 ------------------------------------------------------------------------------------------------------------------------------------------------------------------
def spins(L, field, r, twist=0.):
    """ring of L spins 1/2, exchange of random size in the three directions and a random field that is different at every spin; twist: exchange of the form D.(S x S')"""
    D = 2 ** L; b = np.arange(D); H = np.zeros((D, D), complex); bit = lambda j: (b >> j) & 1
    for j in range(L):
        k = (j + 1) % L; a, c = bit(j), bit(k); sz = (1 - 2 * a) * (1 - 2 * c); jx, jy, jz = 1 + .4 * r.normal(size=3)
        H[b, b] += jz * sz; H[b ^ (1 << j) ^ (1 << k), b] += jx - jy * sz                       # sx sx' + sy sy'
        if twist:
            dx, dy, dz = twist * r.normal(size=3); f = b ^ (1 << j); g = b ^ (1 << k); y = lambda q: 1j * (1 - 2 * q); z = lambda q: 1 - 2 * q
            H[g, b] += dx * (-z(a) * y(c)) + dy * z(a); H[f, b] += dx * y(a) * z(c) - dy * z(c); H[f ^ (1 << k), b] += dz * (y(c) - y(a))   # D.(s x s')
        bx, by, bz = r.normal(size=3) * field; H[b, b] += bz * (1 - 2 * a); H[b ^ (1 << j), b] += bx + 1j * by * (1 - 2 * a)
    assert np.allclose(H, H.conj().T); return H


def ratio(E, tol=1e-8):
    n = len(E); E = E[n // 6:-(n // 6)]; keep = np.concatenate([[True], np.diff(E) > tol]); d = np.diff(E[keep]); return np.minimum(d[1:], d[:-1]) / np.maximum(d[1:], d[:-1]), len(E) / keep.sum()


R['p4'] = {}; rng = np.random.default_rng(4)
for name, field, tw in (('plane', (.8, 0, .8), 0), ('space', (.8, .8, .8), 0), ('none', (0, 0, 0), 1.)):
    rs = []; t = []
    for _ in range(80):
        x, k = ratio(np.linalg.eigvalsh(spins(9, np.array(field), rng, tw))); rs.append(x); t.append(k)
    x = np.concatenate(rs); R['p4'][name] = [float(x.mean()), float(x.std() / math.sqrt(len(x))), float(np.mean(t))]; print('p4: field', name.ljust(5), ' <r> =', round(x.mean(), 4), '+-', round(x.std() / math.sqrt(len(x)), 4), ' every level appears', round(np.mean(t), 2), 'times')


# p5 ------------------------------------------------------------------------------------------------------------------------------------------------------------------
def ask(H, d, rng, points=6):
    """T, C, S of a family H(k): solve U H(k)* = +-H(-k) U and U H(k) = -H(k) U at random points; returns the squares (0: no solution)"""
    ks = [rng.uniform(-np.pi, np.pi, size=d) for _ in range(points)]; n = len(H(ks[0])); one = np.eye(n); ans = []
    for bar, back, sg in ((True, True, 1), (True, True, -1), (False, False, -1)):
        A = []
        for k in ks:
            a = H(k).conj() if bar else H(k); b = H(-k) if back else H(k); A.append(np.kron(one, a.T) - sg * np.kron(b, one))   # row by row: U a - sg b U = 0
        s, V = np.linalg.svd(np.concatenate(A))[1:]; dim = int((s < 1e-9).sum())
        if not dim:
            ans.append(0); continue
        U = V[-1].conj().reshape(n, n); U = U / math.sqrt(np.linalg.norm(U) ** 2 / n); assert np.allclose(U @ U.conj().T, one, atol=1e-6), 'not unitary'; assert dim == 1, dim
        ans.append(int(round((np.trace(U @ (U.conj() if bar else U @ np.linalg.inv(U @ U))) / n).real)) if bar else 1)
    return tuple(ans)


NAME = {(0, 0, 0): 'A', (0, 0, 1): 'AIII', (1, 0, 0): 'AI', (1, 1, 1): 'BDI', (0, 1, 0): 'D', (-1, 1, 1): 'DIII', (-1, 0, 0): 'AII', (-1, -1, 1): 'CII', (0, -1, 0): 'C', (1, -1, 1): 'CI'}
X, Y, Z = mat('X'), mat('Y'), mat('Z'); s, c = np.sin, np.cos; rng = np.random.default_rng(5)
off = lambda h: np.array([[0, np.conj(h)], [h, 0]])
five = {'chain with loops of flux': (1, lambda k: off(1 + .6 * np.exp(1j * k[0]) + .5 * np.exp(2j * k[0] + .9j))),
        'chain with two kinds of atoms': (1, lambda k: off(1 + .6 * np.exp(1j * k[0])) + .4 * Z),
        'sheet, singlet pairs, real': (2, lambda k: (-c(k[0]) - c(k[1]) - .3 * c(k[0]) * c(k[1]) + .5) * Z + .4 * (c(k[0]) - c(k[1])) * X),
        'sheet, singlet pairs, turning': (2, lambda k: (-c(k[0]) - c(k[1]) - .3 * c(k[0]) * c(k[1]) + .5) * Z + .4 * (c(k[0]) - c(k[1])) * X + .3 * s(k[0]) * s(k[1]) * Y),
        'wire with spin-orbit and pairs': (1, lambda k: (.7 - c(k[0])) * mat('ZI') + .5 * s(k[0]) * mat('ZZ') + (.3 + .2 * c(k[0])) * mat('XI') + .4 * s(k[0]) * mat('XX'))}
R['p5'] = {}
for name, (d, H) in five.items():
    q = ask(H, d, rng); R['p5'][name] = [q, NAME[q]]; print('p5:', name.ljust(32), 'T^2, C^2, S =', q, '->', NAME[q])


# p6 ------------------------------------------------------------------------------------------------------------------------------------------------------------------
def halves(n):
    """n Majorana halves as matrices (Jordan and Wigner)"""
    g = []
    for j in range(n // 2):
        a = [mat('Z')] * j; b = [np.eye(2)] * (n // 2 - j - 1)
        for m in (mat('X'), mat('Y')):
            M = np.eye(1)
            for f in a + [m] + b:
                M = np.kron(M, f)
            g.append(M)
    return g


g = halves(4); rng = np.random.default_rng(6); pairs = list(itertools.combinations(range(4), 2)); P = -g[0] @ g[1] @ g[2] @ g[3]; worst = 0; right = 0; K = 2000
for _ in range(K):
    a = dict(zip(pairs, rng.normal(size=6))); H = sum(1j * v * g[i] @ g[j] for (i, j), v in a.items()); pf = a[0, 1] * a[2, 3] - a[0, 2] * a[1, 3] + a[0, 3] * a[1, 2]; A2 = sum(v * v for v in a.values())
    E, V = np.linalg.eigh(H); par = (V.conj().T @ P @ V).diagonal().real; right += np.sign(par[0]) == np.sign(pf); want = np.sort([z * math.sqrt(max(A2 + 2 * u * pf, 0)) for z in (1, -1) for u in (1, -1)]); worst = max(worst, float(np.abs(want - E).max()))
R['p6'] = [K, int(right), worst]; print('p6: rooms', K, ' parity of the lowest state = sign of the Pfaffian in', right, ' largest difference of the energies', f'{worst:.1e}')


# p7 ------------------------------------------------------------------------------------------------------------------------------------------------------------------
def masses(G, rules):
    """number of independent hermitian matrices that anticommute with all of G and obey the rules (U, bar, sign): U M^(*) U^-1 = sign M"""
    n = len(rules[0][0]) if rules else len(G[0]); B = []
    for i in range(n):
        for j in range(n):
            M = np.zeros((n, n), complex); M[i, j] = 1; B += [M + M.T, 1j * (M - M.T)] if i < j else [M] if i == j else []
    rows = []
    for M in B:
        v = [g @ M + M @ g for g in G] + [U @ (M.conj() if bar else M) @ U.conj().T - sg * M for U, bar, sg in rules]; rows.append(np.concatenate([np.concatenate([x.real.ravel(), x.imag.ravel()]) for x in v]))
    return len(B) - int(np.linalg.matrix_rank(np.array(rows), tol=1e-9))


Gx, Gy, G0 = mat('XZ'), -mat('YI'), mat('ZI'); UT = mat('I' + 'I') @ np.kron(np.eye(2), 1j * mat('Y')); sq = lambda U: int(round((U @ U.conj())[0, 0].real)); steps = []
steps.append(['sheet', sq(UT), 0, masses([Gx, Gy], [(UT, True, 1)])])
SS = Gy; UC = UT @ SS.conj(); steps.append(['chain', sq(UT), sq(UC), masses([Gx], [(UT, True, 1), (UC, True, -1)])])          # C = T S, S = the covered matrix
Pp = 1j * SS @ Gx; w, V = np.linalg.eigh(Pp); V = V[:, w > 0]; keepT = np.allclose(UT @ Pp.conj() @ UT.conj().T, Pp); keepC = np.allclose(UC @ Pp.conj() @ UC.conj().T, Pp)
u = V.conj().T @ (UC if keepC else UT) @ V.conj(); steps.append(['room', sq(u) if keepT else 0, sq(u) if keepC else 0, masses([], [(u, True, -1 if keepC else 1)])]); R['p7'] = [[*x, NAME[(x[1], x[2], 1 if x[1] and x[2] else 0)]] for x in steps]
for x in R['p7']:
    print('p7:', x[0].ljust(6), 'T^2 =', x[1], ' C^2 =', x[2], ' class', x[4], ' allowed masses', x[3])


# p8 ------------------------------------------------------------------------------------------------------------------------------------------------------------------
def chern(H, n=60):
    """Chern number of the levels below zero from small plaquettes (Lecture 7)"""
    k = 2 * np.pi * np.arange(n) / n + .013; A = np.array([[H((a, b)) for b in k] for a in k]); V = np.linalg.eigh(A)[1]; V = V[..., :V.shape[-1] // 2]
    link = lambda a, b: np.linalg.det(np.einsum('...ia,...ib->...ab', a.conj(), b)); x = np.roll(V, -1, 0); y = np.roll(V, -1, 1); xy = np.roll(x, -1, 1); W = link(V, x) * link(x, xy) * link(xy, y) * link(y, V); return float(-np.angle(W).sum() / (2 * np.pi))


xi = lambda k, mu: -2 * (c(k[0]) + c(k[1])) - mu; R['p8'] = {}
for name, pair in (('singlet', lambda k: .8 * (c(k[0]) - c(k[1])) * X + .6 * s(k[0]) * s(k[1]) * Y), ('triplet', lambda k: .8 * (s(k[0]) * X + s(k[1]) * Y))):
    R['p8'][name] = [[mu, round(chern(lambda k: xi(k, mu) * Z + pair(k), 40), 6) + 0.] for mu in (-5.5, -5, -4.5, -3.5, -3, -2, -1, -.5, .5, 1, 2, 3, 3.5, 4.5, 5, 5.5)]; print('p8:', name, ' (mu, Chern number):', R['p8'][name])

# p9 ------------------------------------------------------------------------------------------------------------------------------------------------------------------
rng = np.random.default_rng(9); R['p9'] = []
for N in range(1, 7):
    UT = np.kron(1j * mat('Y'), np.eye(N)); left = set()
    for _ in range(200):
        M = herm(rng.normal(size=(2 * N, 2 * N)) + 1j * rng.normal(size=(2 * N, 2 * N))); M = (M + UT @ M.conj() @ UT.conj().T) / 2
        for q in (np.kron(X, np.eye(N)), np.kron(Y, np.eye(N))):                # allowed masses: they anticommute with both matrices of the cones
            M = (M - q @ M @ q) / 2
        E = np.sort(np.abs(np.linalg.eigvalsh(M))); left.add(int((E < 1e-10).sum()) // 2)
    R['p9'].append([N, sorted(left)]); print('p9: cones', N, ' left after 200 random masses:', sorted(left))

# p10 -----------------------------------------------------------------------------------------------------------------------------------------------------------------
kB = 1.380649e-23; hbar = 1.054571817e-34; zeta3 = 1.2020569031595942
def heat(T, L=2400):
    """heat capacity per area of a cone E = |k| (units hbar c = k_B = 1): sum over the states of a square of side L with walls that repeat"""
    m = np.arange(-int(18 * T * L / (2 * np.pi)) - 1, int(18 * T * L / (2 * np.pi)) + 2); k = 2 * np.pi * np.hypot(*np.meshgrid(m, m)) / L; x = np.minimum(k / T, 60) / 2; return float(np.sum((x / np.cosh(x)) ** 2) / L ** 2)
h = [[T, heat(T)] for T in (.02, .04, .08)]; form = 9 * zeta3 / (4 * math.pi); M = json.load(open(os.path.join(HERE, 'measured.json')))['helium']
n = 6.02214076e23 / 36.84e-6; kF = (3 * math.pi ** 2 * n) ** (1 / 3); D = 1.764 * M['Tc'] * 1e-3; g = 2.78                                 # molar volume 36.84 cm^3, heat of the normal liquid 2.78 R T per mole (zero pressure)
N0 = 3 * g * n / (2 * math.pi ** 2 * kB)                                      # states at the Fermi level for one spin, per volume and energy
want = {q: M[q]['S'] * 1e-6 / (M[q]['V'] * 1e-9) * form * kB * (kF / D) ** 2 * 1e-6 / (2 * math.sqrt(2 * math.pi) * N0 * kB * D * kB) for q in 'AB'}   # C_surface / C_inside = want T^2 / [(Delta/T)^1.5 exp(-Delta/T)], T in mK
inside = lambda T, x=1.: (x * D * 1e3 / T) ** 1.5 * np.exp(-x * D * 1e3 / T); got = {}; more = {}
for q in 'AB':                                                               # measured: r = 1 + a T^2 / inside(T), one number a for each cell (helium.py shows that the power 2 fits)
    T, r = np.array(M[q]['T']), np.array(M[q]['C']); u = T ** 2 / inside(T) / r; got[q] = float((u @ (1 - 1 / r)) / (u @ u))
    v = T ** 2 / inside(T, 1.05) / r; more[q] = float((v @ (1 - 1 / r)) / (v @ v)) * 1.05 ** 3 / want[q]     # the same with a gap larger by 5 per cent
R['p10'] = dict(cone=h, formula=form, kF=kF, D=D * 1e3, a=want, measured=got, times={q: got[q] / want[q] for q in 'AB'}, times5=more); print('p10: C / (S T^2) from the sum over states', [round(y / T ** 2, 4) for T, y in h], ' formula', round(form, 4), ' k_F', f'{kF:.3g}', ' a for the drawn surface', {q: f'{v:.2e}' for q, v in want.items()}, ' measured', {q: f'{v:.2e}' for q, v in got.items()}, ' surface needed / drawn surface', {q: round(got[q] / want[q], 1) for q in 'AB'}, ' with a gap larger by 5 per cent', {q: round(x, 1) for q, x in more.items()})


# p11 -----------------------------------------------------------------------------------------------------------------------------------------------------------------
def second(m, n):
    """second Chern number of H = sum sin k_j G_j + (m + sum cos k_j) G_0 from plaquettes of 2 x 2 matrices on n^4 points"""
    G = [mat(w) for w in ('YI', 'XI', 'ZX', 'ZY', 'ZZ')]; k = 2 * np.pi * np.arange(n) / n; K = np.stack(np.meshgrid(k, k, k, k, indexing='ij')); d = np.concatenate([np.sin(K), (m + np.cos(K).sum(0))[None]])
    H = np.einsum('axyzw,aij->xyzwij', d, np.array(G)); V = np.linalg.eigh(H)[1][..., :2]; dag = lambda A: np.conj(np.swapaxes(A, -1, -2)); U = []
    for j in range(4):
        A = dag(V) @ np.roll(V, -1, j); a, _, b = np.linalg.svd(A); U.append(a @ b)
    def F(i, j):                                                             # plaquette i, j averaged over the four squares that share the point
        W = lambda a, b, c_, d_: a @ b @ c_ @ d_; Ui, Uj = U[i], U[j]; sh = lambda A, ax, s_: np.roll(A, -s_, ax)
        q = [W(Ui, sh(Uj, i, 1), dag(sh(Ui, j, 1)), dag(Uj)), W(Uj, dag(sh(sh(Ui, i, -1), j, 1)), dag(sh(Uj, i, -1)), sh(Ui, i, -1)),
             W(dag(sh(Ui, i, -1)), dag(sh(sh(Uj, i, -1), j, -1)), sh(sh(Ui, i, -1), j, -1), sh(Uj, j, -1)), W(dag(sh(Uj, j, -1)), sh(Ui, j, -1), sh(sh(Uj, i, 1), j, -1), dag(Ui))]
        return sum((x - dag(x)) / 2j for x in q) / 4
    tr = lambda A, B: float((A * np.swapaxes(B, -1, -2)).sum().real); return float((tr(F(0, 1), F(2, 3)) - tr(F(0, 2), F(1, 3)) + tr(F(0, 3), F(1, 2))) / (4 * np.pi ** 2))


count = lambda m: sum((-1) ** q * math.comb(4, q) for q in range(5) if m + 4 - 2 * q > 0);   # q momenta at pi: mass m + 4 - 2 q, sign of the turn (-1)^q
R['p11'] = []
for m in (-5., -3., -1., 1., 3.):
    v = [second(m, n) for n in (10, 14, 18)]; lim = v[2] + (v[2] - v[1]) * 14 ** 2 / (18 ** 2 - 14 ** 2); R['p11'].append([m, v, lim, count(m)]); print('p11: m =', m, ' second Chern number on 10, 14, 18 points a side', [round(x, 3) for x in v], ' continued to infinity', round(lim, 3), ' points with positive mass, with their signs', count(m), flush=True)
json.dump(R, open(sys.argv[1], 'w'))
