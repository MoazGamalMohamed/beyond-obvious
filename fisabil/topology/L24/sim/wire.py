"""wire.py OUT.json : how well does the crystal conduct along the field? (step 4 of Lecture 24)

The building (J = 1) as a wire: L x L cells round (both ways closed, so it has no faces and no Fermi arcs), Nz floors with impurities between two endless clean pieces of the same crystal; N_phi flux quanta along the wire.
Conductance at the energy of the points from the formula of Landauer and Buettiker, G = (e^2/h) Tr[Gamma_L G Gamma_R G+], floor by floor (recursive Green's functions). Nothing about points or hands is put in.
    clean   every flux quantum opens one street: G = N_phi e^2 / h
    smooth  a landscape that changes slowly (correlation length xi floors) cannot carry an electron from one point to the other: their distance 2 K in momentum is too long
    sharp   every room has its own random energy (rms eta): it can. Formula for the way without turning back (golden rule, arrow down, half of the weight in every room):
                l_chi = 2 v_z^2 / (eta^2 phi),   G = N_phi (e^2 / h) / (1 + Nz / l_chi),   phi = N_phi / L^2
            with the slope v_z of the level zero in this field (the field lifts the weak bridge, t1 -> t1 + pi phi t3, see ladder.py)."""
import json, sys, time
import numpy as np
from multiprocessing import Pool
from model import *

pi = np.pi; J = 1.; L = 12; NZ = 40; ENERGY = .01; W_SMOOTH, W_SHARP = .15, .6


def speed(phi): u = P['t1'] + pi * phi * P['t3']; return u * P['t2'] * np.sin(np.arccos((J ** 2 - u ** 2 - P['t2'] ** 2) / (2 * u * P['t2']))) / J                 # slope of J - |u + t2 exp(i k)| at its zero


def golden(N): phi = N / L ** 2; return N / (1 + NZ * W_SHARP ** 2 * phi / (2 * speed(phi) ** 2))


def floor(L, N):
    """one floor, order: room, place, arrow. Flux N / L^2 through every tile, ends joined with the phase that a uniform field needs, and turned by pi (no momentum zero without field)"""
    h = building(J); H = np.zeros((4 * L * L, 4 * L * L), complex); f = N / L ** 2; X, Y = np.meshgrid(np.arange(L), np.arange(L), indexing='ij'); a = (X * L + Y).ravel()
    for (dx, dy, dz), m in h.items():
        if dz: continue
        x, y = X + dx, Y + dy; w = np.exp(-2j * pi * f * dy * (X + dx / 2)); w = np.where(x == L, -w * np.exp(2j * pi * f * L * Y), w); w = np.where(x < 0, -w * np.exp(-2j * pi * f * L * Y), w); w = np.where((y == L) | (y < 0), -w, w); b = ((x % L) * L + y % L).ravel()
        for r in range(2):
            for s in range(2):
                for t in range(2):
                    for u in range(2):
                        c = m[2 * r + s, 2 * t + u]
                        if c: H[r * 2 * L * L + 2 * b + s, t * 2 * L * L + 2 * a + u] += c * w.ravel()
    return H


def lead(H, E, up):
    """Green's function of the last floor of an endless clean piece below (up = False) or above (up = True): the block of the room that touches the wire (Lopez Sancho, Lopez Sancho and Rubio 1985)"""
    n = len(H) // 2; I = (E + 1e-9j) * np.eye(2 * n); T = np.zeros_like(H); T[:n, n:] = P['t2'] * np.eye(n)                      # T leads from room 2 to room 1 of the floor above
    a, b = (T.conj().T, T) if up else (T, T.conj().T); es, e = H.copy(), H.copy()                                                # a: coupling through which the neighbour deeper in the lead is felt
    for _ in range(40):
        g = np.linalg.inv(I - e); ag, bg = a @ g, b @ g; es = es + ag @ b; e = e + ag @ b + bg @ a; a, b = ag @ a, bg @ b
        if abs(a).max() < 1e-13: break
    G = np.linalg.inv(I - es); return G[:n, :n] if up else G[n:, n:]


def through(H, V, sl, sr, E):
    """V (floors, rooms, places): energies of the rooms. Transmission from the lower lead to the upper one"""
    n = len(H) // 2; I = E * np.eye(n); t2 = P['t2']; c = H[:n, n:]; S = sl; G = None
    for j, v in enumerate(V):
        d1, d2 = np.repeat(v[0], 2), np.repeat(v[1], 2); A = np.linalg.solve(I - H[:n, :n] - np.diag(d1) - S, c)
        B = I - H[n:, n:] - np.diag(d2) - c.conj().T @ A - (sr if j == len(V) - 1 else 0); g = np.linalg.inv(B); step = A @ g; G = step if G is None else G @ (t2 * step); S = t2 ** 2 * g
    gl, gr = 1j * (sl - sl.conj().T), 1j * (sr - sr.conj().T); return float(np.trace(gl @ G @ gr @ G.conj().T).real)


def landscape(rng, kind, w, xi=2.):
    if kind == 'clean': return np.zeros((NZ, 2, L * L))
    if kind == 'sharp': return w * rng.normal(size=(NZ, 2, L * L))
    n = (4 * NZ, L, L); z = np.fft.fftfreq(n[0], .5) * 1.; q = lambda m, d=1.: 2 * pi * np.fft.fftfreq(m, d); kz, kx, ky = np.meshgrid(q(n[0], .5), q(L), q(L), indexing='ij')         # half floors: the rooms lie half a floor apart
    F = np.fft.ifftn(np.fft.fftn(rng.normal(size=n)) * np.exp(-(kx ** 2 + ky ** 2 + kz ** 2) * xi ** 2 / 2)).real; F = w * (F - F.mean()) / F.std(); return F[:2 * NZ].reshape(NZ, 2, L * L)


def job(a):
    N, kinds, samples = a; H = floor(L, N); t2 = P['t2']; sl, sr = t2 ** 2 * lead(H, ENERGY, False), t2 ** 2 * lead(H, ENERGY, True); out = {}
    for kind, w in kinds: rng = np.random.default_rng(1000 * N + len(kind) + int(100 * w)); out[f'{kind} {w}'] = [through(H, landscape(rng, kind, w), sl, sr, ENERGY) for _ in range(1 if kind == 'clean' else samples)]
    return N, out


if __name__ == '__main__':
    t0 = time.time(); quick = len(sys.argv) > 2; NN = [1, 4, 8] if quick else list(range(0, 11)); S = 3 if quick else 16; kinds = (('clean', 0.), ('smooth', W_SMOOTH), ('sharp', W_SHARP)); jobs = [(N, kinds, S) for N in NN]
    with Pool(2) as p: R = dict(p.map(job, jobs, chunksize=1))
    for N in NN: print('flux quanta %2d :' % N, '  '.join('%s %.3f +- %.3f' % (k, np.mean(v), np.std(v) / len(v) ** .5) for k, v in R[N].items()), '  formula for sharp %.3f' % golden(N))
    json.dump(dict(L=L, Nz=NZ, N=NN, G={k: [R[N][k] for N in NN] for k in R[NN[0]]}, golden=[float(golden(N)) for N in NN]), open(sys.argv[1], 'w')); print('%.0f s' % (time.time() - t0))
