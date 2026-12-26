"""street.py OUT.json: what lives on the border of the sheet.

1. bands    a sheet that repeats along x and ends above and below. All energies against k_x, and on which border each state sits. Theory (Lecture 9): |C| streets on every border, all of them one way,
            the other way on the opposite border; none for C = 0.
2. walk     a packet on the border of a finite piece with four corners and a bite taken out of it. Its energies lie in the gap (a sieve on energies), nothing else is prescribed. How much of it stays on the border?
3. rough    the same rough spots on two different streets: the border of this lecture, and the border of Lecture 15 (first atom raised on one side, second atom raised on the other side: two streets in
            opposite directions). Share that comes back.
4. seam     C = + 1 on one side, C = - 1 on the other: how many streets, and which way?
Units of haldane.py."""
import json, sys, time
from math import pi, sqrt
from multiprocessing import Pool
import numpy as np
from haldane import atoms, go, matrix, sieve, trim

S, BOUND = .1, 3.9


def strip(m, s, phi, rows=40, wrap=False, n=181, window=.9):
    """energies of a strip one house wide with the wave exp(i k_x x): every jump gets exp(- i k_x dx)"""
    out = []; x, y = atoms(1, rows); keep = trim(1, rows, wrap=(True, wrap)); y = y.ravel()[keep]
    for q in (np.arange(n) + .5) * 2 * pi / sqrt(3) / n:
        H = matrix(1, rows, m, s, phi, (True, wrap), keep=keep, extra=lambda a, b, dx, dy: -q * dx).toarray(); e, u = np.linalg.eigh(H); k = np.abs(e) < window; w = np.abs(u[:, k])**2; out.append([float(q), e[k].tolist(), (y @ w).tolist()])
    return y.max(), out


def crossings(rec, height, low=0., high=1.):
    """how many states of one border cross the middle of the gap: [upwards with growing k_x (they run to the right), downwards (to the left)]. Between two momenta a crossing changes by one the number of states of this border just below the middle"""
    r = l = 0; part = lambda e, y: sorted(a for a, b in zip(e, y) if low <= b / height <= high and abs(a) < .25)
    for (_, e0, y0), (_, e1, y1) in zip(rec, rec[1:] + rec[:1]):
        a, b = part(e0, y0), part(e1, y1)
        for x in a:
            z = min(b, key=lambda q: abs(q - x), default=9)
            if x * z < 0 and abs(x - z) < .12: r, l = r + (z > x), l + (z < x)
    return [int(r), int(l)]


GX, GY = 96, 64


def picture(x, y, box, gx=GX, gy=GY):
    bx = np.floor((x - box[0]) / (box[1] - box[0]) * gx).astype(int); by = np.floor((y - box[2]) / (box[3] - box[2]) * gy).astype(int); ok = (bx >= 0) & (bx < gx) & (by >= 0) & (by < gy); c = by * gx + bx; n = np.bincount(c[ok], minlength=gx * gy).clip(1)
    return lambda d: (np.bincount(c[ok], d[ok], gx * gy) / n).reshape(gy, gx)


def walk(C):
    nx, ny = 84, 64; x, y = (v.ravel() for v in atoms(nx, ny)); X, Y = x.max(), y.max(); keep = trim(nx, ny, (x - X / 2)**2 + (y - Y)**2 > 12.**2); H = matrix(nx, ny, 0., S, C * pi / 2, keep=keep); x, y = x[keep], y[keep]                        # a round bite in the middle of the upper border
    psi = np.exp(-((x - X / 2) / 14)**2 - (y / 6)**2 + 1j * pi / sqrt(3) * x).astype(complex); psi = sieve(H, psi, 0., .09, BOUND); psi /= np.linalg.norm(psi); d = np.minimum.reduce([x, X - x, y, Y - y, np.abs(np.hypot(x - X / 2, y - Y) - 12.) + 1e3 * (np.hypot(x - X / 2, y - Y) < 12.)]); T, FR = 560., 56; pic = picture(x, y, (-1., X + 1, -1., Y + 1)); F, near = [], []
    for i in range(FR + 1):
        r = np.abs(psi)**2; F.append(pic(r)); near.append(float(r[d < 9].sum()))
        if i < FR: psi = go(H, psi, T / FR, BOUND)
    F = np.array(F); print('C = %+d: share within 9 b of the border at the start %.3f, smallest during the walk %.3f' % (C, near[0], min(near)), flush=True); return dict(C=C, T=T, box=[-1., X + 1, -1., Y + 1], hole=[X / 2, Y, 12.], near=np.round(near, 4).tolist(), pic=np.round(255 * np.sqrt(F / F.max())).astype(int).tolist())


def rough(q):
    """kind 0: border of this lecture; kind 1: border of Lecture 15. On the street of length X, a spot where the atoms within the radius r are missing. Share of the packet that ends on the side from which it came"""
    kind, r, film = q; nx, ny = 200, 44; x, y = (v.ravel() for v in atoms(nx, ny)); X, Y = x.max(), y.max()
    if kind == 0: y0 = 0.; keep = trim(nx, ny, np.hypot(x - X / 2, y) > r); H = matrix(nx, ny, 0., S, pi / 2, keep=keep); k0 = pi / sqrt(3)
    else: y0 = Y / 2; keep = trim(nx, ny, np.hypot(x - X / 2, y - y0) > r); M = 3 * sqrt(3) * S; H = matrix(nx, ny, lambda a, b: M * np.where(b > y0, 1., -1.), 0., 0., keep=keep); k0 = 4 * pi / (3 * sqrt(3))
    x, y = x[keep], y[keep]; two = np.tile([1., -1. if kind else 1.], nx * ny)[keep]                                                # Lecture 15: on its border the two atoms have opposite signs
    for side in ((1,) if kind == 0 else (1, -1)):                                                                            # Lecture 15: the valley decides the way; take the packet that runs towards the spot
        psi = np.exp(-((x - X * .26) / 16)**2 - ((y - y0) / 5)**2 + 1j * side * k0 * x) * two; psi = sieve(H, psi, 0., .09, BOUND); psi /= np.linalg.norm(psi); go1 = go(H, psi, 25., BOUND); v = float(np.abs(go1)**2 @ x - np.abs(psi)**2 @ x) / 25.
        if v > 0: break
    if v < 0: psi = np.exp(-((x - X * .74) / 16)**2 - ((y - y0) / 5)**2 + 1j * side * k0 * x) * two; psi = sieve(H, psi, 0., .09, BOUND); psi /= np.linalg.norm(psi)
    start = np.abs(psi)**2 @ (np.sign(v) * (x - X / 2)); T = 1.05 * 2 * abs(start) / abs(v); FR = 40; pic = picture(x, y, (0., X, max(-1., y0 - 20), min(Y, y0 + 22)), 120, 16); F = []
    for i in range(FR + 1):
        d = np.abs(psi)**2; F.append(pic(d))
        if i < FR: psi = go(H, psi, T / FR, BOUND)
    back = float(d[np.sign(v) * (x - X / 2) < 0].sum()); print('%s, spot of radius %.1f b: speed %+.2f, comes back %.4f' % ('street of this lecture' if kind == 0 else 'border of Lecture 15 ', r, v, back), flush=True); F = np.array(F)
    return dict(kind=kind, r=r, v=v, back=back, T=T, pic=np.round(255 * np.sqrt(F / F.max())).astype(int).tolist() if film else None)


def bands(q): name, m, s, phi = q; h, rec = strip(m, s, phi); return dict(name=name, m=m, s=s, phi=phi, height=float(h), rec=[[round(a, 4), np.round(b, 4).tolist(), np.round(c, 2).tolist()] for a, b, c in rec], low=crossings(rec, h, 0., .35), up=crossings(rec, h, .65, 1.))


def seam(_):
    """a ring of rows: phi = + 90 degrees in the middle half, - 90 degrees in the other half; two seams. Below the lower seam C = - 1, above it C = + 1"""
    rows = 72; h, rec = strip(0., S, lambda x, y: np.where((y > .25 * 1.5 * rows) & (y < .75 * 1.5 * rows), pi / 2, -pi / 2), rows, True, window=.5); return dict(height=float(h), rec=[[round(a, 4), np.round(b, 4).tolist(), np.round(c, 2).tolist()] for a, b, c in rec], low=crossings(rec, h, .1, .4), up=crossings(rec, h, .6, .9))


if __name__ == '__main__':
    t0 = time.time(); R = {}
    with Pool(int(sys.argv[2]) if len(sys.argv) > 2 else None) as P:
        R['bands'] = P.map(bands, [('C = 1', 0., S, pi / 2), ('C = -1', 0., S, -pi / 2), ('C = 0', 8 * S, S, pi / 2)], 1)
        for b in R['bands']: print('%-6s lower border: %d to the right, %d to the left; upper border: %d to the right, %d to the left' % (b['name'], *b['low'], *b['up']), flush=True)
        a = P.map_async(walk, (1, -1), 1); b = P.map_async(rough, [(k, r, r == 3.5) for r in (3.5, 0., 1.2, 2.2, 5.) for k in (0, 1)], 1); c = P.map_async(seam, (0,)); R['walk'] = a.get(); R['rough'] = b.get(); R['seam'] = c.get()[0]
        print('C = + 1 beside C = - 1: lower seam %d to the right, %d to the left; upper seam %d to the right, %d to the left' % (*R['seam']['low'], *R['seam']['up']))
    json.dump(R, open(sys.argv[1], 'w'), separators=(',', ':')); print('%.0f s' % (time.time() - t0))
