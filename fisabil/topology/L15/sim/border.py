"""border.py OUT.json: the first atom is raised by m and the second lowered by m; on the other side of a line the other way round. What lives on the line?

1. bands    a sheet that repeats along the line, two borders far apart (m to -m, and back). Energies in the gap against the momentum along the line, and how wide the state is.
            Theory: one street per valley and border, E = -+ v q; the wave falls by exp(-|m| y / v) on both sides.
2. film     a packet put on the border with the momentum of the first valley, and one with the momentum of the second. Theory: they leave in opposite directions with the speed v.
Units of honey.py."""
import json, sys, time
from math import pi, sqrt
from multiprocessing import Pool
import numpy as np
from scipy.linalg import eigh
from honey import TIP, V, atoms, go, matrix, packet


def bands(m, rows=240):
    """for every k_x one ring of 2 * rows atoms: bridges 1 and 2 cos(sqrt(3) k_x / 2) in turn"""
    j = np.arange(rows); s = np.where((j >= rows // 4) & (j < 3 * rows // 4), 1., -1.); out = []
    for valley in (1, -1):
        for q in np.linspace(-.06, .06, 13):
            tau = 2 * np.cos(sqrt(3) * (valley * TIP[0] + q) / 2); H = np.zeros((2 * rows, 2 * rows)); H[2 * j, 2 * j] = m * s; H[2 * j + 1, 2 * j + 1] = -m * s; H[2 * j, 2 * j + 1] = H[2 * j + 1, 2 * j] = -1; n = (j + 1) % rows; H[2 * j + 1, 2 * n] = H[2 * n, 2 * j + 1] = -tau
            e, u = eigh(H, subset_by_value=(-.98 * abs(m), .98 * abs(m)))
            for i in range(len(e)): p = (u[:, i]**2).reshape(rows, 2).sum(1); lower = p[:rows // 2].sum(); out.append([valley, float(q), float(e[i]), float(lower), p])
    return out


GX, GY, FR = 100, 40, 32


def film(valley):
    m, T = .12, 250.; nx, ny = 420, 200; x, y = (v.ravel() for v in atoms(nx, ny)); x = x - x.mean(); y = y - y.mean(); H = matrix(nx, ny, m * np.tanh(y / 6) * np.tile([1, -1], nx * ny)); u = np.exp(-np.abs(y) * m / V)
    psi = np.exp(-(x / 90)**2 + 1j * valley * TIP[0] * x) * u * np.tile([1, -1], nx * ny); psi = psi / np.linalg.norm(psi); box = (-300., 300., -120., 120.)          # state arrow against x: the only one for which the wave falls on both sides
    bx = np.floor((x - box[0]) / (box[1] - box[0]) * GX).astype(int); by = np.floor((y - box[2]) / (box[3] - box[2]) * GY).astype(int); ok = (bx >= 0) & (bx < GX) & (by >= 0) & (by < GY); c = (by * GX + bx)[ok]; n0 = np.bincount(c, minlength=GX * GY).clip(1); F, way = [], []
    for i in range(FR + 1):
        d = np.abs(psi)**2; F.append((np.bincount(c, d[ok], GX * GY) / n0).reshape(GY, GX)); way.append([i * T / FR, float((d * x).sum()), float(d[np.abs(y) < 40].sum())])
        if i < FR: psi = go(H, psi, T / FR, 3.25)
    F = np.array(F); w = np.array(way); v = float(np.polyfit(w[:, 0], w[:, 1], 1)[0]); print('packet of valley %+d: speed along the border %+.3f (theory %+.1f), %.3f of it still within 40 b of the line' % (valley, v, -valley * V, w[-1, 2]), flush=True)
    return dict(valley=valley, m=m, v=v, box=box, T=T, way=w.round(3).tolist(), pic=np.round(255 * np.sqrt(F / F[0].max())).clip(0, 255).astype(int).tolist())


if __name__ == '__main__':
    t0 = time.time(); R = dict(bands=[]); rows = 240
    for m in (.05, .1, .2):
        B = bands(m, rows); up = [b for b in B if b[3] > .9]                                                                 # the state sits near the lower border (rows // 4), where the first atom goes from low to high
        s = {v: np.polyfit([b[1] for b in up if b[0] == v], [b[2] for b in up if b[0] == v], 1)[0] for v in (1, -1)}; mid = [b for b in up if b[0] == 1 and abs(b[1]) < 1e-9][0]; y = 1.5 * np.arange(rows); c = (mid[4] * y).sum() / mid[4].sum()
        far = (np.abs(y - c) > 1.2 * V / m) & (np.abs(y - c) < 3 * V / m); fall = -np.polyfit(np.abs(y - c)[far], np.log(mid[4][far]), 1)[0]; n = {v: max(sum(1 for b in up if b[0] == v and b[1] == q) for q in {b[1] for b in up}) for v in (1, -1)}
        R['bands'].append(dict(m=m, speed=s, states=n, fall=float(fall), theory=2 * m / V, points=[[b[0], round(b[1], 4), round(b[2], 5), round(b[3], 3)] for b in B])); print('m = %.2f t: streets on one border: %d in the first valley, speed %+.3f, %d in the second, speed %+.3f (theory -+ %.1f); density falls by exp(-%.4f y), theory %.4f' % (m, n[1], s[1], n[-1], s[-1], V, fall, 2 * m / V), flush=True)
    with Pool(2) as P: R['film'] = P.map(film, (1, -1), 1)
    json.dump(R, open(sys.argv[1], 'w'), separators=(',', ':')); print('%.0f s' % (time.time() - t0))
