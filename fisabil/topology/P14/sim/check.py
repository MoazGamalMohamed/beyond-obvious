"""check.py [OUT.json] : every answer of problem session 14 (Lectures 27 and 28), computed once more by a way that does not use the formula of the solution.
1 push     two levels of a real matrix that gets small random additions: average change of their distance, for the three kinds of symmetry
2 field    nine spins in a ring with random fields: ratio of neighbouring distances in the spectrum
3 even     Chern number of random sheets with singlet and with triplet pairs, from the states on a mesh
4 cones    all masses that time reversal allows for w cones, found by solving the conditions; how many cones stay without a gap
5 corner   hexagonal plates of two kinds: charge near one corner, counted from the electron density
6 glide    random crystals with glide reflection and time reversal: is there a gap after 6 and after 8 levels
7 card     three sheets with a quarter turn: Chern number from the whole zone, rotation eigenvalues at three points"""
import json, sys, time
import numpy as np
from scipy.optimize import minimize, minimize_scalar
from scipy.linalg import null_space
OUT, t0 = {}, time.time(); rng = np.random.default_rng(14)
s0, sx, sy, sz = np.eye(2), np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1., -1]).astype(complex); S = [sx, sy, sz]
def say(n, *a): print(n, *[x if isinstance(x, str) else np.array(x).round(4).tolist() if np.ndim(x) else float('%.4g' % x) for x in a], '| %.0f s' % (time.time() - t0), flush=True)

# 1 ---- push: H = diag(+rho, -rho), plus a random matrix of the same symmetry (real; complex; quaternion = pairs of levels)
def push(kind, rho, dl=.05, n=40000):
    a = rng.normal(size=(n, 5)) * dl; g = [np.kron(sz, s0), np.kron(sx, s0), np.kron(sy, sx), np.kron(sy, sy), np.kron(sy, sz)]; m = {1: 2, 2: 3, 4: 5}[kind]
    if kind == 1: G = [sz, sx]
    elif kind == 2: G = [sz, sx, sy]
    else: G = g
    A = np.einsum('ni,ijk->njk', a[:, :m], np.array(G)); H0 = rho * G[0]; f = lambda s: np.linalg.eigvalsh(H0 + s * A)[:, -1]; return ((f(1) + f(-1)) / 2 - rho)          # +A and -A together: the part of first order cancels
RH = np.array([.6, .8, 1., 1.3, 1.7, 2.2]); OUT['push'] = dict(rho=RH.tolist())
for k, nm in ((1, 'real'), (2, 'complex'), (4, 'pairs')): v = [push(k, r) for r in RH]; m = [x.mean() / .05 ** 2 for x in v]; OUT['push'][nm] = np.round(m, 4).tolist(); c = np.mean(np.array(m) * 2 * RH); say('push', nm, 'times 2 rho / delta^2', c); assert abs(c - k) < .03 * k

# 2 ---- field: H = sum J_a s_a s_a (random signs and sizes) + fields; r = smaller / larger of two neighbouring distances
def spins(n, field, real, disorder=1.):
    D = 2 ** n; H = np.zeros((D, D), complex); st = np.arange(D); bit = lambda j: 1 - 2 * ((st >> j) & 1)
    def add(ops, c):                                              # product of single-spin matrices, acting on basis states
        t, ph = st.copy(), np.full(D, c, complex)
        for j, o in ops:
            if o == 2: ph = ph * bit(j)
            else: ph = ph * (1 if o == 0 else 1j * bit(j)); t = t ^ (1 << j)
        H[t, st] += ph
    for j in range(n):
        for o in range(3): add([(j, o), ((j + 1) % n, o)], rng.normal())
        for o in ((0, 2) if real else (0, 1, 2)):
            if field: add([(j, o)], rng.normal() * field)
    if not field:                                                 # coupling without any symmetry of rotation, still even in the spins
        for j in range(n):
            for o in range(3):
                for q in range(3):
                    if o != q: add([(j, o), ((j + 1) % n, q)], rng.normal())
    return H
def ratio(H, pairs):
    e = np.linalg.eigvalsh(H); e = e[::2] if pairs else e; n = len(e); d = np.diff(e[n // 4:3 * n // 4]); return np.minimum(d[1:], d[:-1]) / np.maximum(d[1:], d[:-1])
SP = []
for f, real, pairs, nm, want in ((1., True, False, 'field in the plane xz', .531), (1., False, False, 'field in three directions', .600), (0, False, True, 'no field', .674)):
    r = np.concatenate([ratio(spins(9, f, real), pairs) for _ in range(70 if not pairs else 60)]); m, er = r.mean(), r.std() / len(r) ** .5; SP.append([round(m, 4), round(er, 4)]); say('ratio', nm, m, 'error', er, 'expected', want); assert abs(m - want) < 4 * er + .004
OUT['field'] = SP

# 3 ---- even: H = d(k).tau; Chern number of the lower level from the phases round the little squares of a mesh
def low(d): n = np.linalg.norm(d, axis=-1); u = np.stack([d[..., 2] - n, d[..., 0] + 1j * d[..., 1]], -1); v = np.stack([-(d[..., 0] - 1j * d[..., 1]), n + d[..., 2]], -1); w = np.where((d[..., 2] > 0)[..., None], v, u); return w / np.linalg.norm(w, axis=-1, keepdims=True)
def chern(d):
    u = low(d); L = lambda a, b: (a.conj() * b).sum(-1); ux, uy, uxy = np.roll(u, -1, 0), np.roll(u, -1, 1), np.roll(np.roll(u, -1, 0), -1, 1); return int(round(np.angle(L(u, ux) * L(ux, uxy) * L(uxy, uy) * L(uy, u)).sum() / -2 / np.pi))           # minus: connection A = i <u|du>
N = 48; k1 = 2 * np.pi * np.arange(N) / N; KX, KY = np.meshgrid(k1, k1, indexing='ij'); HR = [(a, b) for a in range(3) for b in range(-2, 3) if (a, b) > (0, 0)]
def wave(even): z = rng.normal(size=len(HR)) / np.array([a * a + b * b for a, b in HR]) ** .7; return sum(c * (np.cos if even else np.sin)(a * KX + b * KY) for c, (a, b) in zip(z, HR)) + (rng.normal() * .7 if even else 0)
def sheet(singlet):
    while True:
        d = np.stack([wave(singlet), wave(singlet), wave(True)], -1)
        if np.linalg.norm(d, axis=-1).min() > .12: return d
C2 = [chern(sheet(True)) for _ in range(300)]; tr = []
for _ in range(300): d = sheet(False); h = N // 2; up = sum(d[i, j, 2] > 0 for i in (0, h) for j in (0, h)); tr.append((chern(d), up))
say('singlet Chern numbers', dict(zip(*np.unique(C2, return_counts=True))).__repr__(), 'triplet', dict(zip(*np.unique([c for c, _ in tr], return_counts=True))).__repr__()); assert all(c % 2 == 0 for c in C2) and any(C2) and all((c - u) % 2 == 0 for c, u in tr) and any(c % 2 for c, _ in tr)
g = range(-6, 7); OUT['even'] = dict(c=[int(c) for c in g], single=[C2.count(c) for c in g], triple=[[c for c, _ in tr].count(c) for c in g])

# 4 ---- cones: unknown hermitian mass Q (2w x 2w): anticommutes with both speed matrices, unchanged by time reversal; then the smallest gap
def left(w):
    n = 2 * w; X, Y, T = np.kron(np.eye(w), sx), np.kron(np.eye(w), sy), np.kron(np.eye(w), 1j * sy); I = np.eye(n)
    B = []                                                        # real unknowns: Q = sum of hermitian basis matrices
    for i in range(n):
        for j in range(i, n):
            E = np.zeros((n, n), complex); E[i, j] = E[j, i] = 1; B.append(E)
            if i != j: E = np.zeros((n, n), complex); E[i, j], E[j, i] = 1j, -1j; B.append(E)
    row = lambda Q: np.concatenate([(R := np.concatenate([(Q @ X + X @ Q).ravel(), (Q @ Y + Y @ Q).ravel(), (T @ Q.conj() - Q @ T).ravel()])).real, R.imag]); V = null_space(np.array([row(Q) for Q in B]).T)
    if V.shape[1] == 0: Q = np.zeros((n, n))
    else: Q = np.tensordot(V @ rng.normal(size=V.shape[1]), np.array(B), 1)
    ev = np.sort(np.abs(np.linalg.eigvalsh(Q))); return V.shape[1], int((ev < 1e-9).sum()) // 2, ev[::2]
c = [left(w) for w in range(1, 7)]; say('masses allowed', [a for a, _, _ in c], 'cones left', [b for _, b, _ in c]); assert [b for _, b, _ in c] == [1, 0, 1, 0, 1, 0] and [a for a, _, _ in c] == [0, 1, 3, 6, 10, 15]; OUT['cones'] = [b for _, b, _ in c]

# 5 ---- corner: hexagonal plate made of cells with six places each; charge = ions - electrons, all levels below the corner levels filled
def plate(kind, L=5, g=.25, w=0.):
    a1, a2 = np.array([1., 0]), np.array([.5, 3 ** .5 / 2]); D = [(1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1)]                     # six neighbours, 60 degrees apart
    C = [(i, j) for i in range(-L, L + 1) for j in range(-L, L + 1) if abs(i + j) <= L]; ix = {c: n for n, c in enumerate(C)}; n = 6 * len(C); H = np.zeros((n, n)); add = lambda a, b, t: (H.__setitem__((a, b), H[a, b] + t), H.__setitem__((b, a), H[b, a] + t))
    for (i, j), c in ix.items():
        for m in range(6):
            add(6 * c + m, 6 * c + (m + 1) % 6, -g)
            if kind == 'sides': q = [(D[m], (m + 3) % 6)] if m < 3 else []                      # place m looks at the neighbour m: pairs
            else: q = [(D[m], (m + 2) % 6), (D[(m + 1) % 6], (m + 4) % 6)]                      # place m sits at the corner between neighbours m and m+1: triangles
            for d, k in q:
                o = ix.get((i + d[0], j + d[1]))
                if o is not None: add(6 * c + m, 6 * o + k, -1. if kind == 'sides' else -.5)     # every bond of a triangle is met twice
    turn = lambda i, j: (-j, i + j); R = np.zeros(n, int)                                       # one sixth of a turn
    for (i, j), c in ix.items():
        for m in range(6): R[6 * c + m] = 6 * ix[turn(i, j)] + (m + 1) % 6
    assert np.allclose(H[np.ix_(R, R)], H)
    if w:                                                                                       # random energies and couplings that keep the symmetry
        V = np.where(H != 0, rng.normal(size=(n, n)), 0) + np.diag(rng.normal(size=n)); V = V + V.T; X = V.copy(); P = np.arange(n)
        for _ in range(5): P = R[P]; X += V[np.ix_(P, P)]
        H = H + w * X / 6
    first = 0 if kind == "sides" else np.pi / 6
    pos = np.array([i * a1 + j * a2 + .33 * np.array([np.cos(np.pi / 3 * m + first), np.sin(np.pi / 3 * m + first)]) for i, j in C for m in range(6)]); return H, pos, len(C)
CO = {}
for kind, ion in (('sides', 3), ('corners', 2)):
    for w in (0., .15):
        H, pos, nc = plate(kind, w=w); e, v = np.linalg.eigh(H); n0 = ion * nc; around = e[n0 - 14:n0 + 14]; cut = n0 - 14 + int(np.argmax([np.diff(e)[k] if n0 - 14 <= k <= n0 - 1 else 0 for k in range(n0 - 14, n0)])) + 1
        q = ion / 6 - (v[:, :cut] ** 2).sum(1); r = np.linalg.norm(pos - np.array([5, 0]), axis=1); near = [float(q[r < s].sum()) for s in (1.6, 2.6)]; say('corner', kind, 'disorder', w, 'cells', nc, 'missing', str(n0 - cut), 'gap', np.diff(e)[cut - 1], 'charge near one corner', near, 'middle', float(np.abs(q[np.linalg.norm(pos, axis=1) < 2]).max()))
        if w == 0: CO[kind] = dict(p=n0 - cut, q=round(near[1], 4), pos=pos.round(2).tolist(), c=q.round(3).tolist(), e=e.round(3).tolist(), n0=n0, cut=cut)
OUT['corner'] = CO

# 6 ---- glide: a chain of half cells; one step = half a cell + mirror (i s_z); three orbitals and two spins on each place: 12 levels, all hoppings random
def crystal(no=3, far=3):
    M = np.kron(np.eye(no), 1j * sz); T = np.kron(np.eye(no), 1j * sy); hop = []
    for d in range(far + 1):
        h = rng.normal(size=(2 * no,) * 2) + 1j * rng.normal(size=(2 * no,) * 2); h = (h + T @ h.conj() @ T.T) / 2 * (1 if d == 0 else .22 / d); h = (h + h.conj().T) / 2 if d == 0 else h
        hop.append([h, M @ h @ M.conj().T])
    def H(k):
        n = 2 * no; O = np.zeros((2 * n, 2 * n), complex)
        for d, two in enumerate(hop):
            for a in (0, 1): b = (a + d) % 2; X = two[a] * np.exp(1j * k * d / 2); O[b * n:(b + 1) * n, a * n:(a + 1) * n] += X if d else X / 1; O[a * n:(a + 1) * n, b * n:(b + 1) * n] += X.conj().T if d else 0
        return O
    return H
def closest(H, m, n=121):
    ks = np.linspace(0, np.pi, n); g = [(lambda e: e[m] - e[m - 1])(np.linalg.eigvalsh(H(k))) for k in ks]; b = []
    for i in np.argsort(g)[:5]: r = minimize_scalar(lambda k: (lambda e: e[m] - e[m - 1])(np.linalg.eigvalsh(H(k))), bounds=(max(0, ks[i] - .04), min(np.pi, ks[i] + .04)), method='bounded', options=dict(xatol=1e-11)); b.append(r.fun)
    return min(b + g)
W = [crystal() for _ in range(24)]; g6, g8 = [closest(h, 6) for h in W], [closest(h, 8, 61) for h in W]; big = sum(x > .05 for x in g8); say("largest gap after 6 levels", max(g6), "gap after 8 levels in", str(big), "of 24 crystals, largest", max(g8)); assert max(g6) < 1e-5 and big > 12
best = max(range(24), key=lambda i: g8[i]); ks = np.linspace(-np.pi, np.pi, 121); E = np.array([np.linalg.eigvalsh(W[best](k)) for k in ks]); OUT['glide'] = dict(n8=big, k=ks.round(4).tolist(), E=E[:, :12].round(3).T.tolist(), g8=round(g8[best], 3))

# 7 ---- card: d_x + i d_y = (sin kx + i sin ky)^n or its conjugate, d_z changes its sign only at the corner M of the zone
def turn(n, k): f = (np.sin(k[0]) + 1j * np.sin(k[1])); f = f ** n if n > 0 else np.conj(f) ** -n; return np.array([f.real, f.imag, -.7 - .5 * np.cos(k[0]) - .5 * np.cos(k[1])])
CARD = []
for n in (1, 5, -3):
    N7 = 160; q = 2 * np.pi * np.arange(N7) / N7; X, Y = np.meshgrid(q, q, indexing='ij'); d = np.moveaxis(turn(n, (X, Y)), 0, -1); C = chern(d); f = np.exp(1j * np.pi / 2 * n); R4 = np.diag([1, f]); ks = {'G': (0, 0), 'M': (np.pi, np.pi), 'X': (np.pi, 0)}
    k = rng.uniform(-3, 3, 2); ham = lambda k: sum(a * b for a, b in zip(turn(n, k), S)); assert np.allclose(R4 @ ham(k) @ R4.conj().T, ham((-k[1], k[0])))
    ev = {}
    for nm, p in ks.items(): u = np.linalg.eigh(ham(p))[1][:, 0]; U = R4 if nm != 'X' else R4 @ R4; ev[nm] = complex(np.round(u.conj() @ U @ u, 6))
    rule = ev['G'] * ev['M'] / ev['X']; assert abs(rule - 1j ** (C % 4)) < 1e-6 and abs(rule - 1j) < 1e-6; CARD.append([n, C, str(ev)]); say('power', str(n), 'Chern', C, str(ev), 'rule', str(rule), 'i^C', str(np.round(1j ** (C % 4), 6)))
OUT['card'] = [[int(a), int(b)] for a, b, _ in CARD]
if len(sys.argv) > 1: json.dump(OUT, open(sys.argv[1], "w"), default=int)
print('all checks passed in %.0f s' % (time.time() - t0))
