"""signs.py OUT.json : four signs instead of a whole trip.
road : the sandwich of Lecture 20 on a lattice, m from +2 to -10 (b = 1): the order of the two lifts at the four special momenta, the places of the pair at k = 0 and pi, odd or even by four programs
hgte : the real numbers of the HgTe wells of Lecture 20 (5.5 and 7.3 nm), with the bridge of 1.6 meV that turns the arrow and breaks the centre of symmetry
map  : m against the strength of the bridges that break the centre of symmetry: no signs any more, but the answer is still there until the gap closes"""
import json, sys
from multiprocessing import Pool
import numpy as np
from model import *
from four import tiles
from flow import follow, levels

G4 = ((0, 0), (np.pi, 0), (0, np.pi), (np.pi, np.pi)); PAR = np.diag([1., -1, 1, -1])


def signs(h):
    s = []
    for a, b in G4: u = filled(h, a, b); s.append(int(np.sign(np.linalg.eigvalsh(u.conj().T @ PAR @ u)[0])))
    return s


def floor(h, M=48, seeds=4, zoom=9):
    """the smallest gap between the filled and the empty levels: a grid over the momenta, then a finer and finer look around the lowest places of the grid (a touching of two levels between the grid points is not missed)."""
    k = 2 * np.pi * np.arange(M) / M; a, b = np.meshgrid(k, k[:M // 2 + 1], indexing='ij'); E = np.linalg.eigvalsh(bloch(h, a, b)); n = E.shape[-1] // 2; G = E[..., n] - E[..., n - 1]; order = np.argsort(G, axis=None); P = []
    for i in order:
        p = np.array([a.flat[i], b.flat[i]])
        if all(np.abs(np.angle(np.exp(1j * (p - q)))).max() > 3.1 * np.pi / M * 2 for q in P): P.append(p)
        if len(P) == seeds: break
    best = G.min(); r = 2 * np.pi / M; t = np.linspace(-1, 1, 5)
    for _ in range(zoom):
        for j, p in enumerate(P):
            x, y = np.meshgrid(p[0] + r * t, p[1] + r * t, indexing='ij'); E = np.linalg.eigvalsh(bloch(h, x, y)); g = E[..., n] - E[..., n - 1]; i = int(g.argmin()); P[j] = np.array([x.flat[i], y.flat[i]]); best = min(best, g.min())
        r /= 1.9
    return float(best)


def spot(q):
    """one place of the map: the smallest gap, and odd or even by two programs if the gap is open"""
    m, x = q; h = sandwich(m, 1., 1.4, bia=x * .6, rashba=x); g = floor(h); return [g, midpoint(h, 48, 61)[0], tiles(h)] if g > .03 else [g, -1, -1]


def ask(h, M=60, N=61):
    Y = [places(h, k, M) for k in np.linspace(0, np.pi, N)]; return crossings(Y)[0], midpoint(h, M, N)[0], tiles(h), Y[0], Y[-1]


if __name__ == '__main__':
    out = {}; R = []
    for m in np.round(np.arange(2, -10.01, -.5), 3):
        h = sandwich(m, 1., 1.4, lam=.4); g = gap(h, 32)[1]; s = signs(h) if g > .02 else None; r = dict(m=float(m), E=[float(m), float(m + 4), float(m + 4), float(m + 8)], gap=round(float(g), 3), s=s)
        if s: f, c, t, a, b = ask(h); r.update(nu=f, middle=c, tiles=t, product=int(np.prod(s) < 0), y0=round(float(np.mod(a[0] + .25, 1) - .25), 3), y1=round(float(np.mod(b[0] + .25, 1) - .25), 3))
        R.append(r)
    K = np.linspace(0, np.pi, 41); out['film'] = dict(k=K.round(4).tolist(), m=[], E=[], P=[], T=[])                                # the border of a strip while m goes down
    for m in np.linspace(1.5, -9.5, 34): q = levels(sandwich(m, 1., 1.4, lam=.4), K, 24, 0., n=4, both=True); out['film']['m'].append(round(float(m), 3)); [out['film'][x].append(q[x]) for x in 'EPT']
    for name, m in (('odd', -2.), ('even', 1.)):                          # with a centre the two places are y and -y at every k
        h = sandwich(m, 1., 1.4, lam=.4); L = follow([places(h, k, 60) for k in np.linspace(0, np.pi, 121)]); out['pair_' + name] = np.round(L.T, 4).tolist(); print('centre of symmetry, m =', m, ': largest |y1 + y2 - whole number| %.0e' % np.abs(L.sum(1) - np.rint(L.sum(1))).max())
    out['road'] = R; bad = [r['m'] for r in R if r['s'] and len({r['nu'], r['middle'], r['tiles'], r['product']}) > 1]; print('road:', [(r['m'], r['s'], r.get('nu')) for r in R if r['s'] and r['m'] in (1, -2, -6, -9)], ' programs differ at', bad); print('      gap closed at m =', [r['m'] for r in R if not r['s']])
    J = json.load(open(sys.argv[2])) if len(sys.argv) > 2 else None; a0 = 30.; W = []
    for d, m, v in ((5.5, .0085, 3.848), (7.3, -.01305, 3.589)):
        b, dz = 68.6, .0016
        for z in (0., dz):
            h = sandwich(m, b / a0 ** 2, v / a0, bia=z); f, c, t, y0, y1 = ask(h, 400, 121); W.append(dict(d=d, dz=z, m=m, gap=round(float(gap(h, 240)[1]) * 1e3, 2), signs=signs(h) if not z else None, nu=f, middle=c)); print('HgTe', W[-1])
    out['hgte'] = W
    ms = np.linspace(-10, 2, 121); xs = np.linspace(0, 1.6, 33)
    with Pool() as pool: Q = np.array(pool.map(spot, [(m, x) for x in xs for m in ms], 8)).reshape(len(xs), len(ms), 3)
    D, Z = Q[..., 0], Q[..., 1].astype(int); print('map: the two programs differ on', int((Q[..., 1] != Q[..., 2]).sum()), 'of', int((Z >= 0).sum()), 'places with an open gap')
    out['map'] = dict(m=ms.round(4).tolist(), x=xs.round(4).tolist(), nu=Z.tolist(), gap=D.round(4).tolist()); print('map: odd on', round(float((Z == 1).mean()), 3), 'of the picture, gap closed on', round(float((Z < 0).mean()), 3)); json.dump(out, open(sys.argv[1], 'w'))
