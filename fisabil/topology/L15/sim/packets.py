"""packets.py OUT.json: does a harder push make an electron faster? Schroedinger's equation in time, on two sheets.

honey     the honeycomb: a wave packet near the first tip, upper ladder of energies, three pushes q, 2 q, 3 q (q = distance from the tip in momentum). Theory: speed 3 b t / 2 hbar for every push.
squares   the electrons of gallium arsenide, mass 0.067 electron masses, on a grid of squares of side 5 b; same pushes from the bottom of the band. Theory: speed (2 / grid step) t' sin(q grid step), so it grows with the push.
Both: the middle of the packet and its length along the way, plus pictures of the density. Units of honey.py; one unit of speed is b t / hbar = 6.5e5 m/s."""
import json, sys, time
from math import pi, sin, sqrt
from multiprocessing import Pool
import numpy as np
import scipy.sparse as S
from honey import B_NM, E, HBAR, ME, TIP, T_EV, V, atoms, go, matrix, packet

Q = (.03, .06, .09); T, FR = 300., 30; W, L = 80., 80.; BOX = (-240., 720., -160., 160.); GX, GY = 96, 32                     # time in hbar / t; half length, half width of the packets; the part of the sheet in the pictures
G = 5.; TS = HBAR**2 / (2 * .067 * ME * (G * B_NM * 1e-9)**2) / (T_EV * E)                                                    # grid step and bridge of the second sheet


def film(H, x, y, psi, bound):
    F, way = [], []; bx = np.floor((x - BOX[0]) / (BOX[1] - BOX[0]) * GX).astype(int); by = np.floor((y - BOX[2]) / (BOX[3] - BOX[2]) * GY).astype(int); ok = (bx >= 0) & (bx < GX) & (by >= 0) & (by < GY); c = (by * GX + bx)[ok]
    n0 = np.bincount(c, minlength=GX * GY).clip(1)
    for i in range(FR + 1):
        d = np.abs(psi)**2; m = (d * x).sum(); way.append([i * T / FR, float(m), float(sqrt((d * (x - m)**2).sum())), float(sqrt((d * y * y).sum()))]); F.append((np.bincount(c, d[ok], GX * GY) / n0).reshape(GY, GX))
        if i < FR: psi = go(H, psi, T / FR, bound)
    return np.array(way), np.array(F)


def one(kind, q):
    if kind == 'honey': nx, ny = 620, 400; x, y = (v.ravel() for v in atoms(nx, ny)); x = x - 290; y = y - y.mean(); H, bound, f = matrix(nx, ny), 3.05, V; psi = packet(x, y, nx, ny, TIP + [q, 0], 0, 0, W, L)
    else:
        nx, ny = 214, 120; i, j = np.meshgrid(np.arange(nx), np.arange(ny)); x, y = (G * i - 290).ravel(), (G * (j - (ny - 1) / 2)).ravel(); e = lambda n: S.diags([np.ones(n - 1)] * 2, [1, -1])
        H = -TS * (S.kron(S.eye(ny), e(nx)) + S.kron(e(ny), S.eye(nx))).tocsr().astype(complex); bound, f = 4.05 * TS, 2 * G * TS * sin(q * G); psi = np.exp(-(x / (2 * W))**2 - (y / (2 * L))**2 + 1j * q * x)
    w, F = film(H, x, y, psi / np.linalg.norm(psi), bound); v = float(np.polyfit(w[:, 0], w[:, 1], 1)[0]); u = B_NM * 1e-9 * T_EV * E / HBAR
    print('%s, push %.2f: speed %.3f (formula %.3f) = %.2e m/s, length of the packet %.1f -> %.1f' % (kind, q, v, f, v * u, w[0, 2], w[-1, 2]), flush=True)
    return dict(q=q, v=v, formula=f, way=w.round(3).tolist(), pic=np.round(255 * np.sqrt(F / F[0].max())).clip(0, 255).astype(int).tolist())


if __name__ == '__main__':
    t0 = time.time(); R = dict(q=Q, T=T, frames=FR, box=BOX, grid=(GX, GY), unit=B_NM * 1e-9 * T_EV * E / HBAR)
    with Pool(int(sys.argv[2]) if len(sys.argv) > 2 else None) as P: L = P.starmap(one, [(k, q) for k in ('honey', 'squares') for q in Q], 1)
    R['honey'], R['squares'] = L[:3], L[3:]
    json.dump(R, open(sys.argv[1], 'w'), separators=(',', ':')); print('%.0f s' % (time.time() - t0))
