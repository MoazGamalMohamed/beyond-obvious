"""electron.py MODE OUT : what an electron feels when its spin follows the arrows (Lecture 3).
  turn   a spin 1/2 is carried once round a closed path by a slowly turning field; the Schroedinger equation is solved step by step. The phase that remains after the
         energy phase is taken off is compared with half the area of the path on the ball. Paths: cones of many openings, and the path pole - equator - quarter turn - pole
  kick   a wave of electrons runs over a magnet: i hbar d psi/dt = [p^2/2m_e - (Delta/2) m(r).sigma] psi with two components, split steps with Fourier transforms.
         The program knows no magnetic field, only arrows. Afterwards: mean sideways momentum p_y times the width L_y of the wave, compared with h Q (h = Planck's constant = 2 pi here)
  look   the same with a narrow wave, for the pictures
Units: hbar = m_e = 1, lengths in grid steps. The arrows look down in the middle and up far away; n = number of turns around the middle, Q = -n."""
import sys, json, time, numpy as np
from scipy import fft
MODE, OUT = (sys.argv[1:3] + ['/tmp/electron'])[:2] if len(sys.argv) > 1 else ('turn', '/tmp/electron')
S = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]], complex)


def aligned(m): a = np.array([1 + m[2], m[0] + 1j * m[1]]) if m[2] > -.999999 else np.array([0, 1j + 0]); return a / np.linalg.norm(a)


def carry(path, gap, T):                                                 # path: unit vectors along the closed path; gap*T/hbar >> 1 means slow
    dt = T / (len(path) - 1); c = aligned(path[0]); a = c.copy(); co, si = np.cos(gap * dt / 2), np.sin(gap * dt / 2)
    for m in (path[1:] + path[:-1]) / 2: m = m / np.linalg.norm(m); c = co * c + 1j * si * (m[0] * S[0] + m[1] * S[1] + m[2] * S[2]) @ c
    z = np.vdot(a, c) * np.exp(-1j * gap * T / 2); return float(np.angle(z)), float(abs(z))


def area(path):                                                          # area on the ball enclosed by a closed path, as a fan of small triangles from its middle direction
    p = path.mean(0); p = p / np.linalg.norm(p) if np.linalg.norm(p) > 1e-6 else np.array([0, 0, 1.]); a, b = path[:-1], path[1:]
    return float((2 * np.arctan2(np.cross(a, b) @ p, 1 + (a * b).sum(1) + a @ p + b @ p)).sum())


def texture(X, Y, R, n, w, ring=False):                                  # knot of radius R, wall width w; ring = a second, opposite wall inside (its covering is taken back)
    r = np.hypot(X, Y) + 1e-9; t = n * np.arctan2(Y, X) + np.pi / 2; wall = lambda R: 2 * np.arctan2(np.sinh(R / w), np.sinh(r / w)); be = wall(R) + (wall(R * .42) if ring else 0) if n else 0 * r
    return np.stack([np.sin(be) * np.cos(t), np.sin(be) * np.sin(t), np.cos(be)])


def covering(m):                                                         # Berg and Luescher, m[3, x, y], open sheet
    a, b, c, d = m[:, :-1, :-1], m[:, 1:, :-1], m[:, 1:, 1:], m[:, :-1, 1:]; dot = lambda u, v: (u * v).sum(0); f = lambda u, v, w: 2 * np.arctan2(dot(u, np.cross(v, w, axis=0)), 1 + dot(u, v) + dot(v, w) + dot(w, u))
    return (f(a, b, c) + f(a, c, d)) / (4 * np.pi)


def wave(m, k, gap, T, dt, x0, sx, sy=None, y0=0., film=0):              # m[3, Nx, Ny]; the wave starts at x0 with momentum k along x, width sx along x, over the whole width or a Gaussian sy along y
    Nx, Ny = m.shape[1:]; x = np.arange(Nx) - Nx / 2 + .5; y = np.arange(Ny) - Ny / 2 + .5; kx = 2 * np.pi * np.fft.fftfreq(Nx)[:, None]; ky = 2 * np.pi * np.fft.fftfreq(Ny)[None]; K = np.exp(-1j * dt * (kx ** 2 + ky ** 2) / 2)
    f = np.exp(-(x - x0) ** 2 / 4 / sx ** 2 + 1j * k * x)[:, None] * (np.ones(Ny) if sy is None else np.exp(-(y - y0) ** 2 / 4 / sy ** 2))[None]; p = np.stack([f, 0 * f]).astype(complex); p /= (abs(p) ** 2).sum() ** .5
    c, s = np.cos(gap * dt / 4), 1j * np.sin(gap * dt / 4); u, v, w = c + s * m[2], s * (m[0] - 1j * m[1]), s * (m[0] + 1j * m[1]); z = c - s * m[2]; n = int(round(T / dt)); out = []; P = []
    V = lambda p: np.stack([u * p[0] + v * p[1], w * p[0] + z * p[1]])
    for i in range(n + 1):
        if film and i % max(1, n // film) == 0: out.append((abs(p) ** 2).sum(0).astype(np.float32))
        if i % max(1, n // 60) == 0: q = abs(fft.fft2(p)) ** 2; P.append([i * dt, float((q * ky).sum() / q.sum())])
        if i < n: p = V(p); p = fft.ifft2(K * fft.fft2(p)); p = V(p)
    d = (abs(p) ** 2).sum(0); q = abs(fft.fft2(p)) ** 2; qs = q.sum(0); a = np.arctan2(np.fft.fftshift(ky[0]), k)
    return dict(ky=float((q * ky).sum() / q.sum()), back=float(qs[kx[:, 0] < 0].sum() / qs.sum()), flip=float((abs(p[1]) ** 2).sum()), left=float(d[:Nx // 2].sum()), film=np.array(out), P=P)


if __name__ == '__main__':
    t0 = time.time(); quick = 'quick' in sys.argv; out = {}
    if MODE == 'turn':
        out = dict(cones=[]); N = 1500 if quick else 6000; f = np.linspace(0, 2 * np.pi, N); T = 400.; worst = 0
        for be in np.radians(np.arange(10, 180, 10)):
            p = np.stack([np.sin(be) * np.cos(f), np.sin(be) * np.sin(f), np.full(N, np.cos(be))], 1); g, c = carry(p, 1., T); O = 2 * np.pi * (1 - np.cos(be)); d = np.angle(np.exp(1j * (g + O / 2))); worst = max(worst, abs(d)); out['cones'].append([float(np.degrees(be)), O, O / 2 + d, c])
        print('17 cones: largest distance of the phase from half the area = %.4f rad (falls like hbar/(gap T); smallest overlap %.4f)' % (worst, min(c[3] for c in out['cones'])))
        a = np.linspace(0, np.pi / 2, N // 3); o = 0 * a; p = np.concatenate([np.stack([np.sin(a), o, np.cos(a)], 1), np.stack([np.cos(a), np.sin(a), o], 1)[1:], np.stack([o, np.sin(a), np.cos(a)], 1)[::-1][1:]]); g, c = carry(p, 1., 1600.); print('pole - equator - quarter turn - pole: area %.5f (pi/2 = %.5f), phase %.4f, half the area %.4f' % (area(p), np.pi / 2, abs(g), np.pi / 4)); out['octant'] = [area(p), abs(g)]
    if MODE in ('kick', 'look'):
        Ly, Nx, R, w, k, gap = (72, 256, 16., 6., 1.2, 1.2) if quick else (120, 432, 26., 10., 1.2, 1.2); x0 = -Nx * .3; X, Y = np.meshgrid(np.arange(Nx) - Nx / 2 + .5, np.arange(Ly) - Ly / 2 + .5, indexing='ij'); T = .6 * Nx / k; dt = .1
        if MODE == 'kick':
            for name, a in (('one knot', dict(n=1)), ('knot turned the other way', dict(n=-1)), ('double knot', dict(n=2)), ('knot inside an opposite knot', dict(n=1, ring=True)), ('all up', dict(n=0))):
                m = texture(X, Y, R, a['n'], w, a.get('ring', False)); Q = covering(m).sum(); r = wave(m, k, gap, T, dt, x0, Nx / 18); r.pop('film'); r.update(Q=float(Q), kick=r['ky'] * Ly / 2 / np.pi); out[name] = r; print('%-30s Q = %+.4f   p_y L_y / h = %+.4f   (sent back %.1e, spin left behind %.1e)' % (name, Q, r['kick'], r['back'], r['flip']), flush=True)
        else:                                                                # pictures: a narrow wave on one knot and on its opposite; a wave over the whole width on a knot inside an opposite knot
            films = {}; B = lambda F: (np.sqrt(F / F.max()) * 255).astype(np.uint8)
            for name, a, Ly, R, w, k, sy in (('minus', dict(n=1), 200, 16., 6., .8, 7.), ('plus', dict(n=-1), 200, 16., 6., .8, 7.), ('ring', dict(n=1, ring=True), 120, 26., 10., 1.2, None)):
                if len(sys.argv) > 3 and name not in sys.argv[3:] and not quick: continue
                Nx = 320 if sy else 432; X, Y = np.meshgrid(np.arange(Nx) - Nx / 2 + .5, np.arange(Ly) - Ly / 2 + .5, indexing='ij'); m = texture(X, Y, R, a['n'], w, a.get('ring', False)); r = wave(m, k, gap, .66 * Nx / k, dt, -Nx * .3, Nx / 18, sy=sy, film=30 if quick else 100)
                films[name] = B(r['film']); films['m_' + name] = m.astype(np.float32); out[name] = dict(ky=r['ky'], angle=float(np.degrees(np.arctan2(r['ky'], k))), Ly=Ly, R=R); print(name, 'mean sideways momentum %.4f, angle %.1f degrees' % (r['ky'], out[name]['angle']), flush=True)
            np.savez_compressed(OUT + '.npz', **films)
    json.dump(out, open(OUT + '.json', 'w')); print('%.0f s' % (time.time() - t0))
