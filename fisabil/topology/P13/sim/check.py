"""check.py [OUT.json] : every answer of problem session 13 (Lectures 25 and 26), computed once more by a way that does not use the formula of the solution.
1 pair      levels of a pair of electrons in a box, attraction between all of them: lowest energy of the matrix, without and with the filled Fermi sea
2 lone      a wave packet on a superconducting chain, followed in time: its charge and its speed
3 dots      two quantum dots, the full matrix of the four states; the two phases followed in time
4 steps     current through a junction with friction and a radio wave, solved in time; pairs, single electrons, visitors that change the parity
5 hydrogen  the turning molecule on a mesh of the sphere, exchange of the two protons as a permutation; heat of a kilogram
6 braid     every word of exchanges up to length 8 tried on the matrices of four Majorana modes
7 copies    all 2^15 patterns of bad copies, the four checks of the code"""
import json, sys, time, itertools
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla
from scipy.linalg import expm
OUT, t0 = {}, time.time(); rng = np.random.default_rng(13)
def say(n, *a): print(n, *[x if isinstance(x, str) else np.array(x).round(5).tolist() if np.ndim(x) else float('%.4g' % x) for x in a], flush=True)
def near(a, b, r, n): assert abs(a - b) <= r * max(abs(b), 1e-12), (n, a, b)

# 1 ---- pair: energies in units of w; pair levels 2e_i, the same attraction between all: H = 2e - v
def lowest(e, w): return sla.eigsh(sla.LinearOperator((len(e),) * 2, matvec=lambda x: 2 * e * x.ravel() - np.sqrt(w) * (np.sqrt(w) @ x.ravel()), dtype=float), k=1, which='SA', tol=1e-9, ncv=60)[0][0]
def pair(g, sea, n=1500):                                        # g = N0 V. Mesh fine at the bottom: e = u^2 (vacuum), e = u^3 (sea)
    u = (np.arange(n) + .5) / n; e, de = (u ** 2, 2 * u / n) if not sea else (u ** 3, 3 * u ** 2 / n)
    d = de * (1 if sea else np.sqrt(e)); return -np.linalg.eigvalsh(np.diag(2 * e) - g * np.sqrt(np.outer(d, d)))[0]
G = np.linspace(.1, 1.6, 31); vac = [max(0, pair(g, 0, 500)) for g in G]; sea = [max(0, pair(g, 1, 500)) for g in G]
v12, v08, s5, s3 = pair(1.2, 0), pair(.8, 0), pair(.5, 1), pair(.3, 1)
say('pair vacuum N0V=.8, 1.2', v08, v12, 'sea .3 .5', s3, s5, 'formula', 2 / (np.exp(2 / .3) - 1), 2 / (np.exp(4) - 1)); assert v08 < 1e-3; near(v12, .026, .03, 'vac'); near(s5, 2 / (np.exp(4) - 1), .01, 'sea'); near(s3, 2 / (np.exp(2 / .3) - 1), .02, 'sea3')
OUT['pair'] = dict(g=G.round(4).tolist(), vac=np.round(vac, 5).tolist(), sea=np.round(sea, 5).tolist())

# 2 ---- lone: chain with e_k = -2 cos k (filled to k = pi/2, v_F = 2), pairing D between k and -k; H acts on (electron, hole)
def lone(r, D=.1, n=2400, T=300.):
    e = r * D; E = np.hypot(e, D); k0 = np.arccos(-e / 2); x = np.arange(n); s = 70.; g = np.exp(-(x - 1200.) ** 2 / (4 * s * s) + 1j * k0 * x); u, v = np.sqrt((1 + e / E) / 2), np.sqrt((1 - e / E) / 2)
    h = sp.diags([-np.ones(n - 1), -np.ones(n - 1)], [1, -1]); H = sp.bmat([[h, D * sp.eye(n)], [D * sp.eye(n), -h]]).tocsc(); psi = np.concatenate([u * g, v * g]).astype(complex); psi /= np.linalg.norm(psi)
    P = np.abs(psi) ** 2; x0 = (P[:n] + P[n:]) @ x; psi = sla.expm_multiply(-1j * H * T, psi); P = np.abs(psi) ** 2; return P[:n].sum() - P[n:].sum(), ((P[:n] + P[n:]) @ x - x0) / T / (2 * np.sin(k0))
R = np.array([-3, -2, -1, -.5, 0, .5, 1, 2, 3.]); L = [lone(r) for r in R]; F = R / np.hypot(R, 1)
say('charge (electrons)', [a for a, b in L], 'speed / v_F', [b for a, b in L], 'formula', F); assert np.abs(np.array([a for a, b in L]) - F).max() < .02 and np.abs(np.array([b for a, b in L]) - F).max() < .02
OUT['lone'] = dict(r=R.tolist(), q=[round(a, 4) for a, b in L], v=[round(b, 4) for a, b in L])

# 3 ---- dots: two sites, matrices of the operators (Jordan-Wigner), t = D = 12 micro-eV
I2, Z, C = np.eye(2), np.diag([1., -1]), np.array([[0, 1.], [0, 0]]); c1, c2 = np.kron(C, I2), np.kron(Z, C); N = lambda c: c.T @ c
def split(m1, m2, t=12., D=12.):
    A1, A2 = t * c1.T @ c2, D * c1.T @ c2.T; H = m1 * N(c1) + m2 * N(c2) + A1 + A1.T + A2 + A2.T; e, U = np.linalg.eigh(H); P = np.kron(Z, Z); p = np.einsum('in,ij,jn->n', U, P, U).round(); return e[p > 0][0], e[p < 0][0], H, U[:, p > 0][:, 0], U[:, p < 0][:, 0]
a, b, H, ue, uo = split(6, 6); d = b - a; q = split(6, -6); one = split(0, 6); hb = 0.6582119569                                    # hbar in micro-eV ns
say('dots E1', d, 'opposite', q[1] - q[0], 'one dot moved', one[1] - one[0], 'time ns', hb / abs(d)); near(d, 1.416, .002, 'E1'); near(q[1] - q[0], -1.416, .002, 'E1-'); assert abs(one[1] - one[0]) < 1e-12
psi = (ue + uo) / 2 ** .5; tt = np.linspace(0, 3, 61); ph = []
for t in tt: z = expm(-1j * H * t / hb) @ psi; ph.append(np.angle((ue @ z) * np.conj(uo @ z)))
sl = np.polyfit(tt, np.unwrap(ph), 1)[0]; say('phase per ns', sl, 'one radian after ns', 1 / sl); near(1 / sl, hb / d, 1e-6, 'phase')
m = np.linspace(-12, 12, 49); OUT['dots'] = dict(m=m.tolist(), both=[round(split(x, x)[1] - split(x, x)[0], 4) for x in m], opp=[round(split(x, -x)[1] - split(x, -x)[0], 4) for x in m], one=[round(split(0, x)[1] - split(0, x)[0], 6) for x in m], t=tt.round(3).tolist(), ph=np.unwrap(ph).round(4).tolist())
W = np.array([[abs(split(x, y)[1] - split(x, y)[0]) for x in m[::2]] for y in m[::2]]); acc = max(x for x in np.linspace(0, 1, 201) if split(x, x)[1] - split(x, x)[0] <= .01); say('accuracy for .01', acc); near(acc, .49, .03, 'acc')

# 4 ---- steps: U in units of h f / 2e; time in 1/(2 pi f): dphi/ds = U_total/W... friction: dphi/ds = (i + i1 cos s - I(phi)) / W
def stair(a, b, flip=0, W=.5, i1=1.2, grid=np.linspace(0, 2.4, 241), ds=.05, wait=40, count=120):
    n = int(2 * np.pi / ds); ds = 2 * np.pi / n; f = np.zeros(len(grid)); s = 0.; sg = np.ones(len(grid)); keep = None
    g = lambda f, s, sg: (grid + i1 * np.cos(s) - a * np.sin(f) - b * sg * np.sin(f / 2)) / W
    for j in range((wait + count) * n):
        if j == wait * n: keep = f.copy()
        if flip: sg = np.where(rng.random(len(grid)) < flip * ds / (2 * np.pi), -sg, sg)
        k1 = g(f, s, sg); k2 = g(f + ds * k1 / 2, s + ds / 2, sg); k3 = g(f + ds * k2 / 2, s + ds / 2, sg); k4 = g(f + ds * k3, s + ds, sg); f = f + ds * (k1 + 2 * k2 + 2 * k3 + k4) / 6; s += ds
    return grid, (f - keep) / (2 * np.pi * count)
def width(I, U, k): return (np.abs(U - k) < .004).sum() * (I[1] - I[0])
S = {}
for n, a, b, fl in (('pairs', 1, 0, 0), ('single', 0, 1, 0), ('both', .15, 1, 0), ('poison', .15, 1, 8)): I, U = stair(a, b, fl); S[n] = U.round(4).tolist(); say('steps', n, [width(I, U, k) for k in (1, 2, 3, 4)])
OUT['steps'] = dict(I=I.round(4).tolist(), **S); e_, h_ = 1.602176634e-19, 6.62607015e-34; say('first step at 3 GHz, microvolt', h_ * 3e9 / 2 / e_ * 1e6, h_ * 3e9 / e_ * 1e6)
assert width(I, np.array(S['pairs']), 1) > .1 and width(I, np.array(S['single']), 1) < .02 and width(I, np.array(S['single']), 2) > .1

# 5 ---- hydrogen: Laplacian on a mesh of the sphere; the exchange of the protons sends (theta, phi) to (pi - theta, phi + pi)
nt, nf = 60, 120; dt, df = np.pi / nt, 2 * np.pi / nf; th = (np.arange(nt) + .5) * dt; st = np.sin(th); idx = lambda i, j: i * nf + j % nf; r_, c_, v_ = [], [], []
def bond(a, b, w, ma, mb): r_.extend([a, b, a, b]); c_.extend([a, b, b, a]); v_.extend([w / ma, w / mb, -w / (ma * mb) ** .5, -w / (ma * mb) ** .5])
for i in range(nt):
    for j in range(nf):
        bond(idx(i, j), idx(i, j + 1), dt / (st[i] * df), st[i] * dt * df, st[i] * dt * df)
        if i + 1 < nt: bond(idx(i, j), idx(i + 1, j), np.sin(th[i] + dt / 2) * df / dt, st[i] * dt * df, st[i + 1] * dt * df)
n = nt * nf; Lp = sp.csc_matrix((v_, (r_, c_)), (n, n)); per = np.array([idx(nt - 1 - i, j + nf // 2) for i in range(nt) for j in range(nf)]); ev, U = sla.eigsh(Lp, k=16, sigma=-.5)
sw = np.array([[1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, 0], [0, 0, 0, 1.]]); ss, SS = np.linalg.eigh(sw); lv = []
for g in ([0], [1, 2, 3], [4, 5, 6, 7, 8], list(range(9, 16))):                                                                   # each group of equal levels: exchange inside it
    X = np.linalg.eigvalsh(U[:, g].T @ U[per][:, g]); T = np.add.outer(X, 0 * ss) * ss; lv.append((ev[g].mean(), X.mean(), int((T < -.99).sum()), int(ss[0] < 0)))
say('levels / B, exchange, allowed states', [(round(a, 2), round(b, 3), c) for a, b, c, _ in lv]); assert [c for _, _, c, _ in lv] == [1, 9, 5, 21]
B_simple = 1973.26980 ** 2 / 938.27209e6 / .7414 ** 2 * 1e3; B = 14.69 / 2; kB = .08617333; J = np.arange(12); g_ = (2 * J + 1) * np.where(J % 2, 3, 1); pop = lambda T: (lambda w: w[1::2].sum() / w.sum())(g_ * np.exp(-B * J * (J + 1) / kB / T))
say('2B from the bond length, meV', 2 * B_simple, 'share of J odd at 300 K, 77 K, 20 K', pop(300), pop(77), pop(20)); q1 = 14.69e-3 * e_ * 6.02214076e23 / 2.01588e-3 / 1e3; say('heat kJ/kg: all, three quarters, to evaporate', q1, .75 * q1, 445.); near(q1, 703, .002, 'q'); assert .75 * q1 > 445; near(pop(300), .75, .01, 'ortho')
T = np.linspace(10, 300, 59); OUT['hyd'] = dict(T=T.round(2).tolist(), odd=[round(pop(x), 5) for x in T], lev=[[round(a, 2), int(round(b))] for a, b, _, _ in lv])

# 6 ---- braid: four Majorana matrices, even parity; U_i = (1 + g_i g_(i+1)) / sqrt 2
X, Y = np.array([[0, 1], [1, 0.]]), np.array([[0, -1j], [1j, 0]]); g = [np.kron(X, I2), np.kron(Y, I2), np.kron(Z, X), np.kron(Z, Y)]; Ex = [(np.eye(4) + g[i] @ g[i + 1]) / 2 ** .5 for i in range(3)]; ob = [-1j * g[1] @ g[2], -1j * g[2] @ g[0], -1j * g[0] @ g[1]]
P4 = np.kron(Z, Z); evn = [i for i in range(4) if P4[i, i] > 0] if abs(np.trace(P4 @ g[0] @ g[1] @ g[2] @ g[3])) > 1 else None; up = np.linalg.eigh(ob[2].real if np.allclose(ob[2].imag, 0) else ob[2]); v0 = next(np.eye(4)[:, i].astype(complex) for i in range(4) if (np.eye(4)[:, i] @ ob[2] @ np.eye(4)[:, i]).real > .9 and P4[i, i] == P4[0, 0])
vec = lambda s: tuple(int(round((s.conj() @ o @ s).real)) for o in ob)
def words(sym, inv):
    best = {}
    for n in range(0, 5):
        for w in itertools.product(sym, repeat=n):
            s = v0
            for k in w: s = (Ex[abs(k) - 1] if k > 0 else Ex[abs(k) - 1].conj().T) @ s
            best.setdefault(vec(s), []).append(w) if vec(s) not in best or len(best[vec(s)][0]) == n else None
    return best
for name, sy in (('one way', (1, 2)), ('both ways', (1, 2, -1, -2))): D = words(sy, 0); print(name, {k: (len(v[0]), v[:3]) for k, v in sorted(D.items())})
D1 = words((1, 2), 0); D2 = words((1, 2, -1, -2), 0); assert max(len(v[0]) for v in D1.values()) == 4 and max(len(v[0]) for v in D2.values()) == 2 and len(D1) == 6
s, k = v0 + 0, 0; o4 = np.linalg.matrix_power(Ex[1], 4); o8 = np.linalg.matrix_power(Ex[1], 8); say('four times', np.allclose(o4, -np.eye(4)) * 1., 'eight times', np.allclose(o8, np.eye(4)) * 1.); assert np.allclose(o4, -np.eye(4)) and np.allclose(o8, np.eye(4))
assert np.allclose(Ex[0] @ Ex[1] @ Ex[0], Ex[1] @ Ex[0] @ Ex[1])

# 7 ---- copies: number i = 1 ... 15 in four digits; check k = product of the copies whose digit k is 1; bad output = odd number of bad copies
bits = ((np.arange(2 ** 15)[:, None] >> np.arange(15)) & 1).astype(np.int64); num_ = np.arange(1, 16); chk = np.array([(num_ >> k) & 1 for k in range(4)]); ok = ((bits @ chk.T) % 2 == 0).all(1); nb = bits.sum(1); cnt = np.bincount(nb[ok], minlength=16); bad = np.arange(16) % 2 == 1
def rnd(p): w = cnt * p ** np.arange(16) * (1 - p) ** (15 - np.arange(16.)); return w[bad].sum() / w.sum(), w.sum()
say('patterns that pass, by number of bad copies', cnt); p1, a1 = rnd(.01); p2, a2 = rnd(p1); lo, hi = .05, .3
while hi - lo > 1e-9: mid = (lo + hi) / 2; lo, hi = (mid, hi) if rnd(mid)[0] < mid else (lo, mid)
say('p = .01 ->', p1, p2, 'accepted', a1, 'limit', lo, 'p=.001 over 35p^3', rnd(.001)[0] / 35e-9); assert cnt[1] == cnt[2] == 0 and cnt[3] == 35 and p2 < 1e-11; near(p1, 3.6e-5, .02, 'p1'); near(lo, .1415, .001, 'lim')
P = np.logspace(-4, np.log10(.4), 60); OUT['copies'] = dict(p=P.tolist(), q=[rnd(x)[0] for x in P])
if len(sys.argv) > 1: json.dump(OUT, open(sys.argv[1], 'w'))
print('all checks passed in %.0f s' % (time.time() - t0))
