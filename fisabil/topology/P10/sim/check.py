"""check.py [OUT.json]: every answer of problem session 10 (Lectures 19 and 20), computed once more by a way that does not use the formula of the solution.
The files beside it hold the materials: sheet.py and road.py (the sheet of Lecture 19 and an electron that crosses a strip of it), well.py and device.py (the well of Lecture 20 and a piece of it with six wires).

1 ring      three atoms, a flux, bridges that turn the clock by opposite angles for the two spins; the same ring with hills and bridges of random strength
2 allowed   six terms, one after another, on a random ring that time reversal leaves alone: does any pair split?  The repulsion with three electrons, all 20 states
3 magnet    an endless strip of the sheet with a magnet on its upper border: share that crosses against the length and against the angle of the magnet
4 sheets    one, two, three sheets over one another with random bridges between them; and 4000 random islands with one, two, three pairs of lanes
5 thickness Kane's eight amplitudes in a layer of HgTe between two walls: where do the two levels meet?
6 width     a strip cut from the 7.3 nm well: the gap that the two edges open together
7 wires     Schroedinger's equation for a piece with six wires, and with a seventh one that nobody told us about"""
import json, sys, time, itertools, numpy as np
from math import pi, sqrt
import sheet, road, well, device
from sheet import S0, SX, SY, SZ, atoms
t0 = time.time(); out = {}; KB = 8.617e-5
def say(what, value, formula=None): print(f'{what}:', np.round(value, 4) if np.ndim(value) else f'{value:.4g}', '' if formula is None else f'| solution {np.round(formula, 4) if np.ndim(formula) else format(formula, ".4g")}', flush=True)
g = np.random.default_rng(10); quat = lambda b: b[0] * S0 + 1j * (b[1] * SX + b[2] * SY + b[3] * SZ)

# 1. the ring
def ring(flux, bridges, hills):
    """bridges[q]: 2 x 2 matrix from the atom q to the next one; the flux (in quanta h/e) is spread over the three bridges"""
    H = np.zeros((6, 6), complex)
    for q in range(3): r = (q + 1) % 3; H[2 * r:2 * r + 2, 2 * q:2 * q + 2] = np.exp(2j * pi * flux / 3) * bridges[q]
    return H + H.conj().T + np.diag(np.repeat(hills, 2))
A = .2; clean = [-quat([np.cos(A), 0, 0, np.sin(A)])] * 3; rough = [quat(g.normal(size=4) * .55) for _ in range(3)]; hill = g.uniform(-.6, .6, 3); F = np.linspace(0, 1, 101)
E1 = np.array([np.linalg.eigvalsh(ring(f, clean, np.zeros(3))) for f in F]); E2 = np.array([np.linalg.eigvalsh(ring(f, rough, hill)) for f in F]); split = lambda E: abs(E[:, 1::2] - E[:, ::2]).max(1)
say('1  levels without flux', E1[0], np.sort(np.tile(-2 * np.cos(2 * pi * np.arange(3) / 3 + A), 2))); say('   levels at a quarter', E1[25]); say('   clean ring: all levels in pairs at the flux', F[split(E1) < 1e-9], [0, .5, 1]); say('   uneven ring: all levels in pairs at the flux', F[split(E2) < 1e-9], [0, .5, 1]); say('   uneven ring, largest splitting at a quarter', split(E2)[25]); out['ring'] = dict(flux=F.tolist(), clean=E1.tolist(), rough=E2.tolist())

# 2. what does time reversal allow?
z2 = np.zeros((2, 2)); u = .4
def add(kind):
    H = ring(0, rough, hill)
    if kind == 'hill': H[:2, :2] += u * S0
    if kind == 'magnet': H[:2, :2] += u * SX
    if kind in ('i sx', 'i', 'sz'): M = u * {'i sx': 1j * SX, 'i': 1j * S0, 'sz': SZ}[kind]; H[2:4, :2] += M; H[:2, 2:4] += M.conj().T
    e = np.linalg.eigvalsh(H); return float((e[1::2] - e[::2]).max())
def three(U):
    """three electrons on the ring: the 20 ways to fill 3 of 6 places, energies with the repulsion U on every atom"""
    H = ring(0, rough, hill); S = list(itertools.combinations(range(6), 3)); n = {s: i for i, s in enumerate(S)}; M = np.zeros((20, 20), complex)
    for s in S:
        M[n[s], n[s]] += U * sum(2 * a in s and 2 * a + 1 in s for a in range(3))
        for k, b in enumerate(s):
            r = s[:k] + s[k + 1:]
            for a in range(6):
                if a not in r: t = tuple(sorted(r + (a,))); M[n[t], n[s]] += (-1) ** (k + t.index(a)) * H[a, b]
    e = np.linalg.eigvalsh(M); return float((e[1::2] - e[::2]).max())
S = {k: add(k) for k in ('hill', 'magnet', 'i sx', 'i', 'sz')}; S['repulsion'] = three(1.); [say(f'2  largest splitting of a pair, {k}', v) for k, v in S.items()]; out['allowed'] = S
b = ring(0, rough, hill)[:4, :4]; b2 = b.copy(); b2[2:4, :2] = 1j * u * S0; b2[:2, 2:4] = -1j * u * S0; b3 = b.copy(); b3[2:4, :2] = u * S0; b3[:2, 2:4] = u * S0; say('   two atoms alone: levels with the bridge i against the bridge 1', abs(np.linalg.eigvalsh(b2) - np.linalg.eigvalsh(b3)).max(), 0)

# 3. a magnet on the border
R = 18; h, v = road.clean(R); J = .1
def patch(l, angle=90., j=J):
    """share of the electrons on the upper border that cross l houses of magnet; angle from the axis of the spins; energy in the middle of the gap"""
    road.E = 0.; nx = l + 4; X, Y = atoms(nx, R); col = np.tile(np.repeat(np.arange(nx), 2), R); M = np.zeros((2 * nx * R, 3)); M[(col >= 2) & (col < 2 + l) & (Y > Y.max() / 2)] = j * np.array([np.sin(np.radians(angle)), 0, np.cos(np.radians(angle))]); a, b, _ = road.columns(nx, R, s2=.1, J=M); return road.cross([h] + a + [h], [v] + b + [v], h, v) - 1
Ls = [1, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20]; T = [patch(l) for l in Ls]; say('3  share that crosses 6 cells', T[3], 1 / np.cosh(1) ** 2); say('   share that crosses 18 cells', T[9], 1 / np.cosh(3) ** 2)
x = np.arccosh(1 / np.sqrt(np.array(T[2:]))); say('   length over which the wave dies away, cells', np.polyfit(x, Ls[2:], 1)[0], 6)
an = [0, 10, 20, 30, 45, 60, 75, 90]; Ta = [patch(18, a) for a in an]; say('   18 cells, angle from the axis', an); say('   share', Ta, [1 / np.cosh(3 * np.sin(np.radians(a))) ** 2 for a in an]); out['magnet'] = dict(l=Ls, T=T, angle=an, Ta=Ta)

# 4. two sheets, three sheets
road.E = .05; L4 = [5, 10, 20, 40]; res = {}
for M in (1, 2, 3): res[M] = [[road.stack((M, l, 14, .25, 1000 * M + d)) for d in range(5)] for l in L4]; say(f'4  {M} sheets, share per border at the lengths {L4}, mean', np.mean(res[M], 1)); say('   smallest', np.min(res[M], 1))
out['sheets'] = dict(L=L4, T=res)
def island(n, houses=10): q = lambda b: np.block([[quat(b[i, j]) for j in range(b.shape[1])] for i in range(b.shape[0])]); H = q(g.normal(size=(houses, houses, 4))); H = (H + H.conj().T) / sqrt(8 * houses); W = .8 * q(g.normal(size=(houses, n, 4))) / sqrt(4 * houses); return np.eye(2 * n) - 2j * pi * W.conj().T @ np.linalg.solve(-H + 1j * pi * W @ W.conj().T, W)
out['islands'] = {}
for n in (1, 2, 3):
    T, anti = [], 0.
    for _ in range(1500): q = island(n); r, t = q[1::2, ::2], q[::2, ::2]; T.append(float((abs(t) ** 2).sum())); anti = max(anti, abs(r + r.T).max())
    out['islands'][n] = T; say(f'   random islands, {n} pairs: smallest and largest T', [min(T), max(T)], [n % 2, n]); say('   largest entry of r + transpose of r', anti, 0)

# 5. the thickness
D = np.arange(50, 81, 2.5); M = np.array([well.pair(d)['M'] for d in D]); a, b = well.pair(55.), well.pair(73.); m1, m2 = 1e3 * a['M'], 1e3 * b['M']; say('5  mass at 5.5 and 7.3 nm, meV', [m1, m2], [8.5, -13]); say('   straight line meets zero at, nm', 5.5 + 1.8 * m1 / (m1 - m2), 6.2); say('   the full calculation, nm', well.crossing() / 10, 6.1); out['thick'] = dict(d=(D / 10).tolist(), m=(1e3 * M).tolist(), two=[m1, m2])

# 6. the width of the strip
from numpy.linalg import eigvalsh
m, v6 = float(b['M']), b['A']; B = 68.6
def gap(W, k=0.):
    c = []
    for a in (20., 10.): n = int(round(W / a)) - 1; H0 = (m + 2 * B / a ** 2) * SZ; T = -B / a ** 2 * SZ - v6 / (2j * a) * SY; e = eigvalsh(np.kron(np.eye(n), H0) + np.kron(np.eye(n, k=1), T) + np.kron(np.eye(n, k=-1), T.conj().T)); c.append(2 * abs(e).min())
    return (4 * c[1] - c[0]) / 3
W = np.arange(60, 301, 20); G = np.array([gap(10. * w) * 1e3 for w in W]); s = np.polyfit(W[3:9], np.log(G[3:9]), 1); say('6  width that halves the gap, nm', -np.log(2) / s[0], 17.6); say('   prefactor, meV', np.exp(s[1]), 61)
for T in (4.2, .03): say(f'   width at which the gap is kT at {T} K, nm', (s[1] - np.log(1e3 * KB * T)) / -s[0], 25.4 * np.log(61 / (1e3 * KB * T)))
out['width'] = dict(W=W.tolist(), gap=G.tolist())

# 7. wires
def piece(seventh, seed=0): d = device.Device(seventh=seventh); return d.between(d.matrix(m, v6, device.hills(d.L, d.W, seed)))
T6, T7 = piece(False), piece(True); V = device.volts(T6, 1, 4); say('7  six wires: 2-3 and 6-5', [V[1] - V[2], V[5] - V[4]], [.5, .5]); V = device.volts(T6, 1, 2); say('   current from 1 to 2, meter far away 5-4', V[4] - V[3], 1 / 6); V = device.volts(T7, 1, 4); say('   seventh wire: 2-3 and 6-5', [V[1] - V[2], V[5] - V[4]], [6 / 7, 4 / 7]); r = (V[1] - V[2]) / (V[5] - V[4]); say('   ratio of the two meters', r, 1.5); say('   and from it x', 2 * r / (3 - r), 2); X = np.linspace(0, 5, 51)
def ringx(x): G = np.zeros((6, 6)); [(G.__setitem__((i, j), G[i, j] - c), G.__setitem__((j, i), G[j, i] - c), G.__setitem__((i, i), G[i, i] + c), G.__setitem__((j, j), G[j, j] + c)) for i, j, c in ((0, 1, 1), (1, 2, 1 / max(x, 1e-9)), (2, 3, 1), (3, 4, 1), (4, 5, 1), (5, 0, 1))]; V = np.linalg.lstsq(G, np.array([1., 0, 0, -1, 0, 0]), rcond=None)[0]; return V[1] - V[2], V[5] - V[4]
say('   ring of resistors by Kirchhoff, x = 2', ringx(2.), [3 * 2 / 7, 4 / 7]); out['wires'] = dict(x=X.tolist(), up=[ringx(x)[0] for x in X], down=[ringx(x)[1] for x in X], six=device.read(T6), seven=[float(V[1] - V[2]), float(V[5] - V[4])])
if len(sys.argv) > 1: json.dump(out, open(sys.argv[1], 'w'), default=float); print('written')
print(f'{time.time() - t0:.0f} s')
