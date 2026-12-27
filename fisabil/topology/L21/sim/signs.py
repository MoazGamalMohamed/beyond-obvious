"""signs.py OUT.json : four signs instead of a whole trip.
road : the sandwich of Lecture 20 on a lattice, m from +2 to -10 (b = 1): the order of the two lifts at the four special momenta, the places of the pair at k = 0 and pi, odd or even by four programs
hgte : the real numbers of the HgTe wells of Lecture 20 (5.5 and 7.3 nm), with the bridge of 1.6 meV that turns the arrow and breaks the centre of symmetry
map  : m against the strength of the bridges that break the centre of symmetry: no signs any more, but the answer is still there until the gap closes"""
import json, sys
import numpy as np
from model import *
from four import tiles
from flow import follow, levels

G4 = ((0, 0), (np.pi, 0), (0, np.pi), (np.pi, np.pi)); PAR = np.diag([1., -1, 1, -1])


def signs(h):
    s = []
    for a, b in G4: u = filled(h, a, b); s.append(int(np.sign(np.linalg.eigvalsh(u.conj().T @ PAR @ u)[0])))
    return s


def ask(h, M=60, N=61):
    Y = [places(h, k, M) for k in np.linspace(0, np.pi, N)]; return crossings(Y)[0], midpoint(h, M, N)[0], tiles(h), Y[0], Y[-1]


if __name__ == '__main__':
    out = {}; R = []
    for m in np.round(np.arange(2, -10.01, -.5), 3):
        h = sandwich(m, 1., 1.4, lam=.4); g = gap(h, 32)[1]; s = signs(h) if g > .02 else None; r = dict(m=float(m), E=[float(m), float(m + 4), float(m + 4), float(m + 8)], gap=round(float(g), 3), s=s)
        if s: f, c, t, a, b = ask(h); r.update(nu=f, middle=c, tiles=t, product=int(np.prod(s) < 0), y0=round(float(np.mod(a[0] + .25, 1) - .25), 3), y1=round(float(np.mod(b[0] + .25, 1) - .25), 3))
        R.append(r)
    K = np.linspace(0, np.pi, 41); out['film'] = dict(k=K.round(4).tolist(), m=[], E=[], P=[])                                # the border of a strip while m goes down
    for m in np.linspace(1.5, -9.5, 34): q = levels(sandwich(m, 1., 1.4, lam=.4), K, 24, 0., n=4); out['film']['m'].append(round(float(m), 3)); out['film']['E'].append(q['E']); out['film']['P'].append(q['P'])
    for name, m in (('odd', -2.), ('even', 1.)):                          # with a centre the two places are y and -y at every k
        h = sandwich(m, 1., 1.4, lam=.4); L = follow([places(h, k, 60) for k in np.linspace(0, np.pi, 121)]); out['pair_' + name] = np.round(L.T, 4).tolist(); print('centre of symmetry, m =', m, ': largest |y1 + y2 - whole number| %.0e' % np.abs(L.sum(1) - np.rint(L.sum(1))).max())
    out['road'] = R; bad = [r['m'] for r in R if r['s'] and len({r['nu'], r['middle'], r['tiles'], r['product']}) > 1]; print('road:', [(r['m'], r['s'], r.get('nu')) for r in R if r['s'] and r['m'] in (1, -2, -6, -9)], ' programs differ at', bad); print('      gap closed at m =', [r['m'] for r in R if not r['s']])
    J = json.load(open(sys.argv[2])) if len(sys.argv) > 2 else None; a0 = 30.; W = []
    for d, m, v in ((5.5, .0085, 3.848), (7.3, -.01305, 3.589)):
        b, dz = 68.6, .0016
        for z in (0., dz):
            h = sandwich(m, b / a0 ** 2, v / a0, bia=z); f, c, t, y0, y1 = ask(h, 400, 121); W.append(dict(d=d, dz=z, m=m, gap=round(float(gap(h, 240)[1]) * 1e3, 2), signs=signs(h) if not z else None, nu=f, middle=c)); print('HgTe', W[-1])
    out['hgte'] = W
    ms = np.linspace(-10, 2, 61); xs = np.linspace(0, 1.6, 17); Z = np.zeros((len(xs), len(ms)), int); D = np.zeros((len(xs), len(ms)))
    for i, x in enumerate(xs):
        for j, m in enumerate(ms): h = sandwich(m, 1., 1.4, bia=x * .6, rashba=x); D[i, j] = gap(h, 24)[1]; Z[i, j] = midpoint(h, 24, 25)[0] if D[i, j] > .04 else -1
    out['map'] = dict(m=ms.round(4).tolist(), x=xs.round(4).tolist(), nu=Z.tolist(), gap=D.round(4).tolist()); print('map: odd on', round(float((Z == 1).mean()), 3), 'of the picture, gap closed on', round(float((Z < 0).mean()), 3)); json.dump(out, open(sys.argv[1], 'w'))
