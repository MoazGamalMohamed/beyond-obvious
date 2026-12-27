"""problems.py OUT.json [quick]: the smaller checks of the notes of Lecture 19.  Every check starts from matrices and compares with a formula of the notes.

rule      matrices whose jumps are b0 + i b.sigma with real b0, b (what the film played backwards allows): levels in pairs, no matrix element between a state and its own film.   The same numbers without the arrow: single levels.
symmetry  a jump between two atoms, any 2 x 2 matrix, averaged over what leaves the sheet as it is (mirror in the sheet, the film).   Theory: only 1 and i sigma_z remain; with the mirror along the bridge only 1.
doors     a chaotic island with n pairs of lanes on its left and n on its right: 2 n waves in, 2 n waves out.   Theory: r = - r^T in the basis of films, so for odd n one mixture of the arriving electrons never returns and T >= 1.
magnet    the pair of the upper border at k = pi and a weak magnet at the angle theta from the axis.   Theory: gap 2 J w |sin theta|, w = |sum of f^2| over the atoms.
axis      the magnet that sends nobody back when the bridges turn the arrow: from the wave alone (first order) and from the endless strip with a weak magnet.
patch     a magnet across the axis over l houses of the border.   Theory: in the middle of the gap the share 1 / cosh^2(J w l / v) crosses, v = speed on the border in energy per turn of the clock.
tips      gap of the closed sheet against the strength s of the turning bridges.   Theory: 6 sqrt(3) t' - 3 s, zero at s = 2 sqrt(3) t'.
walkers   electrons that change their lane by chance, once in the length lambda on average.   Theory: share that crosses 1 / (1 + L / lambda).
ring      three atoms in a ring, the bridges turn the clock by + a for the arrow up and by - a for the arrow down, and a flux through the ring.   Theory: pairs only for flux 0 and one half (in quanta h / e)."""
import json, sys, numpy as np
from math import pi, sqrt
from sheet import S0, SX, SY, SZ, atoms, back, matrix, trim
Q = 'quick' in sys.argv; out = {}; say = lambda *a: print(*a, flush=True); s2 = .1

# ---- the rule
g = np.random.default_rng(19); worst, element, single = 0., 0., 9.
for _ in range(30 if Q else 300):
    n = int(g.integers(3, 9)); b = g.normal(size=(n, n, 4)); H = np.einsum('ij,pq->ipjq', b[..., 0], S0) + 1j * sum(np.einsum('ij,pq->ipjq', b[..., c + 1], s) for c, s in enumerate((SX, SY, SZ))); H = H.reshape(2 * n, 2 * n); H = H + H.conj().T; e, u = np.linalg.eigh(H); worst = max(worst, abs(e[1::2] - e[::2]).max())
    psi = g.normal(size=2 * n) + 1j * g.normal(size=2 * n); psi /= np.linalg.norm(psi); element = max(element, abs(np.vdot(back(psi), H @ psi)), abs(np.vdot(back(psi), psi))); h = b[..., 0] + b[..., 0].T; single = min(single, np.diff(np.linalg.eigvalsh(h)).min())
out['rule'] = dict(pair=float(worst), element=float(element), single=float(single)); say('the rule: largest distance inside a pair %.0e, largest element between a state and its film %.0e; without the arrow the smallest distance of two levels %.1e' % (worst, element, single))

# ---- which jumps does the sheet allow?
M = -1j * SZ; film = lambda T: SY @ T.conj() @ SY; left, right = [], []                                  # mirror in the sheet: arrows in the sheet turn over, the arrow along z stays;  film: sigma_y T* sigma_y
for _ in range(200): T = g.normal(size=(2, 2)) + 1j * g.normal(size=(2, 2)); T = (T + M @ T @ M.conj().T) / 2; T = (T + film(T)) / 2; left.append([np.trace(T @ s) / 2 for s in (S0, SX, SY, SZ)]); N = -1j * SX; T2 = (T + N @ T @ N.conj().T) / 2; right.append([np.trace(T2 @ s) / 2 for s in (S0, SX, SY, SZ)])   # N: mirror that holds the bridge and stands on the sheet (its normal along x)
L_, R_ = np.array(left), np.array(right); a = [float(abs(L_[:, 0].imag).max()), float(abs(L_[:, 1:3]).max()), float(abs(L_[:, 3].real).max())]; b = float(abs(R_[:, 1:]).max()); out['symmetry'] = dict(shortcut=a, bridge=b, size=float(abs(L_[:, 3].imag).max())); say('the sheet: parts of a shortcut that must vanish %.0e %.0e %.0e, of a bridge %.0e; the part i sigma_z of a shortcut remains (%.1f)' % (*a, b, abs(L_[:, 3].imag).max()))


# ---- doors
quat = lambda b: (np.einsum('ij,pq->ipjq', b[..., 0], S0) + 1j * sum(np.einsum('ij,pq->ipjq', b[..., c + 1], s) for c, s in enumerate((SX, SY, SZ)))).reshape(2 * b.shape[0], -1)


def island(n, g, arrow=True, houses=12):
    """S = 1 - 2 pi i W+ (- H + i pi W W+)^-1 W: n lanes to the right and n to the left run past an island and may enter it.  Lane 2 j goes to the right, lane 2 j + 1 to the left; the second one couples to the island as the film of the first one"""
    if arrow: H = quat(g.normal(size=(houses, houses, 4))); H = (H + H.conj().T) / sqrt(8 * houses); W = quat(g.normal(size=(houses, n, 4))) / sqrt(4 * houses)
    else: H = g.normal(size=(2 * houses,) * 2); H = (H + H.T) / sqrt(4 * houses); w = (g.normal(size=(2 * houses, n)) + 1j * g.normal(size=(2 * houses, n))) / sqrt(4 * houses); W = np.stack([w, w.conj()], -1).reshape(2 * houses, -1)
    W = W * .8; return np.eye(2 * n) - 2j * pi * W.conj().T @ np.linalg.solve(-H + 1j * pi * W @ W.conj().T, W)


out['doors'] = {}; D = 300 if Q else 4000
for n, arrow in ((1, True), (2, True), (3, True), (4, True), (1, False)):
    T, best, sym, uni = [], [], 0., 0.
    for _ in range(D): S = island(n, g, arrow); uni = max(uni, abs(S.conj().T @ S - np.eye(2 * n)).max()); r, t = S[1::2, ::2], S[::2, ::2]; sym = max(sym, abs(r + r.T if arrow else r - r.T).max()); q = np.linalg.svd(t, compute_uv=False)**2; T.append(float(q.sum())); best.append(float(q.max()))
    out['doors'][f'{n}' if arrow else 'no arrow'] = dict(T=np.round(T, 4).tolist(), low=min(T), high=max(T), best=min(best), sym=float(sym), uni=float(uni)); say('%d pair%s%s: T between %.6f and %.3f, the best mixture crosses with at least %.6f; r %s r^T: %.0e, S S+ - 1: %.0e' % (n, 's' if n > 1 else '', '' if arrow else ' without the arrow', min(T), max(T), min(best), '+' if arrow else '-', sym, uni))
# ---- the pair and a magnet
ROWS = 18; keep = trim(1, ROWS, wrap=(True, False)); x1, y1 = (v[keep] for v in atoms(1, ROWS)); top = np.repeat(y1 > y1.mean(), 2)


def waves(k, s, J=None):
    """energies and waves of the strip at the turn k from house to house (the clock also turns inside a house, by k per house); the waves of the upper border first"""
    H = matrix(1, ROWS, s2, s=s, J=J, wrap=(True, False), keep=keep, extra=lambda a, b, dx, dy: -k / sqrt(3) * dx).toarray(); e, u = np.linalg.eigh(H); i = np.argsort(abs(e))[:4]; w = u[:, i]; d, c = np.linalg.eigh(w.conj().T @ (top[:, None] * w)); w = w @ c[:, 2:]; e, c = np.linalg.eigh(w.conj().T @ H @ w); return e, w @ c


def film1(w, k=pi):
    """the film of a wave of the strip at k = pi, again as a wave at k = pi: first the amplitudes as they stand on the atoms, then the film, then back"""
    c = np.repeat(np.exp(1j * k / sqrt(3) * x1), 2); return c.conj() * back(c * w)


A = np.linspace(0, 90, 4 if Q else 19); JJ = .02; out['magnet'] = dict(J=JJ, angle=A.tolist())
for s in (0., .15):
    e, w = waves(pi, s); p = np.stack([w[:, 0], film1(w[:, 0])], 1); H = matrix(1, ROWS, s2, s=s, wrap=(True, False), keep=keep, extra=lambda a, b, dx, dy: -pi / sqrt(3) * dx).toarray(); wrong = float(abs(H @ p[:, 1] - e[0] * p[:, 1]).max())
    V = [p.conj().T @ np.kron(np.eye(len(y1)), q) @ p for q in (SX, SY, SZ)]; row = lambda a: JJ * (np.sin(a * pi / 180) * V[0] + np.cos(a * pi / 180) * V[2]); gap, first = [], []
    for a in A: E_, _ = waves(pi, s, JJ * np.array([np.sin(a * pi / 180), 0, np.cos(a * pi / 180)])); gap.append(float(np.ptp(E_))); first.append(float(np.ptp(np.linalg.eigvalsh(row(a)))))
    out['magnet']['%.2f' % s] = dict(gap=gap, first=first); say('magnet on the whole strip, s = %.2f: the film of the wave is a wave to %.0e; distance of the pair at k = pi over 2 J, along the normal %.4f, across %.4f (first order: %.4f, %.4f)' % (s, wrong, gap[0] / 2 / JJ, gap[-1] / 2 / JJ, first[0] / 2 / JJ, first[-1] / 2 / JJ))
    if s == 0: b = (np.repeat(np.exp(1j * pi / sqrt(3) * x1), 2) * p[:, 0]).reshape(-1, 2); f = b[:, 0] if abs(b[:, 0]).sum() > abs(b[:, 1]).sum() else b[:, 1]; out['magnet']['w'] = float(abs((f**2).sum())); say('   w = |sum of f^2| = %.4f' % out['magnet']['w'])
# ---- which magnet sends nobody back when the bridges turn the arrow?  J = .3 of the lecture is replaced by a weak one, so that first order holds
import road
from scipy.optimize import brentq
E0, S15, JW, NX = road.E, .15, .02, 24; f = lambda k: waves(k, S15)[0][1 if waves(k, S15)[0].sum() > 0 else 0] - E0; X, Y = atoms(NX, ROWS); spot = (np.hypot(X - X.max() / 2, Y - Y.max()) < 8).reshape(ROWS, NX, 2)
def wave(k, near=E0):
    e, w = waves(k, S15); i = int(np.argmin(abs(e - near))); return e[i], w[:, i]
ks = np.linspace(pi + .02, pi + .4, 39); es = [wave(k)[0] for k in ks]; i = int(np.argmin(np.abs(np.array(es) - E0))); k0 = brentq(lambda k: wave(k)[0] - E0, ks[max(i - 1, 0)], ks[min(i + 1, 38)]); d = 1e-4; v = (wave(k0 + d)[0] - wave(k0 - d)[0]) / 2 / d; w0 = wave(k0)[1]
full = np.zeros((2 * ROWS, NX, 2), complex); a_ = (np.repeat(np.exp(1j * k0 / sqrt(3) * x1), 2) * w0).reshape(-1, 2); rowof = np.flatnonzero(keep); xs = X.reshape(ROWS, NX, 2)
for q, r in enumerate(rowof): full[r] = a_[q] * np.exp(1j * k0 * (xs[r // 2, :, r % 2] - x1[q]) / sqrt(3))[:, None]
m_ = spot.transpose(0, 2, 1).reshape(2 * ROWS, NX); u = full[m_]; tu = np.stack([-u[:, 1].conj(), u[:, 0].conj()], 1); amp = [complex((tu.conj() * (u @ q.T)).sum()) for q in (SX, SY, SZ)]; spin = [float((u.conj() * (u @ q.T)).sum().real) for q in (SX, SY, SZ)]
born = lambda a: abs(JW * (np.sin(a) * amp[1] + np.cos(a) * amp[2]))**2 / v**2; G_ = np.radians(np.arange(-90, 91, 45 if Q else 15)); exact = []


def weak(a):
    M_ = np.zeros((2 * NX * ROWS, 3)); M_[spot.ravel()] = JW * np.array([0, np.sin(a), np.cos(a)]); p, r, _ = road.columns(3, ROWS, s2=s2, s=S15); h, vv = p[1], r[0]; a1, b1, _ = road.columns(NX, ROWS, s2=s2, s=S15, J=M_); return 2 - road.cross([h] + a1 + [h], [vv] + b1 + [vv], h, vv)


exact = [weak(a) for a in G_]; th = np.radians(np.linspace(-90, 90, 1801)); best = float(np.degrees(th[int(np.argmin([born(a) for a in th]))])); ax = float((np.degrees(np.arctan2(spin[1], spin[2])) + 90) % 180 - 90)
out['axis'] = dict(angle=np.degrees(G_).round(3).tolist(), exact=[float(q) for q in exact], first=[float(born(a)) for a in G_], quiet=best, arrow=ax, k=float(k0), v=float(v)); say('weak magnet J = %.2f, turning bridges: share sent back, largest %.4f (first order %.4f), quiet direction %.1f degrees from the normal, share there %.1e (first order %.1e); mean direction of the arrows %.1f degrees; speed %.3f' % (JW, max(exact), max(born(a) for a in G_), best, weak(np.radians(best)), born(np.radians(best)), ax, v))
# ---- a magnet across the axis over l houses of the border, from the border to the middle of the strip; energy in the middle of its gap.   Theory: T = 1 / cosh^2(J w l / v)
def patch(l, j, axis=(1, 0, 0), E=0.):
    road.E = E; nx = l + 4; M_ = np.zeros((2 * nx * ROWS, 3)); X_, Y_ = atoms(nx, ROWS); col = np.tile(np.repeat(np.arange(nx), 2), ROWS); M_[(col >= 2) & (col < 2 + l) & (Y_ > Y_.max() / 2)] = j * np.array(axis); h, vv = road.clean(ROWS); a1, b1, _ = road.columns(nx, ROWS, s2=s2, J=M_); T = road.cross([h] + a1 + [h], [vv] + b1 + [vv], h, vv) - 1; road.E = E0; return T


vb = float((np.diff([np.sort(waves(pi + q, 0.)[0])[-1] for q in (1e-3, 2e-3)]) / 1e-3)[0]); lens = [2, 6, 10] if Q else [1, 2, 3, 4, 6, 8, 10, 12, 16]; out['patch'] = dict(J=.1, l=lens, v=vb, T=[patch(l, .1) for l in lens], along=[patch(l, .1, (0, 0, 1)) for l in lens]); wv = out['magnet']['w']; out['patch']['theory'] = [float(1 / np.cosh(.1 * wv * l / vb)**2) for l in lens]; say('patch of magnet, J = .1, speed %.4f: share that crosses %s, formula %s; along the axis, largest distance from 1: %.0e' % (vb, np.round(out['patch']['T'], 4), np.round(out['patch']['theory'], 4), max(abs(1 - z) for z in out['patch']['along'])))

# ---- how strongly may the bridges turn the arrow?  The sheet without borders: a wave exp(i k r) on all houses, four amplitudes (atom, arrow), matrix from the jumps that leave one house.
#      Theory: the distance of the two bands at the same k is smallest at the tips K and K' and is there 6 sqrt(3) t' - 3 s
from sheet import jumps
ja, jb, jx, jy, jk = (v[np.isin(jumps(4, 4, (True, True))[0], (0, 1))] for v in jumps(4, 4, (True, True)))


def bloch(k, s):
    H = np.zeros((4, 4), complex)
    for a, b, x, y, kind in zip(ja, jb % 2, jx, jy, jk): H[2 * b:2 * b + 2, 2 * a:2 * a + 2] += (-S0 + 1j * s * (x * SY - y * SX) if kind == 0 else -1j * s2 * SZ) * np.exp(-1j * (k[0] * x + k[1] * y))
    return H + H.conj().T


S_ = [0, .15, .3] if Q else [0, .05, .1, .15, .2, .25, .3, .33]; b1, b2 = 2 * pi * np.array([1 / sqrt(3), 1 / 3]), 2 * pi * np.array([-1 / sqrt(3), 1 / 3]); n12 = 12 if Q else 24; mesh = [(i * b1 + j * b2) / n12 for i in range(n12) for j in range(n12)]; gaps = []
for s in S_: e = np.linalg.eigvalsh(np.array([bloch(k, s) for k in mesh])); gaps.append(float((e[:, 2] - e[:, 1]).min()))
out['tips'] = dict(s=S_, gap=gaps, theory=[float(6 * sqrt(3) * s2 - 3 * s) for s in S_], closes=float(2 * sqrt(3) * s2)); say('gap of the sheet against the strength of the turning bridges, largest distance from 6 sqrt(3) t2 - 3 s: %.0e; it closes at s = %.3f' % (max(abs(a - b) for a, b in zip(gaps, out['tips']['theory'])), out['tips']['closes']))

# ---- walkers: at chance places (lambda = 1 between them on average) a walker turns round and changes its lane
Ls = [.25, .5, 1., 2., 4., 8.]; n = 20000 if Q else 400000; share, none = [], []
for L in Ls:
    x, d, on, through, first = np.zeros(n), np.ones(n), np.ones(n, bool), np.zeros(n, bool), np.ones(n, bool)
    while on.any(): step = g.exponential(size=n); y = x + d * step; out_r, out_l = on & (y >= L), on & (y <= 0); through |= out_r; none_ = first & out_r; x = np.where(on, y, x); share_ = none_.sum() if first.all() else share_; on &= ~(out_r | out_l); d = -d; first[:] = False
    share.append(float(through.mean())); none.append(float(share_ / n))
out['walkers'] = dict(L=Ls, share=share, straight=none); say('walkers: share that crosses, times 1 + L / lambda: %s;  share that never turned, times exp(L / lambda): %s' % (np.round(np.array(share) * (1 + np.array(Ls)), 3), np.round(np.array(none) * np.exp(Ls), 3)))

# ---- three atoms in a ring
fl = np.linspace(0, 1, 11 if Q else 101); a = .6; E_ = np.array([np.sort(np.r_[-2 * np.cos((2 * pi * np.arange(3) + 2 * pi * p + 3 * a) / 3), -2 * np.cos((2 * pi * np.arange(3) + 2 * pi * p - 3 * a) / 3)]) for p in fl]); num = []
for p in fl: z = np.exp(1j * 2 * pi * p / 3); T = -z * np.diag([np.exp(1j * a), np.exp(-1j * a)]); H = np.zeros((6, 6), complex); [H.__setitem__((slice(2 * ((q + 1) % 3), 2 * ((q + 1) % 3) + 2), slice(2 * q, 2 * q + 2)), T) for q in range(3)]; num.append(np.linalg.eigvalsh(H + H.conj().T))
num = np.array(num); pairs = abs(num[:, 1::2] - num[:, ::2]).max(1); out['ring'] = dict(flux=fl.round(4).tolist(), levels=num.round(6).tolist(), a=a); say('ring: matrix against the formula %.0e; all levels in pairs at the flux %s' % (abs(num - E_).max(), fl[pairs < 1e-9].round(3).tolist()))
json.dump(out, open(sys.argv[1], 'w'))
