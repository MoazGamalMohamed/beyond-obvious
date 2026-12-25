"""ab.py OUT [WORKERS] : a wave and a magnet it never touches (Lecture 6; Aharonov and Bohm 1959, Tonomura et al. 1986).
An electron wave runs over a lattice of points towards a wall with two slits. A round magnet stands inside the wall, between the slits; the field is not zero only there, and the wall is closed: no hop leads into it.
The field enters in the only way quantum mechanics knows: a hop from r to r' gets the angle (e/hbar) A.(r' - r), with A(r) = Phi/(2 pi r) round the magnet outside it and Phi r/(2 pi R^2) inside.
  fringes   count on the screen behind the wall, for ten values of the flux; the shift of the fringes in units of their distance, against Phi/(h/e)
  touch     the largest probability ever found on the magnet
  choice    the same with another A for the same field: all of it on one line of hops that starts at the magnet (the wave that starts is the same in both: same count and same speed everywhere)
  films     the wave for Phi = 0 and for Phi = h/2e"""
import sys, json, time, base64, numpy as np
from concurrent.futures import ProcessPoolExecutor
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/ab'; quick = 'quick' in sys.argv; NW = int(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2].isdigit() else 1
NX, NY = (300, 320) if quick else (420, 480); XW, TH, GAP, SL, LAM = 110, 20, 44, 12, 11.; RM = 8.; SCR = NX - 60; K0 = 2 * np.pi / LAM; YC = NY / 2 - .5; XM = XW + TH / 2 - .5


def links(flux, line):
    """angles of the hops (x -> x+1) and (y -> y+1) for the flux in units of h/e"""
    x, y = np.meshgrid(np.arange(NX), np.arange(NY), indexing='ij')
    if line: ax, ay = np.zeros((NX, NY)), np.zeros((NX, NY)); ay[int(XM) + 1:, int(YC)] = 2 * np.pi * flux; return ax, ay                         # every hop across the half-line x > XM gets the whole angle
    def A(px, py): r2 = (px - XM) ** 2 + (py - YC) ** 2; f = flux / np.maximum(r2, RM ** 2); return -f * (py - YC), f * (px - XM)
    n = 8; s = (np.arange(n) + .5) / n; ax = sum(A(x + q, y)[0] for q in s) / n; ay = sum(A(x, y + q)[1] for q in s) / n; return ax, ay


def run(job):
    flux, line, film = job; x, y = np.meshgrid(np.arange(NX), np.arange(NY), indexing='ij'); wall = (x >= XW) & (x < XW + TH); Y = np.abs(y - YC); slit = (Y > GAP / 2) & (Y < GAP / 2 + SL); free = ~(wall & ~slit); free[[0, -1]] = False; free[:, [0, -1]] = False; ax, ay = links(flux, line)
    ux = (np.exp(1j * ax) * (free & np.roll(free, -1, 0)))[:-1].astype(np.complex64); uy = (np.exp(1j * ay) * (free & np.roll(free, -1, 1)))[:, :-1].astype(np.complex64)                                                # hop from r+1 to r carries +angle, back the opposite
    d = np.minimum.reduce([x, NX - 1 - x, y, NY - 1 - y]); damp = np.exp(-.04 * np.clip(1 - d / 40., 0, 1) ** 2).astype(np.float32)                                                                                   # soft edge, swallows the wave
    psi = np.exp(-((x - 52.) / 20) ** 2 / 2 - ((y - YC) / 62.) ** 2 / 2 + 1j * K0 * x) * free; psi = psi if line else psi * np.exp(1j * flux * np.arctan2(YC - y, XM - x)); psi = (psi / np.linalg.norm(psi)).astype(np.complex64); v = 2 * np.sin(K0); dt = .1

    def H(p): q = np.zeros_like(p); q[:-1] -= ux.conj() * p[1:]; q[1:] -= ux * p[:-1]; q[:, :-1] -= uy.conj() * p[:, 1:]; q[:, 1:] -= uy * p[:, :-1]; return q
    n = int((SCR - 52 + 90) / v / dt); old = psi; h = H(psi); psi = psi - 1j * dt * h - dt * dt / 2 * H(h); count = np.zeros(NY); inside = (x - XM) ** 2 + (y - YC) ** 2 < RM ** 2; touch = 0.; pics = []
    for i in range(1, n):
        new = old * damp - 2j * dt * H(psi); old, psi = psi * damp, new * damp; count += np.abs(psi[SCR]) ** 2
        if i % 50 == 0: touch = max(touch, float((np.abs(psi[inside]) ** 2).max()))
        if film and i % (n // 48) == 0: pics.append(np.abs(psi[::2, ::2]) ** 2)
    if film: P = np.array(pics); P /= np.quantile(P[len(P) // 3:], .9995); P = (np.clip(P, 0, 1) ** .5 * 255).astype(np.uint8); return flux, line, count, touch, P
    return flux, line, count, touch, None


def dark(c):
    """places of the dark fringes in the middle of the screen (parabola through the three lowest points)"""
    y = np.arange(NY) - YC; i = np.arange(1, NY - 1); m = i[(c[i] < c[i - 1]) & (c[i] <= c[i + 1])]; m = m[np.abs(y[m]) < 1.7 * LAM * (SCR - XM) / (GAP + SL)]; return np.array([y[j] + .5 * (c[j - 1] - c[j + 1]) / (c[j - 1] - 2 * c[j] + c[j + 1]) for j in m])


if __name__ == '__main__':
    t0 = time.time(); fl = [0, .25, .5] if quick else [0, .125, .25, .375, .5, .625, .75, .875, 1.]; jobs = [(f, False, f in (0, .5)) for f in fl] + [(.25, True, False)]
    with ProcessPoolExecutor(NW) as ex: res = list(ex.map(run, jobs))
    c0 = res[0][2]; y0 = dark(c0); D = float(np.diff(y0).mean()); R = dict(y=(np.arange(NY) - YC).tolist(), counts=[], shift=[], NX=NX, NY=NY, wall=[XW, TH, GAP, SL], magnet=[XM, YC, RM], screen=SCR, fringe=D); last = 0.
    for flux, line, c, touch, P in res:
        z = dark(c); s = np.median([(q - y0[np.argmin(np.abs(y0 - q))]) / D for q in z]); s += round((-flux if line else last) - s); last = last if line else s; R['counts'].append((c / c0.max()).round(5).tolist()); R['shift'].append([flux, int(line), float(s), touch])
        if P is not None: open(OUT + '_film%g.bin' % flux, 'wb').write(P.tobytes()); R['film%g' % flux] = P.shape
    print('dark fringes for no flux at %s, distance %.1f lattice steps; largest probability on the magnet %.0e' % (np.round(y0, 1).tolist(), D, max(r[3] for r in res))); print('flux in h/e and shift in fringes:', ', '.join('%.3f -> %.3f%s' % (a, b, ' (other A)' if l else '') for a, l, b, _ in R['shift']))
    a, b = np.array(R['counts'][fl.index(.25)]), np.array(R['counts'][-1]); print('two choices of A for the same field: counts differ by at most %.1e of the brightest fringe' % np.abs(a - b).max()); json.dump(R, open(OUT + '.json', 'w')); print('%.0f s' % (time.time() - t0))
