"""neutron.py OUT.json FILM_PREFIX : the experiment of Grenoble (1975) from the Schrödinger equation alone.

A neutron wave with two components (magnetic moment along the field B, and against it) crosses one perfect crystal with three plates, in two dimensions:
      i dψ/dt = [ -∇²/2 + V(x, y) ∓ u B(x, y) ] ψ          (units with ħ = m = 1; the upper sign for the moment along B)
V(x, y) is the lattice of the crystal: inside every plate a weak wave cos(G y), the lattice planes. The planes send a beam that comes under the Bragg angle into the mirror direction, as the planes of silicon do:
      plate 1 sends half of the wave down, plate 2 turns both beams back, plate 3 mixes them.
A magnet stands on the lower way between plates 2 and 3; u is the energy of the moment in its field. For every strength of the field two things are read from the wave:
      1. the direction of the magnetic moment behind the magnet (the three averages of the lower beam, with the upper way closed);
      2. the share of the neutrons that reaches the first detector (the upper beam behind plate 3, with both ways open).
What the program does not contain: the half angle, a rotation of the moment, a Bloch sphere, a minus sign after a turn. They belong to the board and are used only at the end, for the comparison.
Because the equation is linear, the two components are solved one by one, and every start direction of the moment is their sum with the right weights."""
import json, sys, time
from multiprocessing import Pool
import numpy as np
from scipy import fft

NX, NY = 800, 540                                             # points of the plane, spacing 1
KX, G = 1.15, 1.90; KY = G / 2                                # wave numbers of the beam: along the crystal, and half a reciprocal lattice vector across it
S0, X0 = 24.0, 82.0                                           # width and start of the packet
P1, P2, P3 = 175.0, 375.0, 575.0                              # middles of the plates
W = 0.18                                                      # strength of the lattice potential (energy of the beam: 1.11)
DT, T = 0.25, 612 / KX                                        # step and time of flight
M1, M2, EDGE = 402.0, 498.0, 18.0                             # the magnet along x, and its soft edges
x = np.arange(NX)[:, None] * 1.0; y = np.arange(NY)[None, :] * 1.0 - NY / 2
kx = 2 * np.pi * np.fft.fftfreq(NX)[:, None]; ky = 2 * np.pi * np.fft.fftfreq(NY)[None, :]
Q = 4                                                         # the films keep one value for Q x Q points


def rise(u): u = np.clip(u, 0, 1); return u * u * (3 - 2 * u)


def soft(u, a, b, e): return rise((u - a) / e + .5) * rise((b - u) / e + .5)


def plate(c, share):
    """a slab whose thickness sends the given share of a beam at the Bragg angle into the other beam: share = sin²(W d / v)"""
    d = np.arcsin(np.sqrt(share)) * KX / W; return soft(x, c - d / 2, c + d / 2, 4.0)


CRYSTAL = 2 * W * np.cos(G * y) * (plate(P1, .5) + plate(P2, 1.) + plate(P3, .5))
FIELD = soft(x, M1, M2, EDGE) * (y < 0)                       # shape of the magnetic field: only on the lower way
STOP = -.35j * soft(x, 392., 440., 8.) * rise(y / 8.)         # a wall that absorbs the upper beam (only for the first reading)


def start():
    y0 = -KY / KX * (P1 - X0); p = np.exp(-((x - X0) ** 2 + (y - y0) ** 2) / (4 * S0 ** 2) + 1j * (KX * x + KY * y)); return (p / np.sqrt((abs(p) ** 2).sum())).astype(np.complex64)


def fly(job):
    """one component with the energy e in the field; closed = the upper way is closed; frames = number of pictures"""
    e, closed, frames = job; psi = start(); n = int(round(T / DT)); half = np.exp(-.5j * DT * (CRYSTAL + e * FIELD + (STOP if closed else 0))).astype(np.complex64); kin = np.exp(-.5j * DT * (kx ** 2 + ky ** 2)).astype(np.complex64)
    F, when = [], set(np.round(np.linspace(0, n - 1, frames)).astype(int).tolist()) if frames else set()
    for i in range(n):
        if i in when: F.append(psi.copy())
        psi *= half; psi = fft.ifft2(kin * fft.fft2(psi)); psi *= half
        if closed and i * DT * KX > M2 + 22 - X0: break                                      # the beam has left the magnet: read the moment here
    return (psi if closed else (float((abs(psi[:, NY // 2:]) ** 2).sum()), float((abs(psi[:, :NY // 2]) ** 2).sum()))), F


def moment(a, b):
    """the three averages of a neutron whose moment was perpendicular to B at the start: along B, along the start direction, and across both"""
    N = (abs(a) ** 2).sum() + (abs(b) ** 2).sum(); c = 2 * (np.conj(a) * b).sum() / N; return float(((abs(a) ** 2).sum() - (abs(b) ** 2).sum()) / N), float(c.real), float(c.imag)


def block(a): h = a.reshape(NX // Q, Q, NY // Q, Q); return h.mean((1, 3))


def picture(a, b):
    """what a film keeps of one instant: density and direction of the moment"""
    return block((abs(a) ** 2 + abs(b) ** 2) / 2), block(np.conj(a) * b)


if __name__ == '__main__':
    t0 = time.time(); out, prefix = sys.argv[1:3]; U = np.linspace(0, .082, 25)
    jobs = [(s * u, c, 0) for u in U for c in (1, 0) for s in ((-1, 1) if u else (1,))]
    with Pool(4) as p:
        R = {(round(j[0], 9), j[1]): r[0] for j, r in zip(jobs, p.map(fly, jobs, chunksize=1))}; g = lambda u, s, c: R[(round(s * u, 9), c)]
        # 1. the moment behind the magnet
        mo = np.array([moment(g(u, -1 if u else 1, 1), g(u, 1, 1)) for u in U]); turn = np.degrees(np.unwrap(-np.arctan2(mo[:, 2], mo[:, 1]))); size = np.linalg.norm(mo, axis=1)
        # 2. the first detector, for moments that start along B (up), against it (down): every other direction is a sum of the two
        P = np.array([[g(u, s if u else 1, 0)[0] / sum(g(u, s if u else 1, 0)) for s in (-1, 1)] for u in U]); flat = P.mean(1)
        rng = np.random.default_rng(3); cb = 1 - 2 * rng.random(12); lots = np.array([[(1 + c) / 2 * a + (1 - c) / 2 * b for a, b in P] for c in cb])
        # films: no field, and the two strengths for which the moment is back at its start direction (read from the points above)
        one, two = (float(np.interp(a, turn, U)) for a in (360, 720)); n = 96
        F = p.map(fly, [(s * u, 0, n) for u in (0., one, two) for s in (-1, 1)], chunksize=1)
    from PIL import Image
    top = 0; films = []
    for k in range(3): films.append([picture(a, b) for a, b in zip(F[2 * k][1], F[2 * k + 1][1])]); top = max(top, max(np.percentile(d, 99.97) for d, _ in films[-1][n // 6:]))
    for k, f in enumerate(films):
        w, h, col = NX // Q, NY // Q, 12; A = np.zeros((h * (n // col), w * col, 3), np.uint8)
        for i, (d, c) in enumerate(f):
            r, s = i // col, i % col; v = np.clip(d / top, 0, 1) ** .5; ang = np.where(v > .03, (np.degrees(-np.angle(c)) % 360) / 360 * 255, 0)
            A[r * h:(r + 1) * h, s * w:(s + 1) * w, 0] = np.round(v * 255).T[::-1]; A[r * h:(r + 1) * h, s * w:(s + 1) * w, 1] = np.round(ang).T[::-1]
        Image.fromarray(A).save(f'{prefix}{k}.png', optimize=True)
    board = (1 + np.cos(np.radians(turn) / 2)) / 2
    res = {'u': U.tolist(), 'turn': np.round(turn, 2).tolist(), 'moment': np.round(mo, 4).tolist(), 'size': [float(size.min()), float(size.max())], 'P': np.round(flat, 4).tolist(), 'lots': np.round(lots, 4).tolist(), 'cos_start': np.round(cb, 3).tolist(),
           'err': float(abs(flat - board).max()), 'err_lots': float(abs(lots - board).max()), 'one': one, 'two': two, 'film_P': [float((F[2 * k][0][0] + F[2 * k + 1][0][0]) / (sum(F[2 * k][0]) + sum(F[2 * k + 1][0]))) for k in range(3)],
           'film': {'n': n, 'col': 12, 'w': NX // Q, 'h': NY // Q, 'q': Q, 'plates': [P1, P2, P3], 'magnet': [M1, M2], 'nx': NX, 'ny': NY}}
    # the count is back where the wave says: the first strength after zero at which the detector is at its largest again
    fine = np.linspace(500, 900, 4001); back = np.interp(fine, turn, flat); res['count_back'] = float(fine[np.argmax(np.where(fine <= turn[-1], back, 0))])
    json.dump(res, open(out, 'w')); print(len(jobs) + 6, 'runs of the Schrödinger equation in', round(time.time() - t0), 's'); print({k: res[k] for k in ('size', 'err', 'err_lots', 'one', 'two', 'film_P', 'count_back')}); print('turn', np.round(turn, 1).tolist()); print('P   ', np.round(flat, 3).tolist())
    assert res['err'] < .03 and size.min() > .97
