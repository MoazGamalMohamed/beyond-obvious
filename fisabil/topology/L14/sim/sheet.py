"""sheet.py OUT.json : a crystal sheet in a magnetic field, in real time. Two questions for Schroedinger's equation:

1. orbits   Which way does an electron turn? A wave packet near the bottom of the band, and the same packet with the sign changed on every second house (= near the top of the band).
2. flux     The sheet is filled up to a gap. More flux goes slowly in through a disc in its middle. How many electrons come into a larger circle round the disc?
H = - t sum over bridges, every bridge turns the clock by - (e / hbar) times the integral of A along it (Peierls; electron charge -e, field towards us). One time step = the bridges in four groups,
each group solved exactly. Nothing about Hall numbers is put in. Units: t = hbar = 1, length one house, flux in units of h / e."""
import json, sys, time
from math import pi
import numpy as np


class Sheet:
    def __init__(s, N, phi, R=6.):
        s.N, s.phi, s.R = N, phi, R; c = np.arange(N) - (N - 1) / 2; s.x, s.y = np.meshgrid(c, c, indexing='ij')
        s.ax, s.ay = s.tube(s.x[:-1], s.y[:-1], 1, 0), s.tube(s.x[:, :-1], s.y[:, :-1], 0, 1); s.by = 2 * pi * phi * s.x[:, :-1]        # A = (0, B x)

    def tube(s, x, y, dx, dy):
        """integral along a bridge of the vector potential of one flux quantum spread evenly over a disc of radius R"""
        u, w = np.polynomial.legendre.leggauss(6); f = 0.
        for a, b in zip((u + 1) / 2, w / 2): X, Y = x + a * dx, y + a * dy; r2 = X**2 + Y**2 + 1e-12; f = f + b * (X * dy - Y * dx) / r2 * np.minimum(1, r2 / s.R**2)
        return f

    def turns(s, extra): return -extra * s.ax, -s.by - extra * s.ay                      # clock turned on the way right, on the way up (electron: minus sign)

    def H(s, extra=0.):
        N = s.N; n = lambda i, j: i * N + j; h = np.zeros((N * N, N * N), complex); a, b = s.turns(extra); i, j = np.meshgrid(np.arange(N), np.arange(N), indexing='ij')
        h[n(i[:-1] + 1, j[:-1]).ravel(), n(i[:-1], j[:-1]).ravel()] = -np.exp(1j * a).ravel(); h[n(i[:, :-1], j[:, :-1] + 1).ravel(), n(i[:, :-1], j[:, :-1]).ravel()] = -np.exp(1j * b).ravel(); return h + h.conj().T

    def step(s, U, extra, dt):
        """exp(-i dt H) in four groups of bridges, there and back (error of third order in dt)"""
        a, b = s.turns(extra); G = [(0, 0, a), (0, 1, a), (1, 0, b), (1, 1, b)]
        for g, (ax, o, th) in enumerate(G + G[::-1]):
            if g == 4: continue                                                              # the last group stands twice in the middle: once with the full step
            d = dt if g == 3 else dt / 2; c, k = np.cos(d), 1j * np.sin(d)
            if ax == 0: A, B, f = U[o:-1:2], U[o + 1::2], np.exp(1j * th[o::2])[..., None]
            else: A, B, f = U[:, o:-1:2], U[:, o + 1::2], np.exp(1j * th[:, o::2])[..., None]
            f = f.astype(U.dtype); a0 = A.copy(); A *= c; A += k * f.conj() * B; B *= c; B += k * f * a0
        return U


def orbits(N=56, phi=1 / 70, k0=.62, turns=1.1, frames=75, dt=.05):
    S = Sheet(N, phi); T = turns / (2 * phi); st = int(T / dt / frames) + 1; dt = T / st / frames; R = dict(N=N, phi=phi, T=T); r = k0 / (2 * pi * phi); w = (2 * pi * phi)**-.5      # radius of the circle for a free electron; the cloud as wide as the magnetic length
    for name, sign in (('bottom', 1.), ('top', -1.)):
        # start on the right of the middle, mechanical momentum up; the canonical one is smaller by 2 pi phi x. The last phase belongs to a round cloud in the gauge A = (0, B x): without it the cloud is squeezed twice in every turn
        x0 = r; ky = k0 - 2 * pi * phi * x0; g = np.exp(-((S.x - x0)**2 + S.y**2) / (4 * w**2) + 1j * ky * S.y - 1j * pi * phi * (S.x - x0) * S.y); m = np.add.outer(np.arange(N), np.arange(N)) % 2; g = g * np.where(m, sign, 1.); U = (g / np.linalg.norm(g))[..., None].astype(complex); F, C = [], []
        for i in range(frames + 1):
            d = np.abs(U[..., 0])**2; F.append(d.copy()); C.append([float((d * S.x).sum()), float((d * S.y).sum())])
            if i < frames:
                for _ in range(st): S.step(U, 0., dt)
        C = np.array(C); angle = np.unwrap(np.arctan2(C[:, 1], C[:, 0])); R[name] = dict(way=C.round(3).tolist(), pic=(np.array(F) / np.max(F)).round(4).tolist()); print('orbit near the %s of the band: %+.2f turns while a free electron makes %.2f, radius %.1f to %.1f houses (free electron %.1f)' % (name, (angle[-1] - angle[0]) / 2 / pi, turns, np.hypot(*C.T).min(), np.hypot(*C.T).max(), r), flush=True)
    return R


def flux(c):
    N, p, q, r, quanta, T, R = c; S = Sheet(N, p / q, R); E, V = np.linalg.eigh(S.H()); ne = int(round(r / q * N * N)); B = np.sort(E); mu = None
    # Fermi level in the middle of the gap of the endless sheet (levels in the gap sit on the edge)
    from butterfly import bands
    b = np.sort(-bands(p, q).ravel()).reshape(-1, 2); mu = (b[r - 1, 1] + b[r, 0]) / 2; ne = int((E < mu).sum()); U = V[:, :ne].reshape(N, N, ne).astype(np.complex64); rho = lambda: (np.abs(U)**2).sum(-1); d0 = rho(); circle = np.hypot(S.x, S.y) < S.R + 5
    dt = .1; st = int(T * quanta / dt); every = st // 60; Q, F = [[0., 0.]], [np.zeros((N, N))]; f = lambda u: quanta * (u - np.sin(2 * pi * u) / 2 / pi)
    for i in range(st):
        S.step(U, f((i + .5) / st), dt)
        if (i + 1) % every == 0: d = rho() - d0; Q.append([float(f((i + 1) / st)), float(d[circle].sum())]); F.append(d)
    slope = np.polyfit(*np.array(Q)[len(Q) // 4:].T, 1)[0]; print('phi = %d/%d, %d full bands: %d electrons; %d flux quanta more through the disc bring %+.4f electrons into the circle (slope %+.3f)' % (p, q, r, ne, quanta, Q[-1][1], slope), flush=True)
    return dict(N=N, p=p, q=q, r=r, R=S.R, circle=S.R + 5, quanta=quanta, count=np.round(Q, 4).tolist(), pic=np.round(F, 5).tolist(), middle=float(d0[circle].mean()))


if __name__ == '__main__':
    from multiprocessing import Pool
    t0 = time.time(); R = dict(orbits=orbits())
    with Pool(int(sys.argv[2]) if len(sys.argv) > 2 else None) as P: R['flux'] = P.map(flux, ((34, 1, 3, 1, 3, 60., 6.), (34, 1, 3, 2, 3, 60., 6.), (34, 1, 5, 2, 2, 90., 8.)), 1)
    json.dump(R, open(sys.argv[1], 'w')); print('%.0f s' % (time.time() - t0))
