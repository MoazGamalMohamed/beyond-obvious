"""check.py [OUT.json]: every answer of problem session 11 (Lectures 21 and 22), computed once more by a way that does not use the formula of the solution.
The files beside it hold the materials: model.py and flow.py (the sheets of Lecture 21 and the count of their packets), crystal.py (the crystals of Lecture 22).

1 tube      a sheet rolled into a tube, a flux from zero to half a quantum: lines at its end, for two materials and many ends drawn at random
2 cross     two lines with different speeds that a bridge joins: share that gets through, Schroedinger's equation step by step
3 sandwich  two sheets that are both even, and a bridge between them that grows: gap, count, lines of the edge
4 signs     all 256 patterns of eight signs; and random crystals, signs against the packets of six slices
5 contour   a crystal whose face shows two loops: slab of the whole crystal, Fermi contour, six slices, eight signs
6 turns     rough potential on a face: Boltzmann's equation on the Fermi circle, with and without the locked spin
7 star      every matrix up to the third power of the momentum that the face of Bi2Te3 allows, found by linear algebra; and the contour"""
import json, sys, time, numpy as np
from math import pi, sqrt
from scipy.linalg import expm, null_space
import flow, model, crystal
t0 = time.time(); out = {}
def say(what, value, formula=None): print(f'{what}:', np.round(value, 4).tolist() if np.ndim(value) else f'{value:.4g}', '' if formula is None else f'| solution {np.round(formula, 4).tolist() if np.ndim(formula) else format(formula, ".4g")}', flush=True)
g = np.random.default_rng(11); R = lambda x, n=4: np.round(x, n).tolist()

# 1. the tube: the flux f (in quanta h/e) turns the momentum round the tube, k = 2 pi f, for a tube of one big cell
W = 18
def middle(h):
    G = 2 * pi * np.arange(24) / 24; E = np.linalg.eigvalsh(model.bloch(h, G[:, None], G[None, :])); n = E.shape[-1] // 2; return E[..., n - 1].max(), E[..., n].min()
def end(h, F, mu, on):
    """how often a line of the upper end passes the energy mu while the flux grows: the charge of the filled states near this end jumps by one each time"""
    q = next(iter(h.values())).shape[0]; Q = []
    for f in F: e, v = np.linalg.eigh(model.strip(h, 2 * pi * f, W, on)); Q.append((abs(v[:W * q // 2, e < mu]) ** 2).sum())
    return int(np.rint(abs(np.diff(Q))).sum())
def lines(h, F, on):
    """states of the upper end inside the gap: [flux, energy]"""
    q = next(iter(h.values())).shape[0]; lo, hi = middle(h); P = []
    for f in F:
        e, v = np.linalg.eigh(model.strip(h, 2 * pi * f, W, on)); u = (abs(v) ** 2).reshape(W, q, -1).sum(1)[:5].sum(0); P += [[round(float(f), 4), round(float((x - lo) / (hi - lo)), 4)] for x, s in zip(e, u) if s > .6 and lo < x < hi]
    return P
tube = {}
for name, h in (('odd', flow.odd()), ('even', flow.even_())):
    q = next(iter(h.values())).shape[0]; lo, hi = middle(h); C = []
    for s in range(12):
        on = {i: (lambda x: (x + x.conj().T) / 2)(model.even(g, q // 2)) * .8 for i in (0, 1)}; on[0] = on[0] + g.uniform(-1.5, 1.5) * np.eye(q); on[W - 1] = .41 * (hi - lo) * np.eye(q)
        C.append(end(h, np.linspace(0, .5, 121), (lo + hi) / 2, on))
        if (name == 'odd' and s == 0) or (name == 'even' and 'even' not in tube and C[-1] == 2): tube[name] = lines(h, np.linspace(0, .5, 81), on)
    say(f'1  {name} material, twelve random ends: lines that pass the middle of the gap', C); tube[name + ' count'] = C
print('   pictures:', [k for k in tube]); out['tube'] = tube

# 2. two lines and a bridge
hb = .65821; v1, v2, dl = 4., 1., 10.                                                              # hbar in eV fs; speeds in 10^5 m/s = 0.1 nm/fs; bridge in meV
def through(E, s2, L=100., n=400):
    """electron on the line 1 meets a region of length L nm where the bridge joins it to the line 2 with speed s2: hbar v dpsi/dx = i (E - bridge) psi. Share that leaves forward, share that comes back"""
    V = np.array([v1, s2]) * .1; T = np.eye(2, dtype=complex); A = 1j / hb * 1e-3 * (np.diag([E, E]) - np.array([[0, dl], [dl, 0]])) / V[:, None]; step = expm(A * L / n)
    for _ in range(n): T = step @ T
    if s2 > 0: a = T[:, 0]; return float(abs(a[0]) ** 2 + abs(a[1]) ** 2 * s2 / v1), 0.
    r = -T[1, 0] / T[1, 1]; a = T[0, 0] + T[0, 1] * r; return float(abs(a) ** 2), float(abs(r) ** 2 * abs(s2) / v1)
E = np.linspace(-20, 20, 161); back = np.array([through(e, -v2) for e in E]); same = np.array([through(e, v2) for e in E])
say('2  same direction, smallest share that leaves forward', same[:, 0].min(), 1); say('   opposite: forward and back share at the crossing', back[80], [0, 1]); say('   sum of both, worst', abs(back.sum(1) - 1).max(), 0)
q = np.linspace(-.5, .5, 200001); a, d = hb * .1 * (v1 - v2) / 2 * 1e3, hb * .1 * (v1 + v2) / 2 * 1e3; up = a * q + np.sqrt((d * q) ** 2 + dl ** 2); say('   width without a state, meV', 2 * up.min(), 4 * dl * sqrt(v1 * v2) / (v1 + v2))
long = np.array([through(e, -v2, 1500.)[0] for e in np.linspace(-20, 20, 801)]); w = np.linspace(-20, 20, 801)[long < 1e-6]; say('   long region: energies that nobody crosses, meV', [w.min(), w.max()], [-8, 8]); say('   two equal speeds', 2 * np.sqrt((hb * .1 * 2 * 1e3 * q) ** 2 + dl ** 2).min(), 20)
out['cross'] = dict(E=R(E), same=R(same[:, 0]), forward=R(back[:, 0]), back=R(back[:, 1]))

# 3. two even sheets and a bridge
m = .6; two = lambda t: model.stack([model.sandwich(m, 1., 1.3)] * 2, t * np.kron(np.eye(2), model.sz)); ts = np.round(np.linspace(0, 1.2, 25), 3); G3 = [float(model.gap(two(t), 48)[1]) for t in ts]
nu = [[t, model.crossings([model.places(two(t), k, 48) for k in np.linspace(0, pi, 61)])[0]] for t in (0, .3, .55, .65, .9, 1.2)]; say('3  gap closes at the bridge', ts[int(np.argmin(G3))], m); say('   [bridge, odd or even]', nu, [[t, int(t > m)] for t, _ in nu]); K3 = np.linspace(-pi / 2, pi / 2, 61); ed = {}
for t in (.3, 1.):
    h = two(t); P = []; lo = []
    for k in K3:
        e, v = np.linalg.eigh(model.strip(h, k, 30)); n = len(e) // 2; u = (abs(v) ** 2).reshape(30, 8, -1).sum(1); u = u[:5].sum(0) + u[-5:].sum(0); P.append([[round(float(e[j]), 3), round(float(u[j]), 2)] for j in range(n - 7, n + 7)]); lo.append(abs(e).min())
    ed[str(t)] = P; say(f'   strip, bridge {t}: smallest energy', min(lo))
out['sandwich'] = dict(t=R(ts), gap=R(G3), k=R(K3), strip=ed)

# 4. eight signs
kinds = [crystal.strong([1 - 2 * (i >> j & 1) for j in range(8)]) for i in range(256)]; say('4  strong patterns among the 256', sum(k[0] for k in kinds), 128); say('   number of kinds, patterns for each', [len(set(kinds)), max(kinds.count(k) for k in set(kinds)), min(kinds.count(k) for k in set(kinds))], [16, 16, 16])
flip = lambda *P: crystal.strong([1 if i in P else -1 for i in range(8)]); at = lambda x, y, z: x + 2 * y + 4 * z; print('   one sign turned:', {flip(i)[0] for i in range(8)}, ' two, one above the other:', flip(at(0, 0, 0), at(0, 0, 1)), ' three:', flip(0, 3, 5)[0]); agree = 0; seen = []
while len(seen) < 24:
    h = crystal.dice(crystal.block(g.uniform(-13, 1), g.uniform(.6, 1.4, 3), (1.6,) * 3), g, .3, centre=True)
    if crystal.gap(h, 10, 5) < .4: continue
    s = crystal.strong(crystal.parities(h))[0]; f = (crystal.flow(crystal.sheet(h, 2, 0.), 97, 60) + crystal.flow(crystal.sheet(h, 2, pi), 97, 60)) % 2; seen.append(s); agree += s == f
say('   random crystals: signs and packets agree', agree, len(seen)); print('   of them strong:', sum(seen)); out['signs'] = dict(strong=[int(k[0]) for k in kinds])

# 5. two loops on a face
def pair(m=-1.5, b=1., c=1., v=1.6):
    """energy difference m + 2 b (1 - cos kx cos ky) + 2 c (1 - cos kz): two clouds change their order at (0,0,0) and at (pi,pi,0)"""
    h = {}; kr = np.kron; s0, sx, sy, sz = crystal.s0, crystal.sx, crystal.sy, crystal.sz; crystal.add(h, (0, 0, 0), (m + 2 * b + 2 * c) * kr(s0, sz)); [crystal.add(h, d, -b / 2 * kr(s0, sz)) for d in ((1, 1, 0), (1, -1, 0))]
    crystal.add(h, (1, 0, 0), .5j * v * kr(sy, sx)); crystal.add(h, (0, 1, 0), -.5j * v * kr(sx, sx)); crystal.add(h, (0, 0, 1), -c * kr(s0, sz) + .5j * v * kr(s0, sy)); return h
h = pair(); s = crystal.parities(h); say('5  gap', crystal.gap(h, 14, 6)); say('   strong, and the three others, from eight signs', np.ravel(crystal.strong(s)[0:1]).tolist() + list(np.ravel(crystal.strong(s)[1:]))); print('   six slices, packets [[kx=0, pi], [ky=0, pi], [kz=0, pi]]:', crystal.six(h, lambda x: crystal.flow(x, 97, 60)))
N, D = 61, 14; kk = np.linspace(-pi, pi, N); Mz = np.zeros((D, D)); Z = np.zeros((N, N)); U = np.zeros((N, N))
for i, a in enumerate(kk):
    for j, b in enumerate(kk):
        H = np.zeros((4 * D, 4 * D), complex)
        for (x, y, z), A in h.items():
            f = np.exp(-1j * (a * x + b * y)) * A
            for r in range(max(0, -z), min(D, D - z)): H[4 * (r + z):4 * (r + z) + 4, 4 * r:4 * r + 4] += f
        e, w = np.linalg.eigh(H); p = (abs(w[:, 2 * D:2 * D + 2]) ** 2).reshape(D, 4, 2).sum((1, 2)) / 2; Z[i, j] = e[2 * D]; U[i, j] = p[:3].sum() + p[-3:].sum()
E5 = .7; inn = Z < E5; say('   smallest energy at the corners (0,0), (pi,0), (0,pi), (pi,pi)', [Z[N // 2, N // 2], Z[-1, N // 2], Z[N // 2, -1], Z[-1, -1]]); half = N // 2; cr = lambda v: int((np.diff((v < E5).astype(int)) != 0).sum())
say('   times the contour crosses the four edges of a quarter', [cr(Z[half:, half]), cr(Z[half:, -1]), cr(Z[half, half:]), cr(Z[-1, half:])], [1, 1, 1, 1]); say('   share of these states in the three outer cells', U[inn].min()); out['contour'] = dict(k=R(kk, 3), E=R(Z, 3), level=E5)

# 6. the locked spin and the resistance
def ratio(x, locked, n=360, disks=1):
    """resistance (relative) of electrons on the Fermi circle, k_F R = x: rates between n directions from the matrix element of one round rock with a soft border, then Boltzmann's equation solved as a matrix"""
    t = 2 * pi * np.arange(n) / n; r = np.linspace(0, 4, 400) + 1e-9; q = 2 * x * abs(np.sin((t[:, None] - t[None]) / 2)); qs, ix = np.unique(np.round(q, 9), return_inverse=True); ph = np.linspace(0, 2 * pi, 129)[:-1]
    V = np.array([np.sum(np.exp(-r * r) * r * np.cos(Q * np.outer(np.cos(ph), r))) for Q in qs])[ix].reshape(n, n) * (r[1] - r[0]) * (ph[1] - ph[0]); u = np.stack([np.exp(-.5j * t), 1j * np.exp(.5j * t)], -1) / sqrt(2) if locked else np.stack([np.ones(n), np.zeros(n)], -1); P = abs(V * (u.conj() @ u.T)) ** 2 / n
    M = np.diag(P.sum(1)) - P; f = np.linalg.lstsq(M, np.cos(t), rcond=None)[0]; return 1 / float((f * np.cos(t)).mean() * 2), P[0] * n
xs = np.array([.05, .25, .5, .75, 1, 1.5, 2, 3, 4]); rr = [ratio(x, 1)[0] / ratio(x, 0)[0] for x in xs]; say('6  small rock: resistance with the locked spin against without', rr[0], .25); say('   rock against the wave, k R', xs); say('   ratio', rr); b = 2 * pi * np.arange(360) / 360; say('   straight back, locked', ratio(.05, 1)[1][180], 0); out['turns'] = dict(x=R(xs), ratio=R(rr), locked=R(ratio(.05, 1)[1] / ratio(.05, 0)[1][0]), free=R(ratio(.05, 0)[1] / ratio(.05, 0)[1][0]))

# 7. what may stand on a three-sided face?
S = [np.eye(2, dtype=complex), crystal.sx, crystal.sy, crystal.sz]; mon = [(a, n - a) for n in range(4) for a in range(n + 1)]; pts = g.normal(size=(30, 2))
def act(kmap, U, conj):
    """columns: every monomial times every matrix; rows: how far it is from its own picture under the symmetry, at random momenta"""
    A = []
    for a, b in mon:
        for s in S:
            c = []
            for p in pts: q = kmap @ p; x = p[0] ** a * p[1] ** b * s; x = x.conj() if conj else x; c.append((U @ x @ U.conj().T - q[0] ** a * q[1] ** b * s).ravel())
            A.append(np.concatenate(c))
    A = np.array(A).T; return np.vstack([A.real, A.imag])
c, s = np.cos(2 * pi / 3), np.sin(2 * pi / 3); rot = act(np.array([[c, -s], [s, c]]), expm(-1j * pi / 3 * crystal.sz), 0); tr = act(-np.eye(2), -1j * crystal.sy, 1); mi = act(np.diag([-1., 1.]), crystal.sx, 0); Nn = null_space(np.vstack([rot, tr, mi])); say('7  number of allowed terms up to the third power', Nn.shape[1])
C = Nn.T.reshape(-1, len(mon), 4); z = C[:, :, 3]; z = z[np.argmax(abs(z).max(1))]; z = z / z[mon.index((3, 0))]; print('   terms with s_z:', {f'kx^{a} ky^{b}': round(float(x), 6) for (a, b), x in zip(mon, z) if abs(x) > 1e-9}, ' powers of the others:', sorted({a + b for (a, b), r in zip(mon, abs(C[:, :, :]).max((0, 2))) if r > 1e-9}))
v, ga, mu = .255, .250, .25                                                                          # Bi2Te3: eV nm, eV nm^3 (Fu 2009: 2.55 eV A, 250 eV A^3), energy eV above the crossing
def H7(k, al): x, y = k * np.cos(al), k * np.sin(al); return v * (x * crystal.sy - y * crystal.sx) + ga * (x ** 3 - 3 * x * y * y) * crystal.sz
def reach(a, e):
    """momentum at which the upper level reaches the energy e in the direction a"""
    lo, hi = 0., 3.
    for _ in range(50): mid = (lo + hi) / 2; lo, hi = (mid, hi) if np.linalg.eigvalsh(H7(mid, a))[1] < e else (lo, mid)
    return lo
al = np.linspace(0, 2 * pi, 361); k7 = [reach(a, mu) for a in al]
say('   Bi2Te3 at 0.25 eV: farthest and nearest point of the contour, 1/nm', [max(k7), min(k7)], [mu / v, .82]); say('   unit of the momentum, 1/nm', sqrt(v / ga)); say('   spin out of the face at the nearest and farthest point', [float((lambda w: (w.conj() @ crystal.sz @ w).real)(np.linalg.eigh(H7(k, a))[1][:, 1])) for k, a in ((k7[0], 0.), (k7[30], pi / 6))])
out['star'] = dict(angle=R(al), k={str(e): R([reach(a, e) for a in al]) for e in (.05, .15, .25, .35)})
if len(sys.argv) > 1: json.dump(out, open(sys.argv[1], 'w'), separators=(',', ':'))
print('%.0f s' % (time.time() - t0))
