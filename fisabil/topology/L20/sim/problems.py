"""problems.py OUT.json: the theorems of the notes and the numbers in the answers of the problems, checked with random numbers and, for the real sandwich, with the m and v of well.py.

needles   covered share inside a circle and the Chern number:  Q(K) = [ (m + b K^2) / E(K) - sgn m ] / 2  against a sum over small tiles
edge      the wave  chi (exp(-L1 y) - exp(-L2 y))  put into the equation, also with the common term; every other pair of dying waves fails to vanish at the edge
line      a mass that changes its sign from place to place, together with a common shift proportional to it: speed v sqrt(1 - a^2), against plane waves that know no formula
ring      N wires, any two of them carry the current, any stretch is measured: Kirchhoff's equations against p (N - p) / N, q (N - p) / N and q p / N
answers   the numbers of the eight problems"""
import json, sys, numpy as np, well
rng = np.random.default_rng(20); say = lambda *a: print(*a, flush=True); out = {}; b0 = 68.6; SX, SY, SZ, S0 = np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1. + 0j, -1]), np.eye(2)
d3 = lambda x, y, m, b, v: np.array([v * x, -v * y, m + b * (x * x + y * y)]); Qf = lambda K, m, b, v: ((m + b * K * K) / np.sqrt((m + b * K * K) ** 2 + (v * K) ** 2) - np.sign(m)) / 2


def tiles(m, b, v, K, nr=160, nf=64):
    """share of the sphere covered by the needles of the lower level inside the circle K: the area of the triangles on the sphere, tile by tile (the lower level carries d / (2 |d|^3))"""
    r, f = K * np.linspace(0, 1, nr + 1), np.linspace(0, 2 * np.pi, nf + 1); R, F = np.meshgrid(r, f, indexing='ij'); d = d3(R * np.cos(F), R * np.sin(F), m, b, v); d = d / np.linalg.norm(d, axis=0)
    def tri(a, b_, c): return 2 * np.arctan2((a * np.cross(b_, c, axis=0)).sum(0), 1 + (a * b_).sum(0) + (b_ * c).sum(0) + (c * a).sum(0))
    p, q, s, t = d[:, :-1, :-1], d[:, 1:, :-1], d[:, 1:, 1:], d[:, :-1, 1:]; return float((tri(p, q, s) + tri(p, s, t)).sum() / 4 / np.pi)


w = 0.; c = 0
for _ in range(40):
    m, b, v = rng.uniform(.2, 1.5) * rng.choice([-1, 1]), rng.uniform(.3, 1.5) * rng.choice([-1, 1]), rng.uniform(.5, 1.5); K = rng.uniform(.5, 2.5); w = max(w, abs(tiles(m, b, v, K) - Qf(K, m, b, v))); c += abs(Qf(1e6, m, b, v) - (np.sign(b) - np.sign(m)) / 2) > 1e-5
out['needles'] = dict(worst=w, wrong=int(c)); say('covered share, 40 random needle fields: largest distance from the formula %.1e;  whole plane against (sgn b - sgn m)/2: %d wrong' % (w, c))

w = 0.; bad = 1.
for _ in range(200):
    b, v = rng.uniform(.5, 2), rng.uniform(.5, 2); D = rng.uniform(-.9, .9) * b; m = -rng.uniform(.05, .9) * b * .5; k = rng.uniform(-.3, .3); C0 = rng.normal()
    r = -np.sqrt((b - D) / (b + D)); c = np.sqrt(b * b - D * D); E = C0 + m * D / b - v * k * c / b; P = -((b - D) * k * k + m + C0 - E + r * v * k) / (b - D); S = v / c; L = np.roots([1, -S, P])                              # the two values L1, L2: sum v / sqrt(b^2 - D^2)
    if min(L.real) <= 0: continue
    chi = np.array([1, r], complex); H = lambda l: (C0 - D * (k * k - l * l)) * S0 + (m + b * (k * k - l * l)) * SZ + v * k * SX - 1j * v * l * SY            # d/dy -> -l
    w = max(w, max(np.abs(H(l) @ chi - E * chi).max() for l in L)); e2 = E + rng.uniform(.05, .3) * abs(m) * rng.choice([-1, 1])                          # another energy: the two dying waves have different columns
    co = np.poly1d([1.]); a11 = np.poly1d([-(b - D), 0, C0 - D * k * k + m + b * k * k - e2]); a22 = np.poly1d([b + D, 0, C0 - D * k * k - m - b * k * k - e2]); o12, o21 = np.poly1d([-v, v * k]), np.poly1d([v, v * k]); z = (a11 * a22 - o12 * o21).roots; z = z[z.real > 1e-9]
    if len(z) == 2: X = [np.array([-o12(l), a11(l)]) for l in z]; X = [x / np.linalg.norm(x) for x in X]; bad = min(bad, abs(X[0][0] * X[1][1] - X[0][1] * X[1][0]))
out['edge'] = dict(worst=float(w), other=float(bad)); say('street on the edge, 200 random crystals (also with the common term): largest rest of the equation %.1e;  at other energies the two dying waves never have the same column (smallest determinant %.1e)' % (w, bad))


def mass_line(alpha, v=1., m0=1., W=40., soft=1.5, n=200, ks=(-.2, -.1, .1, .2)):
    q = 2 * np.pi * np.arange(-(n // 2), n // 2 + 1) / W; N = 4 * n; y = np.arange(N) * W / N; m = m0 * (np.tanh((y - W / 4) / soft) - np.tanh((y - 3 * W / 4) / soft) - 1); f = np.fft.fft(m) / N; M = f[np.subtract.outer(np.arange(n + 1), np.arange(n + 1)) % N]; r = []
    for k in ks:
        H = np.kron(M, SZ + alpha * S0) + np.kron(np.eye(n + 1), v * k * SX) - np.kron(np.diag(v * q), SY); e, u = np.linalg.eigh(H); p = abs(np.exp(1j * np.outer(y, q)) @ u[:, :].reshape(n + 1, 2, -1).transpose(1, 0, 2)) ** 2; p = p.sum(0); p /= p.sum(0); near = p[abs(y - W / 4) < 4 * soft].sum(0)
        i = np.argmax(near - 3 * abs(e) / m0 * (near > 0)); r.append(e[i])
    return np.polyfit(ks, r, 1)[0]


r = [(a, mass_line(a), np.sqrt(1 - a * a)) for a in (0., .3, .586)]; out['line'] = [[float(x) for x in q] for q in r]; say('street on a line where the mass passes zero: tilt a, speed from plane waves, v sqrt(1 - a^2):', [tuple(round(float(x), 4) for x in q) for q in r])


def ring(N, a, b, x=None, one_way=False):
    """N wires on a ring, resistor x[i] between wire i and i + 1 (one_way: a Hall street instead); current 1 in at a, out at b; voltages"""
    x = np.ones(N) if x is None else np.array(x, float); G = np.zeros((N, N))
    for i in range(N):
        j = (i + 1) % N
        if one_way: G[j, j] += 1; G[j, i] -= 1
        else: g = 1 / x[i]; G[i, i] += g; G[j, j] += g; G[i, j] -= g; G[j, i] -= g
    I = np.zeros(N); I[a], I[b] = 1, -1; k = [i for i in range(N) if i != b]; V = np.zeros(N); V[k] = np.linalg.solve(G[np.ix_(k, k)], I[k]); return V


w = 0.
for _ in range(300):
    N = int(rng.integers(3, 13)); p = int(rng.integers(1, N)); V = ring(N, 0, p); i, j = sorted(rng.choice(p + 1, 2, replace=False)); w = max(w, abs(V[0] - V[p] - p * (N - p) / N), abs(V[i] - V[j] - (j - i) * (N - p) / N))
    if N - p > 1: i, j = sorted(rng.choice(np.arange(p, N), 2, replace=False)); w = max(w, abs(V[j] - V[i] - (j - i) * p / N))
h = ring(6, 0, 3, one_way=True); out['ring'] = dict(worst=float(w), hall=h.tolist()); say('ring of N wires, 300 random cases: largest distance from the formulas %.1e;  Hall street, six wires, voltages:' % w, h.round(3).tolist())

A = {}; p1, p2 = well.pair(55.), well.pair(73.); m1, v1, m2, v2 = p1['M'], p1['A'], p2['M'], p2['A']; A['1'] = dict(m55=m1, m73=m2, straight=float(5.5 + 1.8 * m1 / (m1 - m2)), true=float(well.crossing() / 10))
K = np.sqrt(m1 / b0); A['3'] = dict(K=float(K * 10), Q=float(Qf(K, m1, b0, v1)), form=float((1 / np.sqrt(1 + v1 * v1 / (4 * m1 * b0)) - 1) / 2), far=float(Qf(.12, m1, b0, v1)))
s = np.sqrt(v2 * v2 + 4 * m2 * b0); L1, L2 = (v2 + s) / (2 * b0), (v2 - s) / (2 * b0); y = np.linspace(0, 4000, 400001); f = (np.exp(-L2 * y) - np.exp(-L1 * y)) ** 2; A['4'] = dict(one=float(.1 / L1), two=float(.1 / L2), short=float(.1 * v2 / abs(m2)), top=float(.1 * np.log(L1 / L2) / (L1 - L2)), top_num=float(.1 * y[f.argmax()]), mean=float(.1 * (f * y).sum() / f.sum()), mean_form=float(.1 * ((1 / L1 + 1 / L2) / 2 + 1 / (L1 + L2))))
ke = np.sqrt(-m2 / b0); A['5'] = dict(k=float(ke * 10), E=float(1e3 * v2 * ke), gap=float(-1e3 * m2))
V = lambda x: ring(6, 0, 3, x=[1, x, 1, 1, 1, 1]); A['6'] = {str(x): [float(V(x)[1] - V(x)[2]), float(3 * x / (5 + x)), float(V(x)[5] - V(x)[4]), float((2 + x) / (5 + x))] for x in (1, 2, 4)}
A['7'] = dict(width=float(.1 * v2 / abs(m2)))
kB = 8.617333e-5; amp = 4 * abs(m2) * (L1 + L2) / (L1 - L2); A['8'] = dict(amp=float(1e3 * amp), W={str(T): float(.1 * np.log(amp / (kB * T)) / L2) for T in (.03, 1, 4.2)}, half=float(.1 * np.log(2) / L2))
R = 1 / .3; A['long'] = dict(lam=[float(20 / (2 * r - 1)) for r in (R, 1e5 / 25812.807)]); out['answers'] = A
for k, x in A.items(): say('problem', k, {i: (round(z, 4) if isinstance(z, float) else z) for i, z in x.items()})
json.dump(out, open(sys.argv[1], 'w')); say('done')
