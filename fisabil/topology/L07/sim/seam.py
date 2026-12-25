"""seam.py OUT : where the zero of the clock hands cannot be chosen (Lecture 7; Dirac 1931, Wu and Yang 1975, Kohmoto 1985).
Lower level of the crystal of tiles.py (knob delta), state n(k) = two hands a, b.
  whirls   the zero of the clock is fixed by a test state v: the number <v|n(k)> is made real and positive at every momentum. Where it vanishes the choice fails: the hands whirl round this point. Position and direction of turning of every whirl, for 200 test states by dice and three crystals
  dice     the same for 40 random crystals with three levels, every level: sum of the whirls against the number from the tiles
  film     the crystal of the article of 2023 (Yi et al.; knob -0.2, bridges 0.18 and 0.10 in its unit of energy): the test state goes from (1, 0) to (0, 1), that is from the rule "hand a points up" to the rule "hand b points up": the whirls run, are born in pairs and vanish in pairs; the sum stays
  clean    a crystal with number zero: a test state without any whirl
  seam     the same crystal, two choices, "hand a points up" and "hand b points up": along the line where both hands have the same length the angle between the two choices is followed
  picture  the article of 2023: phase between the two hands on the momentum surface, the four points where one of the hands vanishes"""
import sys, json, time, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tiles import np, PI, S, sheet, dice, tiles, net, states
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/seam'; quick = 'quick' in sys.argv; wrap = lambda x: (np.asarray(x) + PI) % (2 * PI) - PI


def whirls(n, v):
    """n[i, j, :] states at the corners of a closed net, v test state. In the choice <v|n> > 0 the turning of the hands along every edge is an angle between -pi and pi. Round a tile these four angles and the tile phase add up to a whole number of turns: not zero = a whirl inside"""
    f = (v.conj() * n).sum(-1); m = n * np.exp(-1j * np.angle(f))[..., None]; e = [np.angle((m.conj() * np.roll(m, -1, s)).sum(-1)) for s in (0, 1)]; round_ = e[0] + np.roll(e[1], -1, 0) - np.roll(e[0], -1, 1) - e[1]
    return np.round((round_ + tiles(m[..., None])[..., 0]) / 2 / PI).astype(int)


def state(th, ph): return np.array([np.cos(th / 2), np.exp(1j * ph) * np.sin(th / 2)])


low = lambda H, x, y: states(H, x, y)[1][..., 0]


def places(H, v, N, sx=.013, sy=.017):
    """whirls of one test state: [kx, ky, direction]"""
    x, y = net(N, sx, sy); w = whirls(low(H, x, y), v); i, j = np.nonzero(w); return [[float(x[a, b] + PI / N), float(y[a, b] + PI / N), int(w[a, b])] for a, b in zip(i, j)]


def exact(H, v, x, y, s, w=2 * PI / 90):
    """the place of a whirl: smallest |<v|n>| on finer and finer nets round it: [kx, ky, direction, what is left]"""
    for _ in range(14): u = np.linspace(-1, 1, 7) * w; a, b = np.meshgrid(x + u, y + u, indexing='ij'); f = abs((v.conj() * low(H, a, b)).sum(-1)); i, j = np.unravel_index(f.argmin(), f.shape); x, y, w = a[i, j], b[i, j], w * .45
    return [round(float(x) % (2 * PI), 5), round(float(y) % (2 * PI), 5), s, float(f.min())]


if __name__ == '__main__':
    t0 = time.time(); R = {}; rng = np.random.default_rng(1931); N = 60; R['whirls'] = {}
    for delta in (1., -1., 5.):
        H = sheet(delta); n = low(H, *net(N, .013, .017)); C = tiles(n[..., None]).sum() / 2 / PI; r = []
        for _ in range(40 if quick else 200): w = whirls(n, state(np.arccos(rng.uniform(-1, 1)), rng.uniform(0, 2 * PI))); r.append([int((w > 0).sum()), int((w < 0).sum()), int(w.sum())])
        r = np.array(r); R['whirls'][str(delta)] = dict(C=float(C), runs=r.tolist()); print('delta %+.0f: number %+.6f; %d test states: turning one way 0 to %d whirls, the other way 0 to %d, sums %s; without any whirl: %d' % (delta, C, len(r), r[:, 0].max(), r[:, 1].max(), sorted(set(r[:, 2].tolist())), (r[:, :2].sum(1) == 0).sum()))
    good = tot = 0
    for _ in range(10 if quick else 40):
        H = dice(3, rng); V = states(H, *net(72, .1))[1]
        for l in range(3): v = rng.normal(size=3) + 1j * rng.normal(size=3); w = whirls(V[..., l], v / np.linalg.norm(v)); good += int(w.sum()) == int(np.round(tiles(V[..., l:l + 1]).sum() / 2 / PI)); tot += 1
    R['dice'] = [good, tot]; print('random crystals with three levels: sum of the whirls = number from the tiles in %d of %d cases' % (good, tot))
    H = sheet(-.2, .18, .1); F = []; M = 60 if quick else 240                                                            # the crystal of the article: from the rule "hand a points up" (th = 0) to the rule "hand b points up" (th = pi)
    for i in range(M + 1): u = i / M; v = state(PI * u, .6 + 2.4 * PI * u); F.append([exact(H, v, *q) for q in places(H, v, 90)])
    R['film'] = F; s = {sum(q[2] for q in f) for f in F}; print('film: %d steps from the first rule to the second, sums %s, whirls at one moment %d to %d, largest hand length left at a whirl %.0e' % (M, sorted(s), min(map(len, F)), max(map(len, F)), max(q[3] for f in F for q in f)))
    x = np.linspace(0, 2 * PI, 721); r = []                                                                              # the same crystal: the line d_z = 0 round the point (0, 0)
    for q in x:                                                                                                           # radius of the line in the direction q
        lo, hi = 0., PI
        for _ in range(50): m = (lo + hi) / 2; lo, hi = (m, hi) if H.d(m * np.cos(q), m * np.sin(q))[2] > 0 else (lo, m)
        r.append(lo)
    r = np.array(r); n = low(H, r * np.cos(x), r * np.sin(x)); chi = np.unwrap(np.angle(n[:, 1] / n[:, 0])); R['seam'] = dict(angle=x[::6].tolist(), chi=(chi - chi[0])[::6].tolist(), radius=r[::6].tolist(), same=float(abs(abs(n[:, 0]) - abs(n[:, 1])).max()), turns=float((chi[-1] - chi[0]) / 2 / PI)); C = tiles(low(H, *net(24, .1))[..., None]).sum() / 2 / PI
    print('seam (both hands equally long within %.0e): the angle between the two choices turns by %+.6f turns; number from the tiles %+.6f' % (R['seam']['same'], R['seam']['turns'], C))
    a = places(H, state(0., 0.), 90); b = places(H, state(PI, 0.), 90); R['picture'] = dict(a=a, b=b); f = lambda q: ', '.join('(%.2f, %.2f) %+d' % (x / PI, y / PI, s) for x, y, s in q); print('whirls when hand a points up (in units of pi):', f(a), '; when hand b does:', f(b))
    n = low(H, *net(96)); R['phase'] = np.round(np.angle(n[..., 1] / np.where(abs(n[..., 0]) < 1e-9, 1e-9, n[..., 0])), 3).tolist(); R['up'] = np.round(abs(n[..., 0]) ** 2, 3).tolist()
    json.dump(R, open(OUT + '.json', 'w')); print('%.0f s' % (time.time() - t0))
