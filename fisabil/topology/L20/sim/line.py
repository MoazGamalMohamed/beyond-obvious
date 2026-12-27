"""line.py OUT.json [quick]: a sandwich that is thin (5.5 nm) on one side and thick (7.3 nm) on the other, with no edge between them. Where does the street run?

All eight amplitudes of well.py are kept; the thickness d(y) changes smoothly from place to place. The picture repeats along y, so there are two lines: thin -> thick and thick -> thin.
Basis: the 24 levels at k = 0 of a layer 6.2 nm thick that lie nearest to the gap (one mirror half = arrow up), times plane waves along y.  H(y, ky) is written with ky on both sides of every number that depends on y.
Nothing here knows a mass, a Chern number or a boundary condition: the walls at the edge of the sample, which need their own law, do not appear.
Result: two and only two levels inside the gap that both sides share, one on every line, and the two run in opposite directions.   Formula of the lecture for the speed on such a line: dE/dk = v."""
import json, sys, time, numpy as np, well
Q = 'quick' in sys.argv; NB, BOX, D1, D2, D0 = 36, 280., 55., 73., 62.; WP, SOFT = 4000., 100.; M, NQ = (16, 48) if Q else (24, 60); say = lambda *a: print(*a, flush=True)
even = np.where(np.arange(NB) % 2 == 0, 1, -1); KEEP = np.concatenate([np.where(even == s)[0] + i * NB for i, s in enumerate((1, -1, 1, -1, 1, -1, -1, 1))])
half = lambda d, kx, ky: well.matrix(d, kx, ky, nb=NB, axial=True, wall=(BOX - d) / 2)[np.ix_(KEEP, KEEP)]                          # the same box for every thickness, so that the waves are the same


def middle(d): L = well.ladder(d, nb=NB, wall=(BOX - d) / 2); return (L['E1'] + L['H1']) / 2


def basis(): e, v = np.linalg.eigh(half(D0, 0, 0)); return v[:, np.sort(np.argsort(abs(e - middle(D0)))[:M])]


def parts(d, V):
    """H = H0 + kx X + ky Y + kx^2 XX + ky^2 YY + kx ky XY in this basis"""
    h = 1e-3; P = lambda A: V.conj().T @ A @ V; H0 = half(d, 0, 0); a, b, c, g = half(d, h, 0), half(d, -h, 0), half(d, 0, h), half(d, 0, -h); return [P(H0), P((a - b) / (2 * h)), P((c - g) / (2 * h)), P((a + b - 2 * H0) / (2 * h * h)), P((c + g - 2 * H0) / (2 * h * h)), P((half(d, h, h) - a - c + H0) / (h * h))]


V = basis(); DS = np.linspace(D1 - .01, D2 + .01, 13); T = [parts(d, V) for d in DS]; NY = 4 * NQ; Y = np.arange(NY) * WP / NY; S = .5 * (np.tanh((Y - WP / 4) / SOFT) - np.tanh((Y - 3 * WP / 4) / SOFT)); DY = D1 + (D2 - D1) * S; j = np.clip(np.searchsorted(DS, DY) - 1, 0, 11); w = (DY - DS[j]) / (DS[1] - DS[0]); n = np.arange(-(NQ // 2), NQ // 2 + 1); q = 2 * np.pi * n / WP; K = np.subtract.outer(n, n) % NY; F = []
for a in range(6): A = np.array([t[a] for t in T]); F.append((np.fft.fft(A[j] * (1 - w)[:, None, None] + A[j + 1] * w[:, None, None], axis=0) / NY)[K].transpose(0, 2, 1, 3).reshape(len(q) * M, len(q) * M))
KY = np.repeat(q, M); SUM, PRO = (KY[:, None] + KY[None]) / 2, KY[:, None] * KY[None]; WAVE = np.exp(1j * np.outer(Y, q))


def levels(kx):
    H = F[0] + kx * F[1] + SUM * F[2] + kx * kx * F[3] + PRO * F[4] + kx * SUM * F[5]; e, u = np.linalg.eigh((H + H.conj().T) / 2); return e, u


if __name__ == '__main__':
    t0 = time.time(); e1 = np.sort([np.linalg.eigvalsh(p[0]) for p in (T[0], T[-1])], 1); mid = lambda e, d: (e[e < middle(d)].max(), e[e > middle(d)].min()); g = [mid(e1[0], D1), mid(e1[1], D2)]; lo, hi = max(g[0][0], g[1][0]), min(g[0][1], g[1][1]); say('gap of the thin side %.1f ... %.1f, of the thick side %.1f ... %.1f, shared %.1f ... %.1f meV' % tuple(1e3 * x for x in (*g[0], *g[1], lo, hi)))
    ks = np.linspace(-.006, .006, 5 if Q else 13); rec = []
    for k in ks:
        e, u = levels(k); i = np.flatnonzero((e > lo - .03) & (e < hi + .03)); p = abs(np.tensordot(WAVE, u[:, i].reshape(len(q), M, -1), 1)) ** 2; p = p.sum(1); p /= p.sum(0); near = lambda y0: p[abs(Y - y0) < 250].sum(0); rec.append(dict(k=float(k), E=e[i].tolist(), left=near(WP / 4).tolist(), right=near(3 * WP / 4).tolist()))
        if abs(k) < 1e-9: st = (e[i], p, near(WP / 4) - near(3 * WP / 4), near(WP / 4) + near(3 * WP / 4))
    # the two streets: for every k the level with the largest weight on each line
    e, p, d, s = st; inside = np.flatnonzero((e > lo) & (e < hi)); say('levels inside the shared gap at kx = 0:', np.round(1e3 * e[inside], 2), ' share within 25 nm of the two lines', np.round(s[inside], 2)); near0 = float(e[inside].mean())
    def street(side):
        o = [];
        for r in rec: E, W = np.array(r['E']), np.array(r[side]) - .3 * np.array(r['right' if side == 'left' else 'left']); i = int(np.argmax(W - 40 * abs(E - near0 - (1 if side == SIDE else -1) * 3.6 * .8 * r['k']))); o.append(E[i])
        return np.array(o)
    best = None
    for SIDE in ('left', 'right'):
        a, b = street('left'), street('right'); c = np.abs(np.diff(a, 2)).sum() + np.abs(np.diff(b, 2)).sum(); best = (c, a, b, SIDE) if best is None or c < best[0] else best
    _, a, b, SIDE = best; m = abs(ks) < .0035; va, vb = np.polyfit(ks[m], a[m], 1)[0], np.polyfit(ks[m], b[m], 1)[0]; say('speed on the line thin -> thick %.2f, on the line thick -> thin %.2f eV A;  v of the lecture between %.2f and %.2f' % (va, vb, well.pair(D2)['A'], well.pair(D1)['A']))
    pr = p[:, inside].sum(1); out = dict(y=Y.tolist(), d=DY.tolist(), share=(pr / pr.max()).tolist(), k=ks.tolist(), rec=rec, thin2thick=a.tolist(), thick2thin=b.tolist(), gap=[lo, hi], gaps=[list(map(float, x)) for x in g], inside=e[inside].tolist(), near=s[inside].tolist(), v=[float(va), float(vb)]); json.dump(out, open(sys.argv[1], 'w')); say('done in %.0f s' % (time.time() - t0))
