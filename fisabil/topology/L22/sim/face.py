"""face.py : the fence on every face of a crystal, and who walks inside it (steps 2 and 3 of Lecture 22).
 maps     the surface states of a thick crystal at one energy in the gap, on the faces (001), (110) and (111), for three crystals
 fence    crystals with a centre of symmetry, bridges thrown by dice: on every side of the quarter of a face the number of crossings of the fence, against the signs of the points above each other
 cone     energy and arrow of the walkers on the top face, against the equation found on the board
 python3 face.py OUT.json [HOW_MANY] [SEED]"""
import json, sys, time
import numpy as np
from model import *

FACES = {'001': ((1, 0, 0), (0, 1, 0), (0, 0, -1)), '110': ((1, -1, 0), (0, 0, 1), (0, -1, 0)), '111': ((1, -1, 0), (0, 1, -1), (0, 0, -1))}      # two steps in the face, then one step into the crystal
V = (1.6, 1.6, 1.6)


def turned(h, A):
    """the same crystal counted with three other steps, the rows of A (their determinant is 1 or -1)"""
    B = np.rint(np.linalg.inv(np.array(A, float))).astype(int); out = {}
    for d, x in h.items(): e = tuple(int(q) for q in np.array(d) @ B); out[e] = out.get(e, 0) + x
    return out


def surface(h, q, E, eta=.03, steps=22):
    """How many states per energy live in the outermost cells of a crystal that fills all depths n3 = 0, 1, 2, ...: at the momenta q (..., 2) along the face and the energy E.
    The endless crystal is folded in half again and again (Lopez Sancho, Lopez Sancho and Rubio 1985)."""
    q = np.asarray(q, float); n = next(iter(h.values())).shape[0]; p = max(abs(d[2]) for d in h); X = {}
    for d, x in h.items(): X[d[2]] = X.get(d[2], 0) + np.exp(-1j * (q @ np.array(d[:2], float)))[..., None, None] * x
    Z = np.zeros(q.shape[:-1] + (p * n, p * n), complex); H = Z.copy(); T = Z.copy()
    for i in range(p):
        for j in range(p):
            if i - j in X: H[..., i * n:(i + 1) * n, j * n:(j + 1) * n] = X[i - j]
            if p + i - j in X: T[..., i * n:(i + 1) * n, j * n:(j + 1) * n] = X[p + i - j]
    I = (E + 1j * eta) * np.eye(p * n); es = H.copy(); e = H.copy(); b = T; a = T.conj().swapaxes(-1, -2)
    for _ in range(steps):
        g = np.linalg.inv(I - e); ag, bg = a @ g, b @ g; es = es + ag @ b; e = e + ag @ b + bg @ a; a, b = ag @ a, bg @ b
    return np.linalg.inv(I - es)[..., :n, :n]


def density(h, q, E, eta=.03): return -np.trace(surface(h, q, E, eta), axis1=-2, axis2=-1).imag / np.pi


def strip(h, k, W, onsite=None):
    """a sheet W cells wide with hard walls, endless along its second step, momentum k (from Lecture 21)"""
    n = next(iter(h.values())).shape[0]; H = np.zeros((W * n, W * n), complex)
    for (a, b), x in h.items():
        for i in range(max(0, -a), min(W, W - a)): H[(i + a) * n:(i + a + 1) * n, i * n:(i + 1) * n] += np.exp(-1j * k * b) * x
    for i, x in (onsite or {}).items(): H[i * n:(i + 1) * n, i * n:(i + 1) * n] += x
    return H


def crossed(h, W=30, N=241):
    """How often the fence is crossed on the way from 0 to pi along the border of a sheet: the charge of the filled states in the upper half jumps by one each time (Lecture 21). Returns the number and the distance from a whole number."""
    g = 2 * np.pi * np.arange(24) / 24; E = np.linalg.eigvalsh(bloch(h, np.stack(np.meshgrid(g, g, indexing='ij'), -1))); n = E.shape[-1] // 2; lo, hi = E[..., n - 1].max(), E[..., n].min(); mu = (lo + hi) / 2; q = 2 * n; Q = []
    for k in np.linspace(0, np.pi, N):
        e, v = np.linalg.eigh(strip(h, k, W, {W - 1: .37 * (hi - lo) * np.eye(q)})); f = v[:, e < mu]; Q.append(float((abs(f[:W * q // 2]) ** 2).sum()))
    d = np.abs(np.diff(Q)); return int(np.rint(d).sum()), float(np.abs(d - np.rint(d)).max()), float(hi - lo)


def sides(h):
    """h counted along a face: the four sides of the quarter of its map: 00-10, 10-11, 01-11, 00-01. Every side lies in a sheet with a film of its own: (depth, momentum along the side)."""
    out = []
    for axis, value in ((1, 0.), (0, np.pi), (1, np.pi), (0, 0.)):
        s = sheet(h, axis, value); s = {(d[1], d[0]): x for d, x in s.items()}; out.append(crossed(s))      # first step = depth, second = along the face
    return out


def pairs(h):
    """the product of the two signs above each other, for the four special points 00, 10, 11, 01 of the face"""
    s = np.array(parities(h)).reshape(2, 2, 2); p = s[0] * s[1]; return [int(p[0, 0]), int(p[0, 1]), int(p[1, 1]), int(p[1, 0])]


def broken():
    """a crystal thrown by dice whose gap is closed at four single points (found among the crystals of cube.py's kind that break the rule): its fence has open ends. For Lecture 23."""
    r = np.random.default_rng(227284024); m = r.uniform(-.8, .4); return dice(block(m, v=V), r, .3), .342


def cone(h, N=16, K=25):
    """slab with N cells of depth: the upper walkers of the top face from the centre of the map outwards, in twelve directions: energy and arrow"""
    n = 4; out = []; S = [kr(x, s0) for x in (sx, sy, sz)]
    for i in range(12):
        a = 2 * np.pi * i / 12
        for r in np.linspace(.06, 1.2, K):
            k = r * np.array([np.cos(a), np.sin(a)]); s = {}
            for d, x in h.items(): s[(d[2], 0)] = s.get((d[2], 0), 0) + np.exp(-1j * (k @ np.array(d[:2], float))) * x
            e, v = np.linalg.eigh(strip(s, 0., N)); W = (np.abs(v.reshape(N, n, -1)) ** 2).sum(1); top = W[:N // 2].sum(0); j = [m for m in np.argsort(np.abs(e)) if e[m] > 0 and top[m] > .5][0]; u = v[:, j].reshape(N, n)
            m = [float(np.einsum('ia,ab,ib->', u.conj(), x, u).real) for x in S]; out.append([round(float(k[0]), 4), round(float(k[1]), 4), round(float(e[j]), 5)] + [round(x, 4) for x in m] + [round(float(W[:3, j].sum()), 4)])
    return out


if __name__ == '__main__':
    out = sys.argv[1]; n = int(sys.argv[2]) if len(sys.argv) > 2 else 12; seed = int(sys.argv[3]) if len(sys.argv) > 3 else 5; t = time.time(); res = dict(maps={}, fence=[])
    g = np.linspace(-np.pi, np.pi, 121); Q = np.stack(np.meshgrid(g, g, indexing='xy'), -1)
    for name, h in (('strong', block(-2., v=V)), ('corner', block(-10., v=V)), ('pile', block(-2., (1., 1., .15), (1.6, 1.6, .4)))):
        for f, A in FACES.items():
            q = turned(h, A); D = density(q, Q, .45, .04); p = pairs(q); res['maps'][name + ' ' + f] = dict(kind=strong(parities(h)), pairs=p, D=np.round(D, 2).tolist()); print(name, strong(parities(h)), f, 'points 00 10 11 01:', p, 'brightest', round(float(D.max()), 2), 'median', round(float(np.median(D)), 3), '%.0f s' % (time.time() - t), flush=True)
    g = np.linspace(0, np.pi, 161); E = 1.45; D = density(turned(block(-2., v=V), FACES['001']), np.stack(np.meshgrid(g, g, indexing='xy'), -1), E, .05); res['maps']['field 001'] = dict(D=np.round(D, 2).tolist(), ratio=E / V[0]); print('quarter of the map of (001) at the energy', E, ': the ring meets the side at', round(g[D[0].argmax()] / np.pi, 3), 'of half a turn, the formula sin k = E / v gives', round(np.arcsin(E / V[0]) / np.pi, 3))
    h, E = broken(); g = np.linspace(-1., 1., 121); D = density(turned(h, FACES['001']), np.stack(np.meshgrid(g, g, indexing='xy'), -1), E, .012); res['maps']['broken 001'] = dict(D=np.round(D, 2).tolist()); print('broken fence: brightest', round(float(D.max()), 1), 'gap of the crystal %.0e' % gap(h, 18, 14))
    h = turned(block(-2., v=V), FACES['001']); k = np.linspace(-1.5, 1.5, 151); e = np.linspace(-2.2, 2.2, 151); K, M = np.meshgrid(k, e, indexing='xy'); D = np.stack([density(h, np.stack([k, 0 * k], -1), x, .04) for x in e]); res['photo'] = dict(k=[-1.5, 1.5], e=[-2.2, 2.2], D=np.round(D, 2).tolist())
    rng = np.random.default_rng(seed); wrong = seen = 0; far = 0.
    while len(res['fence']) < n:
        m = rng.uniform(-13, 1); b = rng.uniform(.6, 1.4, 3); h = dice(block(m, b, V), rng, .3, centre=True)
        if gap(h) < .8: continue
        row = dict(m=round(m, 2), kind=strong(parities(h)), faces={})
        for f, A in FACES.items():
            q = turned(h, A); p = pairs(q); c = sides(q)
            if min(x[2] for x in c) < .25: continue                               # no common gap for the whole side: the crossings cannot be counted at one energy
            want = [int(p[i] != p[(i + 1) % 4]) for i in range(4)]; have = [c[0][0], c[1][0], c[2][0], c[3][0]]; row['faces'][f] = dict(pairs=p, crossed=have); seen += 4; wrong += sum(a != b % 2 for a, b in zip(want, have)); far = max(far, max(x[1] for x in c))
        res['fence'].append(row); print(len(res['fence']), row, 'wrong so far', wrong, 'of', seen, '%.0f s' % (time.time() - t), flush=True)
    res['fence_count'] = [wrong, seen, round(far, 3)]
    h = turned(block(-2., v=V), FACES['001']); c = np.array(cone(h)); res['cone'] = c.tolist(); E = V[0] * np.hypot(np.sin(c[:, 0]), np.sin(c[:, 1])); s = V[0] * np.stack([np.sin(c[:, 1]), -np.sin(c[:, 0])], -1) / E[:, None]
    print('cone: energy against v |sin k|, largest difference', np.abs(c[:, 2] - E).max(), '; arrow against the momentum turned a quarter clockwise', np.abs(c[:, 3:5] - s).max(), '; arrow out of the face', np.abs(c[:, 5]).max(), '; share in the three outer cells', c[:, 6].min())
    json.dump(res, open(out, 'w')); print('%.0f s' % (time.time() - t))
