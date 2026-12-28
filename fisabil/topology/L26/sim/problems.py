"""problems.py OUT.json : the numbers of the problems of Lecture 26, each found a second time without its formula

p1  three dances given by a formula, number of half turns: from the crossings of the vertical line, and from the angle followed step by step
p2  a full turn that is taken off the sphere: smallest distance of the two dancers on the way
p3  two dancers on a ring whose exchange costs the angle theta: levels (theta / pi + 2 m)^2, from the matrix of the ring; heat given off by a kilogram of hydrogen whose molecules go from J = 1 to J = 0
p4  ladder of a vortex: step D^2 / E_F for the measured superconductor and for aluminium
p5  lowest level of a vortex in a disc against the height mu of the sea: at zero only for mu > 0
p6  shortest braids that lead the arrow from + Z to the six directions, with exchanges of one sense and of both
p7  six halves: one exchange between two pairs makes an entangled state (concurrence); eight halves in two groups of four: exchanges that respect the groups never do, one reading of four halves does
p8  two readings carry a half to another place: which sign it has, for all results; three such moves are the exchange
p9  exchange in seconds: error against duration, from gates.json; how small the common energy E_1 must be for a billion exchanges
p10 fifteen magic states with error eps: error of the one that comes out, from all 2^15 patterns of errors
p11 a program that reads a braid word"""
import json, os, sys
from itertools import product
import numpy as np
from dance import turns

R = {}; rng = np.random.default_rng(11); np.set_printoptions(precision=4, suppress=True)

# p1: z(s) = (1 - 2 s) + i a sin(pi q s); between s = 0 and 1 the vertical line is crossed once, at s = 1/2, at the height a sin(pi q / 2)
s = np.linspace(0, 1, 6001); R['p1'] = [[a, q, turns(1 - 2 * s + 1j * a * np.sin(np.pi * q * s)), float(np.sign(a * np.sin(np.pi * q / 2)))] for a, q in ((.5, 1), (-.5, 1), (.5, 3), (.5, 5))]; print('p1: (a, q, turns, sign of the height at the crossing)', np.round(R['p1'], 6).tolist())

# p2: circles through the point x = (1, 0, 0), cut from the ball by planes that lean over: u = 0 the equator, u = 1 the point alone
def tilt(u, s):
    m = np.array([np.sin(np.pi * u / 2), 0, np.cos(np.pi * u / 2)]); e = np.array([1., 0, 0]); c = m * m[0]; a = e - c; b = np.cross(m, a); return c[:, None] + a[:, None] * np.cos(2 * np.pi * s) + b[:, None] * np.sin(2 * np.pi * s)
L = [tilt(u, s) for u in np.linspace(0, 1, 41)]; R['p2'] = dict(shortest=float(min(np.linalg.norm(x, axis=0).min() for x in L)), longest=float(max(np.linalg.norm(x, axis=0).max() for x in L)), start=float(max(abs(x[:, 0] - [1, 0, 0]).max() + abs(x[:, -1] - [1, 0, 0]).max() for x in L)), last=float(abs(L[-1] - np.array([[1.], [0], [0]])).max()), equator=turns(L[0][0] + 1j * L[0][1]))
print('p2:', R['p2'])

# p3: relative angle alpha from 0 to pi is the whole ring for identical dancers; psi(alpha + pi) = e^{i theta} psi(alpha); H = - d^2 / d alpha^2
def ring(th, n=600):
    h = np.pi / n; H = np.zeros((n, n), complex); r = np.arange(n); H[r, r] = 2; H[r[:-1], r[1:]] = H[r[1:], r[:-1]] = -1; H[n - 1, 0] = -np.exp(1j * th); H[0, n - 1] = -np.exp(-1j * th); return np.linalg.eigvalsh(H)[:4] / h ** 2
R['p3'] = [[k, ring(k * np.pi).tolist(), sorted((k + 2 * m) ** 2 for m in range(-3, 4))[:4]] for k in (0., 1 / 3, 1.)]; [print('p3: theta = %.3f pi, levels %s, formula %s' % (k, np.round(a, 4).tolist(), np.round(b, 4).tolist())) for k, a, b in R['p3']]

J1 = 118.48677 * 100 * 6.62607015e-34 * 2.99792458e8; mole, mass = 6.02214076e23, 2.01588e-3                    # measured distance of the levels J = 1 and J = 0 of H2, in joule (Beyer et al. 2019); molar mass in kg
R['p3h'] = dict(meV=J1 / 1.602176634e-22, heat=.75 * J1 * mole / mass / 1e3); print('p3: J = 1 lies %.2f meV above J = 0; three quarters of a kilogram give off %.0f kJ' % (R['p3h']['meV'], R['p3h']['heat']))

# p4
K = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'measured.json')))['kong']; w, h = np.array(K['whole']), np.array(K['half']); st, sh = float(np.arange(4) @ w / 14), float((np.arange(5) + .5) @ h / ((np.arange(5) + .5) ** 2).sum()); KB = 8.617333e-5
R['p4'] = dict(step_whole=st, step_half=sh, sea_at_least=[h.max() ** 2 / st, h.max() ** 2 / sh], kT=KB * .55e3, aluminium=(.18 ** 2 / 11.7e3) * 1e6, aluminium_mK=.18e-3 ** 2 / 11.7 / KB * 1e3); print('p4: steps %.3f, %.3f meV; the gap is larger than the highest level %.2f meV, so E_F is above about %.1f to %.1f meV; kT = %.3f meV; aluminium: step %.2f neV = %.4f mK' % (st, sh, h.max(), *R['p4']['sea_at_least'], R['p4']['kT'], R['p4']['aluminium'], R['p4']['aluminium_mK']))

# p5: circle j = 0 with two turns of the pairs, energies in units of h^2 p0^2 / 2 m, pairing D (p_x + i p_y) / p0, disc of radius RD
import ladder as la
def lowest(mu, n=1):
    M = n + 1; l, lv = M // 2, -M // 2; k, N = la.basis(l); q, Q = la.basis(lv); r, h = la.r, la.h; u = N[:, None] * la.J(l, np.outer(k, r)); v = Q[:, None] * la.J(lv, np.outer(q, r)); w = r * h * la.prof(n)
    P = 1j / 2 * ((u * w) @ (q[:, None] * Q[:, None] * la.J(lv + 1, np.outer(q, r))).T + (k[:, None] * N[:, None] * la.J(l - 1, np.outer(k, r)) * w) @ v.T); E = np.linalg.eigvalsh(np.block([[np.diag(k * k - mu), P], [P.conj().T, np.diag(mu - q * q)]])); return float(np.sort(abs(E))[0])
R['p5'] = [[m, lowest(m)] for m in (-.6, -.4, -.2, -.1, .1, .2, .4, .6, 1.)]; print('p5: lowest level against mu:', [(m, float('%.2g' % e)) for m, e in R['p5']])

# p6: directions of the arrow; exchange 1: Y -> X -> - Y, exchange 2: Z -> Y -> - Z (turns by - 90 degrees about z and x)
T = {'1': np.array([[0, 1, 0], [-1, 0, 0], [0, 0, 1]]), '2': np.array([[1, 0, 0], [0, 0, 1], [0, -1, 0]])}; T["1'"], T["2'"] = T['1'].T, T['2'].T
def shortest(moves):
    seen = {(0, 0, 1): ''}; edge = [((0, 0, 1), [])]
    while edge:
        new = []
        for v, w in edge:
            for m in moves:
                x = tuple(int(c) for c in T[m] @ np.array(v))
                if x not in seen: seen[x] = ' '.join(w + [m]); new.append((x, w + [m]))
        edge = new
    return {''.join(('-' if c < 0 else '+') + 'XYZ'[i] for i, c in enumerate(x) if c): w for x, w in seen.items()}
R['p6'] = dict(one=shortest(['1', '2']), both=shortest(['1', '2', "1'", "2'"])); print('p6: one sense', R['p6']['one'], '; both', R['p6']['both'])

# p7: halves as matrices (Jordan and Wigner); lamps n1 n2 n3 with even sum
X, Y, Z, I2 = np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]).astype(complex), np.eye(2)
def halves(m):
    g = []
    for j in range(m):
        for P in (X, Y): x = np.eye(1); [x := np.kron(x, Z if i < j else P if i == j else I2) for i in range(m)]; g.append(x)
    return g
g = halves(3); U = [(np.eye(8) + g[k] @ g[k + 1]) / 2 ** .5 for k in range(5)]; v = np.zeros(8, complex); v[0] = 1; par = lambda k: (-1j * g[2 * k] @ g[2 * k + 1]).diagonal().real; even = [i for i in range(8) if bin(i).count('1') % 2 == 0]
def concurrence(p): return 2 * abs(p[0] * p[3] - p[1] * p[2])
two = lambda v: np.array([v[i] for i in sorted(even, key=lambda i: (i >> 2 & 1, i >> 1 & 1))]); C = [float(concurrence(two(u @ v))) for u in U]; best = two(U[1] @ v)
R['p7'] = dict(concurrence=C, state=[[float(c.real), float(c.imag)] for c in best], parity=float((-1j * g[0] @ g[1] @ (-1j * g[2] @ g[3]) @ (-1j * g[4] @ g[5])).diagonal().real[0])); print('p7: concurrence of lamps 1 and 2 after one exchange U1 .. U5:', np.round(C, 6), 'state after U2:', np.round(best, 4))
G = halves(4); W = [(np.eye(16) + G[k] @ G[k + 1]) / 2 ** .5 for k in range(7)]; code = [0, 3, 12, 15]                                     # lamps 1, 2 equal and lamps 3, 4 equal: one bit in the first four halves, one in the last four
most, kept = 0., 0
for _ in range(6000):
    u = np.eye(16, dtype=complex)
    for k in rng.integers(0, 7, rng.integers(1, 40)): u = W[k] @ u
    B = u[np.ix_(code, code)]
    if abs(B.conj().T @ B - np.eye(4)).max() < 1e-9: kept += 1; a = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2)); a /= np.linalg.norm(a, axis=1)[:, None]; most = max(most, concurrence(B @ np.kron(a[0], a[1])))
flat = np.zeros(16, complex); flat[code] = .5; Z1, Z2 = -1j * G[0] @ G[1], -1j * G[4] @ G[5]; read = []                                    # both bits lie flat; then the parity of halves 1, 2, 5, 6 is read
for s in (1, -1): x = (flat + s * Z1 @ Z2 @ flat) / 2; read.append([float(np.linalg.norm(x) ** 2), float(concurrence(x[code] / np.linalg.norm(x)))])
R['p7'].update(kept=kept, largest=float(most), read=read); print('p7: reading four halves of two flat arrows: (probability, concurrence)', np.round(read, 12).tolist()); print('p7: %d of 6000 random braids of eight halves keep the two groups; largest concurrence from product states %.1e' % (kept, most))

# p8: helpers (3, 4) read as s0, then (2, 3) read as s1: the half 2 has moved to place 4:  P23(s1) P34(s0) g2 = sign * g4 P23(s1) P34(s0)
g = halves(2); I = np.eye(4); part = lambda a, b, q: (I - 1j * q * g[a - 1] @ g[b - 1]) / 2; rows = []
for s0, s1 in product((1, -1), repeat=2):
    A = part(2, 3, s1) @ part(3, 4, s0); a, b = A @ g[1], g[3] @ A; sg = [q for q in (1, -1) if abs(a - q * b).max() < 1e-12]; rows.append([s0, s1, sg[0] if sg else 0])
three = []
for s0, s1, s2 in product((1, -1), repeat=3):                                  # readings (3,4), (1,3), (2,3), (3,4): half 1 goes to place 4, half 2 to place 1, and the first one from 4 to place 2
    A = part(3, 4, s0) @ part(2, 3, s2) @ part(1, 3, s1) @ part(3, 4, s0); three.append([s0, s1, s2] + [[q for q in (1, -1) if abs(A @ g[i] - q * g[j] @ A).max() < 1e-12][0] for i, j in ((0, 1), (1, 0))])
R['p8'] = dict(move=rows, exchange=three); print('p8: (s0, s1, sign of the half that arrives at place 4)', rows); print('p8: (s0, s1, s2, sign of half 1 at place 2, sign of half 2 at place 1)', three, '; always s1 s2 and - s1 s2:', all(a == s1 * s2 and b == -s1 * s2 for _, s1, s2, a, b in three))

# p9
F = os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), 'gates.json')
if os.path.exists(F):
    q = json.load(open(F))['speed']; hb = 6.582120e-16 / 20e-6; b = {w: min(q[w]['data'], key=lambda d: d[1]) for w in q}; R['p9'] = dict(unit_ps=hb * 1e12, best={w: [b[w][0], b[w][0] * hb * 1e6, b[w][1]] for w in b}, leak=q['8']['leak']); R['p9']['billion'] = dict(energy=1e-5 / b['14'][0], rooms=float(np.log(b['14'][0] / 1e-5)), stray=1e-3 / (b['14'][0] * hb)); print('p9: a billion exchanges with total error .1: common energy E_1 below %.1e t, distance %.1f lengths xi; exchanges in a millisecond: %.0f' % (R['p9']['billion']['energy'], R['p9']['billion']['rooms'], R['p9']['billion']['stray'])); print('p9: unit of time %.0f ps; best duration, in microseconds, error:' % (hb * 1e12), {w: '%d, %.2f, %.1e' % (v[0], v[1], v[2]) for w, v in R['p9']['best'].items()})

# p10: fifteen states are numbered by the fifteen non-zero words of four bits; a pattern of errors passes the test if its numbers add up to zero (bit by bit); it is harmful if an odd number of states is wrong
P = np.arange(2 ** 15); weight = np.array([bin(p).count('1') for p in P]); syn = np.zeros(2 ** 15, int)
for j in range(15): syn ^= np.where(P >> j & 1, j + 1, 0)
ok = syn == 0; three = int((ok & (weight == 3)).sum())
def out(e): w = e ** weight * (1 - e) ** (15 - weight); return float(w[ok].sum()), float(w[ok & (weight % 2 == 1)].sum() / w[ok].sum())
def formula(e): x = 1 - 2 * e; return (1 + 15 * x ** 8) / 16, (1 - 15 * x ** 7 + 15 * x ** 8 - x ** 15) / (2 * (1 + 15 * x ** 8))
rows = [[e, *out(e), *formula(e), 35 * e ** 3] for e in (.1, .03, .01, .001)]; e1 = out(.01)[1]; e2 = formula(e1)[1]
lo, hi = .1, .2
for _ in range(50): m = (lo + hi) / 2; lo, hi = (m, hi) if formula(m)[1] < m else (lo, m)
R['p10'] = dict(threes=three, rows=rows, levels=[.01, e1, 35 * e1 ** 3], border=lo); print('p10: %d harmful triples; (eps, share that passes, error, the same from the formula, 35 eps^3):' % three, [['%.3g' % x for x in r] for r in rows], '; from 1e-2 to %.2g to %.2g; useful below %.4f' % (e1, 35 * e1 ** 3, lo))


# p11: the program of the last problem
def braid(word, n=4):
    """word: numbers k (places k and k + 1 change counter-clockwise) or - k (clockwise). Returns for every half its place and sign"""
    at = [(j + 1, 1) for j in range(n)]                                        # at[place - 1] = (which half, sign)
    for k in word:
        i = abs(k) - 1; (a, sa), (b, sb) = at[i], at[i + 1]; at[i], at[i + 1] = ((b, sb), (a, -sa)) if k > 0 else ((b, -sb), (a, sa))
    return {h: (p + 1, s) for p, (h, s) in enumerate(at)}


def arrow(word):
    """expectation of Z after the braid, from + Z: Z' = - i g1 g2 read on the new places"""
    m = braid(word); p = lambda a, b: (m[a], m[b]); (x, sx), (y, sy) = p(1, 2); t = {(1, 2): ('Z', 1), (2, 1): ('Z', -1), (2, 3): ('X', 1), (3, 2): ('X', -1), (3, 1): ('Y', 1), (1, 3): ('Y', -1), (3, 4): ('Z', 1), (4, 3): ('Z', -1), (1, 4): ('X', 1), (4, 1): ('X', -1), (2, 4): ('Y', 1), (4, 2): ('Y', -1)}; n, s = t[(x, y)]; return ('+' if s * sx * sy > 0 else '-') + n


R['p11'] = {''.join(map(str, w)): arrow(w) for w in ([], [1], [2], [2, 2], [2, 2, 2], [1, 2], [2, 1], [1, 2, 1], [2, 1, 2], [1, 1], [1, 1, 2, 2])}; same = all(arrow(w) == ''.join(('-' if c < 0 else '+') + 'XYZ'[i] for i, c in enumerate(np.linalg.multi_dot([np.eye(3), np.eye(3)] + [T[str(k)] if k > 0 else T[str(-k) + "'"] for k in reversed(w)]) @ [0, 0, 1]) if abs(c) > .5) for w in [[int(k) * int(q) for k, q in zip(rng.integers(1, 3, m), rng.choice([-1, 1], m))] for m in rng.integers(1, 30, 400)]); R['p11_random_words_agree'] = bool(same); print('p11:', R['p11'], '; 400 random words agree with the turns of the ball:', same)
json.dump(R, open(sys.argv[1], 'w'))
