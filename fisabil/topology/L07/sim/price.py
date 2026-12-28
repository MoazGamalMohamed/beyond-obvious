"""price.py OUT : what a whole number requires (Lecture 7; Provost and Vallee 1980, Roy 2014, Peotta and Toermae 2015, Onishi and Fu 2024).
  distance  neighbouring states: 1 - |<n(k)|n(k + dk)>|^2 = g_xx dkx^2 + 2 g_xy dkx dky + g_yy dky^2. The three numbers g from overlaps, no derivative formula
  bound     (1/2 pi) x sum of (g_xx + g_yy) over the surface against the whole number, for random crystals with 2, 3 and 4 levels, every level
  article     the crystal of the article of 2023 (Yi et al.) (t0 = 0.09, tso = 0.05): whole number and volume (1/pi) x sum of sqrt(det g) against the knob delta
  room      electrons on L x L atoms, lower level full. How far does one electron keep the others away? |P(0, r)|^2, the missing density round an electron, from the filled states in real space; area of the empty disc pi <r^2> in units of the cell, against the whole number
  ceiling   electrons of mass m in a magnetic field with one flux unit h/e in every cell and a periodic potential by dice, solved with the first 24 Landau levels: smallest vertical gap above the filled band, which carries the number 1, against 2 pi hbar^2 rho / (m |C|)"""
import sys, json, time, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tiles import np, PI, S, sheet, dice, tiles, net, states, nearest
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/price'; quick = 'quick' in sys.argv


def metric(H, x, y, level=0, h=2e-3):
    """g_xx, g_yy, g_xy from overlaps of states a small step apart, symmetric in both directions"""
    n = lambda a, b: states(H, x + a * h / 2, y + b * h / 2)[1][..., level]; d = lambda a, b: 1 - abs((n(-a, -b).conj() * n(a, b)).sum(-1)) ** 2; gx, gy, p, m = d(1, 0) / h ** 2, d(0, 1) / h ** 2, d(1, 1) / h ** 2, d(1, -1) / h ** 2; return gx, gy, (p - m) / 4


def room(H, L):
    """P(0, r) between atoms r apart: sum over all filled momenta; both orbitals sit on the atom"""
    k = 2 * PI * np.arange(L) / L; n = states(H, *np.meshgrid(k, k, indexing='ij'))[1][..., 0]; P = np.einsum('xyi,xyj->xyij', n, n.conj()); G = np.fft.ifft2(P, axes=(0, 1)); p = (abs(G) ** 2).sum((2, 3)); r = (np.arange(L) + L // 2) % L - L // 2; X, Y = np.meshgrid(r, r, indexing='ij'); return p, float((p * (X ** 2 + Y ** 2)).sum()), float(p.sum())


def landau(V, kx, ky, M):
    """one flux unit per cell a x a = 2 pi l^2: plane waves of the potential act on the Landau levels through Laguerre polynomials and, on the guiding centre, as a pure sign and phase. V: {(i, j): complex}"""
    q0 = 2 * PI / np.sqrt(2 * PI); H = np.zeros((len(kx), M, M), complex) + np.diag(np.arange(M) + .5)
    lf = np.concatenate([[0], np.cumsum(np.log(np.arange(1, M)))])
    for (i, j), v in V.items():
        qx, qy = i * q0, j * q0; t = (qx * qx + qy * qy) / 2; z = (1j * qx - qy) / np.sqrt(2); F = np.zeros((M, M), complex)
        for a in range(M):
            for b in range(a + 1):                                                                                          # <a| e^{iq.r} |b>, a >= b
                d = a - b; Lg = [1., 1 + d - t]
                for s in range(1, b): Lg.append(((2 * s + 1 + d - t) * Lg[s] - (s + d) * Lg[s - 1]) / (s + 1))
                F[a, b] = np.exp((lf[b] - lf[a]) / 2 - t / 2) * z ** d * Lg[b]; F[b, a] = np.exp((lf[b] - lf[a]) / 2 - t / 2) * (-np.conj(z)) ** d * Lg[b]
        g = (-1) ** (i * j) * np.exp(1j * (i * ky - j * kx)); H = H + v * g[:, None, None] * F
    return H


if __name__ == '__main__':
    t0 = time.time(); R = {}; rng = np.random.default_rng(1980); N = 48 if quick else 96; r = []; m = 24 if quick else 150
    while len(r) < m:
        lv = 2 + len(r) % 3; H = dice(lv, rng); g = np.diff(np.linalg.eigvalsh(H(*net(24, .1))), axis=-1).min(); g = nearest(H, 40, 12).min() if g > .2 else g
        if g < .2: continue
        x, y = net(N, .1); C = tiles(states(H, *net(48, .1))[1]).sum((0, 1)) / 2 / PI; l = int(rng.integers(lv)); gx, gy, gxy = metric(H, x, y, l); w = (2 * PI / N) ** 2; r.append([lv, l, round(float(C[l])), float((gx + gy).sum() * w / 2 / PI), float(np.sqrt(np.maximum(gx * gy - gxy ** 2, 0)).sum() * w / PI)])
    R['bound'] = r; q = np.array(r); print('%d random crystals: sum of the metric / 2 pi less |C| at least %.3f; volume less |C| at least %.4f; |C| up to %d' % (len(r), (q[:, 3] - abs(q[:, 2])).min(), (q[:, 4] - abs(q[:, 2])).min(), abs(q[:, 2]).max()))
    D = np.linspace(-1, 1, 40 if quick else 100); h = []
    for d in D: H = sheet(d, .18, .1); x, y = net(N, .013, .017); gx, gy, gxy = metric(H, x, y); w = (2 * PI / N) ** 2; h.append([float(d), float(tiles(states(H, x, y)[1])[..., 0].sum() / 2 / PI), float(np.sqrt(np.maximum(gx * gy - gxy ** 2, 0)).sum() * w / PI), float((gx + gy).sum() * w / 2 / PI)])
    R['article'] = h; j = int(np.argmin(abs(D + .2))); print('crystal of the article, delta = %.2f: number %.3f, volume %.3f, metric / 2 pi %.3f; volume at least |C|: %s' % (*h[j], all(q[2] > abs(q[1]) - .02 for q in h))); R['room'] = {}; L = 48
    for d in (.5, 1., 2., 3., 4.6, 5., 6., 8.):
        H = sheet(d); p, r2, s = room(H, L); C = tiles(states(H, *net(48, .1))[1])[..., 0].sum() / 2 / PI; x, y = net(L); gx, gy, _ = metric(H, x, y); R['room'][str(d)] = dict(C=float(C), disc=PI * r2, total=s, metric=float((gx + gy).sum() * (2 * PI / L) ** 2 / 2 / PI), near=np.round(p[np.ix_(np.arange(-5, 6), np.arange(-5, 6))], 6).tolist()); q = R['room'][str(d)]; print('room, delta = %.1f: number %.0f, empty disc %.3f cells (from the metric %.3f), one electron missing: %.6f' % (d, abs(q['C']), q['disc'], q['metric'], s))
    R['line'] = [[float(d), float(sum(z.sum() for z in metric(sheet(d), *net(48, .1))[:2]) * (2 * PI / 48) ** 2 / 2 / PI)] for d in np.linspace(.4, 8, 20 if quick else 77)]                        # the same area from the metric alone, for a line
    M = 24; n = 6 if quick else 12; a = (np.arange(n) + .5) * 2 * PI / n; kx, ky = (z.ravel() for z in np.meshgrid(a, a)); c = []; base = [(1, 0), (0, 1), (1, 1), (1, -1), (2, 0), (0, 2)]
    for i in range(12 if quick else 120):
        amp = rng.uniform(0, 1.2); u = rng.normal(size=6) + 1j * rng.normal(size=6); u *= amp / np.linalg.norm(u); V = {}
        for g, z in zip(base, u): V[g] = z; V[(-g[0], -g[1])] = np.conj(z)
        E = np.linalg.eigvalsh(landau(V, kx, ky, M)); c.append([float(amp), float((E[:, 1] - E[:, 0]).min())])
    c = np.array(c); R['ceiling'] = c.tolist(); E = np.linalg.eigvalsh(landau({}, kx, ky, M)); print('ceiling: gap / ceiling without potential %.6f; %d potentials by dice: largest %.4f, smallest %.3f' % ((E[:, 1] - E[:, 0]).min(), len(c), c[:, 1].max(), c[:, 1].min()))
    json.dump(R, open(OUT + '.json', 'w')); print('%.0f s' % (time.time() - t0))
