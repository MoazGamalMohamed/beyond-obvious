"""tiles.py OUT : the phases of small loops on the closed surface of momentum (Lecture 7; Fukui, Hatsugai, Suzuki 2005).
A state is known at the corners of the tiles only. The phase of a tile is the phase of the product of the four overlaps round it, minus sign as in Lecture 6. No derivative, no smooth choice of the clock hands.
  sheet    the crystal of Lecture 5 with a knob delta: H = d.sigma, d(kx, ky) = ( -sin kx, sin ky, delta/2 + cos kx + cos ky ) (unit: the bridge), lower level
  sixteen  4 x 4 tiles: the phase of every tile in degrees and the true flux through it (each tile cut into 60 x 60 small ones); the same with other values of delta; the sums
  map      the crystal of the article of 2023 (Yi et al.; knob -0.2, bridges 0.18 and 0.10 in its unit of energy): tile phase / area of the tile on 64 x 64 tiles
  coarse   n x n tiles, n = 3 ... 24: sum of the tile phases / 2 pi against the ordinary sum of the curvature at the same n x n points
  dice     random crystals with 2, 3 and 4 levels, bridges by dice up to the second neighbour: whole number of every level from the tiles, against the curvature added up from the formula with the energy gaps; sum over the levels
  halves   one tile of a crystal with three levels, its side cut in half again and again: phase / area against the curvature from the formula at its middle
  hands    the zero of the clock chosen by dice at every corner: change of the tile phases
  enough   how coarse may the tiles be? For every net the smallest |<n|n'>|^2 between any two points of one tile is found; is the number right whenever it is above 1/2?
  push     Schroedinger's equation: the state of a crystal with three levels is led slowly round every one of 8 x 8 tiles; phase after the loop less the clock part, added over all tiles"""
import sys, json, time, os
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
import numpy as np
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/tiles'; quick = 'quick' in sys.argv; PI = np.pi
S = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]], complex)


def sheet(delta, b=1., a=1.):
    d = lambda x, y: np.stack(np.broadcast_arrays(-a * np.sin(x), a * np.sin(y), delta / 2 + b * (np.cos(x) + np.cos(y))), -1); H = lambda x, y: np.einsum('...i,ijk->...jk', d(x, y), S); H.d = d; return H


def dice(levels, rng):
    """random crystal: a table for every bridge to the neighbours (1,0), (0,1), (1,1), (1,-1), levels pulled apart a little at every atom"""
    c = lambda: (rng.normal(size=(levels, levels)) + 1j * rng.normal(size=(levels, levels))) / 2; T = [c() for _ in range(4)]; h = c(); h = h + h.conj().T + np.diag(np.arange(levels) * 2.); R = [(1, 0), (0, 1), (1, 1), (1, -1)]

    def H(x, y, d=None):
        x, y = np.broadcast_arrays(x, y); M = np.zeros(x.shape + (levels, levels), complex) + (h if d is None else 0)
        for t, r in zip(T, R): e = np.exp(1j * (r[0] * x + r[1] * y))[..., None, None] * (1 if d is None else 1j * r[d]); M = M + e * t + np.conj(np.swapaxes(e * t, -1, -2))
        return M
    return H


def tiles(n):
    """phases of all tiles of a closed n x n net; n[..., i, level] = state at the corner"""
    o = lambda a, b: (a.conj() * b).sum(-2); r = lambda a, s: np.roll(a, -1, s); p = r(n, 0); q = r(p, 1); s = r(n, 1); return -np.angle(o(n, p) * o(p, q) * o(q, s) * o(s, n))


def one_tile(H, x, y, side, level=0):
    """phase of a single tile with the middle (x, y)"""
    a, b = x + side / 2 * np.array([-1, 1, 1, -1]), y + side / 2 * np.array([-1, -1, 1, 1]); n = np.linalg.eigh(H(a, b))[1][..., level]; return float(-np.angle(np.prod([n[i].conj() @ n[(i + 1) % 4] for i in range(4)])))


def net(n, sx=0., sy=None): k = 2 * PI * np.arange(n) / n; return np.meshgrid(k + sx, k + (sx if sy is None else sy), indexing='ij')


def states(H, x, y): return np.linalg.eigh(H(x, y))


def curvature(H, x, y, dH):
    """formula with the gaps: F_n = -2 Im sum_m <n|dxH|m><m|dyH|n> / (E_n - E_m)^2"""
    E, V = states(H, x, y); W = np.conj(np.swapaxes(V, -1, -2)); a, b = W @ dH(x, y, 0) @ V, W @ dH(x, y, 1) @ V; g = E[..., :, None] - E[..., None, :]; g[..., np.arange(E.shape[-1]), np.arange(E.shape[-1])] = np.inf; return -2 * np.imag(a * np.swapaxes(b, -1, -2) / g ** 2).sum(-1), E


def nearest(H, n=48, best=6):
    """smallest distance between neighbouring levels on the whole torus: a net, then finer and finer patches round its smallest values"""
    x, y = net(n, .1); E = np.linalg.eigvalsh(H(x, y)); out = []
    for j in range(E.shape[-1] - 1):
        g = E[..., j + 1] - E[..., j]; q = np.argsort(g, axis=None)[:best]; X, Y, w = x.ravel()[q], y.ravel()[q], 2 * PI / n
        for _ in range(7):
            u = np.linspace(-1, 1, 7) * w; a, b = X[:, None, None] + u[:, None], Y[:, None, None] + u; e = np.linalg.eigvalsh(H(a, b)); g = (e[..., j + 1] - e[..., j]).reshape(best, -1); k = g.argmin(1); X, Y, w = X + u[k // 7], Y + u[k % 7], w * .4
        out.append(g.min())
    return np.array(out)


def closest(H, n, m=4):
    """for a net of n x n tiles: numbers of the levels from the corners alone, and the smallest |<n|n'>|^2 between any two points of one tile (m + 1 points on every side, rim included)"""
    V = states(H, *net(n * m, .1))[1]; c = tiles(V[::m, ::m]).sum((0, 1)) / 2 / PI; k = np.r_[np.arange(n * m), 0]; W = np.moveaxis(np.lib.stride_tricks.sliding_window_view(V[np.ix_(k, k)], (m + 1, m + 1), axis=(0, 1))[::m, ::m], 3, 2)   # tile, tile, level, component, point, point
    W = W.reshape(W.shape[:4] + (-1,)); o = abs(np.einsum('...ci,...cj->...ij', W.conj(), W)) ** 2; return c, o.min((0, 1, 3, 4))


def dsheet(H, h=1e-5): return lambda x, y, d: (H(x + h * (d == 0), y + h * (d == 1)) - H(x - h * (d == 0), y - h * (d == 1))) / 2 / h


def slow_tiles(H, n, T, steps, level=0):
    """every tile at once: Schroedinger's equation (hbar = 1) while the momentum goes round the tile, at rest at both ends; then the same tile the other way round. The clock is the same in both directions, the road part changes its sign: half the difference is the road part"""
    x0, y0 = net(n, .2); L = 2 * PI / n; f = lambda u: u - np.sin(2 * PI * u) / 2 / PI; a, b = [0, 1, 1, 0, 0], [0, 0, 1, 1, 0]; u5 = [0, .25, .5, .75, 1]; E, V = states(H, x0, y0); p0 = V[..., level]; dt = T / steps; out = []; lost = 0.
    for sx, sy in ((a, b), (b, a)):
        p = p0.copy(); clock = 0.
        for i in range(steps): u = f((i + .5) / steps); E, V = states(H, x0 + L * np.interp(u, u5, sx), y0 + L * np.interp(u, u5, sy)); p = (V @ (np.exp(-1j * E * dt)[..., None] * (np.conj(np.swapaxes(V, -1, -2)) @ p[..., None])))[..., 0]; clock = clock + E[..., level] * dt
        o = (p0.conj() * p).sum(-1); out.append((np.angle(o) + clock + PI) % (2 * PI) - PI); lost = max(lost, float((1 - abs(o) ** 2).max()))
    return (out[0] - out[1]) / 2, lost


if __name__ == '__main__':
    t0 = time.time(); R = {}; m = 24 if quick else 60; two = lambda H, x, y: states(H, x, y)[1]; R['sixteen'] = {}
    for delta in (.4, 1., 1.6, 2.6, -1.):
        H = sheet(delta); x, y = net(4, .4, .5); g = np.degrees(tiles(two(H, x, y))[..., 0]); k = (np.arange(4 * m) + .5) * 2 * PI / 4 / m; F = curvature(H, *np.meshgrid(k + .4, k + .5, indexing='ij'), dsheet(H))[0][..., 0] * (2 * PI / 4 / m) ** 2; F = np.degrees(F.reshape(4, m, 4, m).sum((1, 3))); R['sixteen'][str(delta)] = [g.tolist(), F.tolist()]
        print('delta %+.1f, 16 tiles: phases %s (sum %d); sum %.9f degrees; true flux %s, sum %.4f; largest error of one tile %.0f degrees' % (delta, np.round(g).astype(int).ravel().tolist(), np.round(g).sum(), g.sum(), np.round(F).astype(int).ravel().tolist(), F.sum(), abs(g - F).max()))
    H = sheet(-.2, .18, .1); g = tiles(two(H, *net(64)))[..., 0]; R['map'] = np.round(g / (2 * PI / 64) ** 2, 4).tolist(); print('crystal of the article: curvature from %.2f to %.2f, sum %.6f turns' % (g.min() / (2 * PI / 64) ** 2, g.max() / (2 * PI / 64) ** 2, g.sum() / 2 / PI))
    R['coarse'] = {}
    for delta in (1., 3.):
        H = sheet(delta); r = []
        for n in range(3, 25): x, y = net(n, .5); r.append([n, float(tiles(two(H, x, y))[..., 0].sum() / 2 / PI), float(curvature(H, x, y, dsheet(H))[0][..., 0].sum() * (2 * PI / n) ** 2 / 2 / PI)])
        R['coarse'][str(delta)] = r; print('delta %.0f: n, tiles, ordinary sum:' % delta, '; '.join('%d %.6f %.3f' % tuple(q) for q in r if q[0] in (3, 4, 5, 6, 8, 12, 24)))
    rng = np.random.default_rng(2005); N = 45 if quick else 300; D = []; bad = thrown = 0
    while len(D) < N:
        lv = 2 + len(D) % 3; H = dice(lv, rng); g = np.diff(np.linalg.eigvalsh(H(*net(24, .1))), axis=-1).min(); g = nearest(H, 40, 12).min() if g > .2 else g
        if g < .2: thrown += 1; continue                                                                                  # two levels nearly touch: throw the dice again
        C = tiles(two(H, *net(48, .1))).sum((0, 1)) / 2 / PI
        for n in (48, 96, 192, 288):                                                                                       # ordinary sum: finer until it settles
            f = curvature(H, *net(n, .1), H)[0].sum((0, 1)) * (2 * PI / n) ** 2 / 2 / PI
            if abs(C - f).max() < .01: break
        D.append(dict(levels=lv, C=[float(c) for c in C], f=[float(c) for c in f], gap=float(g), n=n)); bad += abs(C - f).max() >= .01
    allC = np.concatenate([d['C'] for d in D]); R['dice'] = D; print('%d random crystals (%d thrown again), %d levels: distance of the tile sums from whole numbers at most %.0e; numbers from %d to %d; ordinary sum agrees within %.3f; sum over the levels of one crystal at most %.0e; not decided: %d' % (N, thrown, len(allC), abs(allC - np.round(allC)).max(), allC.min().round(), allC.max().round(), max(np.abs(np.array(d['C']) - d['f']).max() for d in D), max(abs(sum(d['C'])) for d in D), bad))
    H = dice(3, rng); x, y = net(8, .2); V = two(H, x, y); g = tiles(V); w = tiles(V * np.exp(1j * rng.uniform(0, 2 * PI, V.shape[:2] + (1, 3)))); R['hands'] = float(abs(g - w).max()); print('zero of the clock by dice at every corner: tile phases change by at most %.0e' % R['hands'])
    r2 = np.random.default_rng(74); met = [0, 0]; other = [0, 0]                                                        # own dice, so that the parts below stay the same
    for k in range(90 if quick else 900):
        lv = 2 + k % 3; H = dice(lv, r2)
        if np.diff(np.linalg.eigvalsh(H(*net(48, .1))), axis=-1).min() < .3: continue
        C = np.round(tiles(two(H, *net(72, .1))).sum((0, 1)) / 2 / PI)
        for n in (4, 6, 8, 12, 16, 24): c, o = closest(H, n); ok = np.round(c) == C; met[0] += int((o > .5).sum()); met[1] += int(ok[o > .5].sum()); other[0] += int((o <= .5).sum()); other[1] += int(ok[o <= .5].sum())
    R['enough'] = dict(met=met, other=other); print('states of one tile closer than |<n|n\'>|^2 = 1/2: number right in %d of %d nets; other nets: %d of %d' % (met[1], met[0], other[1], other[0]))
    H = dice(3, np.random.default_rng(8)); c = (3.865, 2.818); f = float(curvature(H, np.array([c[0]]), np.array([c[1]]), H)[0][0, 0]); r = [[1.6 / 2 ** j, one_tile(H, *c, 1.6 / 2 ** j) / (1.6 / 2 ** j) ** 2] for j in range(8)]; R['halves'] = dict(at=c, formula=f, points=r); print('one tile, side cut in half: phase / area', ' '.join('%.3f' % q[1] for q in r), '; formula %.3f' % f)
    x, y = net(8, .2); o = tiles(two(H, x, y)); gap = np.diff(states(H, *net(200, .2))[0], axis=-1).min((0, 1)); R['push'] = dict(gap=gap.tolist())
    for level in (0, 1):
        a, P = slow_tiles(H, 8, 120 if quick else 500, 1200 if quick else 5000, level); R['push'][str(level)] = dict(sum=float(a.sum() / 2 / PI), overlaps=float(o[..., level].sum() / 2 / PI), leave=P, largest=float(np.degrees(abs(a).max())), against=float(np.degrees(abs(a - o[..., level]).max())), phases=np.degrees(a).tolist())
        q = R['push'][str(level)]; print('three levels, level %d led slowly round 64 tiles: sum of the phases %.4f turns (overlaps %.4f), largest single phase %.0f degrees, lost to other levels at most %.0e' % (level + 1, q['sum'], q['overlaps'], q['largest'], q['leave']))
    json.dump(R, open(OUT + '.json', 'w')); print('%.0f s' % (time.time() - t0))
