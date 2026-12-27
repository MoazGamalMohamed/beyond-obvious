"""arc.py OUT.json : the broken fence (step 3 of Lecture 23)

The building of Lecture 18 at J = 1 has a drain at k_z = K and a tap at 2 pi - K (on the axis k_x = k_y = 0). Its wall is the face normal to y, the crystal fills y = 0, 1, 2, ...
slices : Chern number of the slice at k_z, and the levels of a strip cut from it (walls normal to y).
walls  : seats of the wall at the energy of the points: a line from the shadow of the drain to the shadow of the tap. An extra energy u on the outermost cell bends the line; its ends stay.
loops  : the levels of the wall along closed paths round the shadows. Rule: (jumps upwards) - (jumps downwards) = charge inside the path (counted with the sign of the wall).
         The jumps are counted on a crystal of finite depth, by the levels that live on the front wall; the charges come from taps.py's census. Neither knows of the other.
broken : the crystal without a centre of Lecture 22 (seed 227284024): its four points, their shadows on the top face, and the fence that ends there.
         Paths: the quarter of the map that the goat of Lecture 22 walked round, and a small ring round every shadow.
tear   : the same crystal while its mass m is turned from the wrapped insulator to the ordinary one (Murakami 2007): between the two lies a whole stretch with four points.
         For every m the seats of the top face at the energy of the points (or in the middle of the gap), and the shadows with their charges."""
import json, os, sys, time
import numpy as np
from multiprocessing import Pool
from model import *
from taps import census, wrap

pi = np.pi; J = 1.; K = float(np.arccos((J * J - 1.25) / 1.)); WALL = ((1, 0, 0), (0, 0, 1), (0, 1, 0)); TOP = ((1, 0, 0), (0, 1, 0), (0, 0, -1))


def levels(h, q, D=40, U=None):
    """levels of a plate of depth D with hard faces at the momenta q (n, 2), and the share of every state in the half that ends at the front face"""
    n = next(iter(h.values())).shape[0]; q = np.asarray(q, float); H = np.zeros((len(q), D * n, D * n), complex)
    for d, x in h.items():
        f = np.exp(-1j * (q @ np.array(d[:2], float)))[:, None, None] * x
        for i in range(max(0, -d[2]), min(D, D - d[2])): H[:, (i + d[2]) * n:(i + d[2] + 1) * n, i * n:(i + 1) * n] += f
    if U is not None: H[:, :n, :n] += U
    E, V = np.linalg.eigh(H); return E, (abs(V[:, :D // 2 * n]) ** 2).sum(1)


def jumps(h, path, E=0., D=40, U=None, near=.75, window=.3):
    """number of front levels that cross the energy E upwards minus downwards while the closed path (n, 2) is walked once. A level is followed from one stop to the next by its distance"""
    e, w = levels(h, path, D, U); L = [np.sort((a - E)[(b > near) & (abs(a - E) < window)]) for a, b in zip(e, w)]; up = 0
    for i in range(len(path)):
        for x in L[i - 1]:
            if len(L[i]): y = L[i][np.argmin(abs(L[i] - x))]; up += int(x < 0 <= y) - int(y < 0 <= x)
    return up


def ring(c, r, n=160): t = (np.arange(n) + .5) * 2 * pi / n; return np.stack([c[0] + r[0] * np.cos(t), c[1] + r[1] * np.sin(t)], -1)


def neutral(h):
    """energy halfway between the filled and the empty bands at the place where they are nearest"""
    g = np.linspace(-1, 1, 33); K = np.stack(np.meshgrid(g, g, g, indexing='ij'), -1).reshape(-1, 3); K = K[np.argsort(direct(h, K, 2))[:200]]; best = min(K, key=lambda k: direct(h, k, 2)); r = .06
    while r > 1e-4: c = best + r * np.random.default_rng(1).uniform(-1, 1, (300, 3)); best = min([best, c[np.argmin(direct(h, c, 2))]], key=lambda k: direct(h, k, 2)); r *= .6
    E = np.linalg.eigvalsh(bloch(h, best)); return float(E[1] + E[2]) / 2, float(E[2] - E[1])


def tear(a):
    """one place of the knob: mass added, energy, gap, shadows, seats of the top face"""
    dm, g = a; h, _ = broken(); h[(0, 0, 0)] = h[(0, 0, 0)] + dm * kr(s0, sz); P, bad = census(h, 2, 45); E, gap = neutral(h)
    if P: E = float(np.mean([np.linalg.eigvalsh(bloch(h, p))[2] for p, b in P]))
    A = density(turned(h, TOP), np.stack(np.meshgrid(g, g, indexing='ij'), -1), E, .012); return dict(dm=round(float(dm), 4), E=round(E, 4), gap=round(gap if not P else 0., 4), points=[[*np.round(wrap(p), 4).tolist(), b] for p, b in P], A=np.round(A, 2).tolist())


if __name__ == '__main__':
    out = sys.argv[1]; t = time.time(); h = building(J); w = turned(h, WALL); res = dict(K=K, J=J)
    z = np.linspace(0, 2 * pi, 41); res['slices'] = dict(kz=z.round(4).tolist(), C=[round(chern(sheet(h, 2, q), 2, 40)) if min(abs(q - K), abs(q - 2 * pi + K)) > .03 else None for q in z]); print('Chern number of the slices', res['slices']['C'])
    kx = np.linspace(-pi, pi, 121); st = {}
    for name, q in (('outside', .6), ('between', pi)):
        s = sheet(h, 2, q); E = []; F = []
        for k in kx: a, V = np.linalg.eigh(strip({(d[1], d[0]): x for d, x in s.items()}, k, 24)); W = (abs(V) ** 2).reshape(24, 4, -1).sum(1); i = np.argsort(abs(a))[:10]; i = i[np.argsort(a[i])]; E.append(a[i]); F.append(W[:4, i].sum(0) - W[-4:, i].sum(0))
        st[name] = dict(kz=q, E=np.round(E, 4).tolist(), front=np.round(F, 3).tolist())
    res['strip'] = dict(kx=kx.round(4).tolist(), **st)
    gx, gz = np.linspace(-1.5, 1.5, 101), np.linspace(0, 2 * pi, 129); Q = np.stack(np.meshgrid(gx, gz, indexing='ij'), -1); res['walls'] = dict(kx=[-1.5, 1.5], kz=[0, 2 * pi], u=[], A=[], line=[])
    for u in (0., .3, .6, .9):
        A = density(w, Q, 0., .03, u * np.eye(4)); res['walls']['u'].append(u); res['walls']['A'].append(np.round(A, 3).tolist()); res['walls']['line'].append([round(float(gx[np.argmax(A[:, i])]), 3) for i in range(0, 129, 8)])
    print('place of the line along k_z'); [print('  u =', u, l) for u, l in zip(res['walls']['u'], res['walls']['line'])]
    res['loops'] = []
    for name, c, r, inside in (('tap', (0, 2 * pi - K), (.7, .7), 1), ('drain', (0, K), (.7, .7), -1), ('both', (0, pi), (1.1, 2.1), 0), ('none', (1.9, 0), (.6, .6), 0)):
        for u in (0., .5): n = jumps(w, ring(c, r), 0., 30, u * np.eye(4)); res['loops'].append(dict(name=name, u=u, jumps=n, inside=inside)); print('path round', name, 'u', u, 'jumps', n, 'charge inside', inside)
    b, E0 = broken(); P, bad = census(b, 2, 48); T = turned(b, TOP); q = np.linspace(0, pi, 41)[:-1]; o = 0 * q; quarter = np.concatenate([np.stack(x, -1) for x in ((q, o), (o + pi, q), (pi - q, o + pi), (o, pi - q))]) + .011
    res['broken'] = dict(E=E0, points=[[*np.round(wrap(p), 4).tolist(), c] for p, c in P], paths=[]); print('broken crystal: points (parts of a turn) and charges', [(np.round(wrap(p) / 2 / pi, 4).tolist(), c) for p, c in P])
    for name, path in [('quarter', quarter)] + [('point %d' % i, ring(wrap(p)[:2], (.1, .1), 100)) for i, (p, c) in enumerate(P)]:
        inside = c if name != 'quarter' else sum(c for p, c in P if wrap(p)[0] > 0 and wrap(p)[1] > 0); inside = P[int(name[6:])][1] if name != 'quarter' else inside; n = jumps(T, path, E0, 40, None, .7, .5); res['broken']['paths'].append(dict(name=name, jumps=n, inside=inside)); print('  path', name, 'jumps', n, 'charge inside', inside)
    g = np.linspace(-.8, .8, 161); res['broken'].update(window=.8, map=np.round(density(T, np.stack(np.meshgrid(g, g), -1), E0, .012), 3).tolist())                                                # rows = second momentum
    g = np.linspace(-.8, .8, 97)
    with Pool(4) as p: res['tear'] = dict(window=.8, m=float(np.random.default_rng(227284024).uniform(-.8, .4)), frames=p.map(tear, [(d, g) for d in np.linspace(-.7, .5, 49)]))
    print('knob: ', [(f['dm'], len(f['points']), f['gap']) for f in res['tear']['frames'][::4]]); print(round(time.time() - t, 1), 's'); json.dump(res, open(out, 'w'))
