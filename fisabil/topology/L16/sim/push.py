"""push.py OUT.json: Hall's experiment without a magnetic field, in real time.

The sheet is closed to a tube, NX houses round, and ends above and below. The lower band is full. The electrons are pushed along + x: their momentum along the tube grows, hbar dq/dtau = push, until the angle of one trip
round the tube has grown by one whole turn (one flux quantum through the tube, Lecture 12). Every occupied state is followed with the Schroedinger equation in time (Crank-Nicolson, the norm is kept exactly).
On the tube a state has one of NX momenta along x, and the push moves all of them together, so the tube falls into NX strips, each one house wide. The program counts the electrons in the upper half of the tube;
it knows neither C nor any formula of the lecture. Theory: C electrons go from the lower border to the upper one (to the left of the push for C > 0, Lecture 13), C = (sgn m_K - sgn m_K') / 2.

1. film     electrons in every row against time for C = + 1, 0, - 1
2. stairs   the number that crossed against m. Theory: 1 as long as |m| < 3 sqrt(3) s, 0 beyond
3. angle    the number that crossed against phi for m = 0. Theory: + 1 for 0 < phi < pi, - 1 for - pi < phi < 0
Units of haldane.py."""
import json, sys, time
from math import pi, sqrt
from multiprocessing import Pool
import numpy as np
from haldane import atoms, matrix, parts, trim

S, NX, NY, DT, T = .12, 48, 24, .3, 240.


def pump(q, frames=48):
    m, phi = q; wrap = (True, False); keep = trim(1, NY, wrap=wrap); y = atoms(1, NY)[1].ravel()[keep]; turn = 2 * pi / (NX * sqrt(3)); n = int(round(T / DT)); levels = np.unique(np.round(y, 3)); up = y > (y.min() + y.max()) / 2; u = sqrt(3) / 2
    at = lambda k: matrix(1, NY, m, S, phi, wrap, keep=keep, extra=lambda a, b, dx, dy: -k * dx).toarray()                   # a strip with the wave exp(i k x): a jump by dx gets exp(- i k dx)
    ks = [2 * pi * l / 5 / u for l in range(5)]; H5 = [at(k) for k in ks]; P5 = {j: sum(H * np.exp(1j * k * j * u) for H, k in zip(H5, ks)) / 5 for j in range(-2, 3)}                  # jumps have dx = j sqrt(3) / 2, j = -2 ... 2
    assert np.allclose(sum(P5[j] * np.exp(-1j * .7 * j * u) for j in P5), at(.7))
    k0 = (np.arange(NX) + .12) * turn; ham = lambda q: sum(P5[j][None] * np.exp(-1j * (k0 + q) * j * u)[:, None, None] for j in P5)
    a = np.arange(60) * 2 * pi / 60; d0, dx, dy, dz = parts(*np.meshgrid(a, a), m, S, phi); d = np.sqrt(dx**2 + dy**2 + dz**2); top = ((d0 - d).max() + (d0 + d).min()) / 2                                            # the electrons fill the tube up to the middle of the gap
    e, v = np.linalg.eigh(ham(0.)); e = e - top; full = v * (e < 0)[:, None, :]; n0 = (np.abs(full)**2).sum((0, 2)); film, count, one = [], [], np.eye(len(y))[None]
    for i in range(n + 1):
        if i % (n // frames) == 0: r = (np.abs(full)**2).sum((0, 2)) - n0; film.append([float(r[np.abs(y - w) < .01].sum()) for w in levels]); count.append([i / n, float(r[up].sum())])
        if i < n: H = ham(turn * (i + .5) / n); full = np.linalg.solve(one + .5j * DT * H, full - .5j * DT * (H @ full))
    N = (np.abs(full)**2).sum(1); return dict(m=m, phi=phi, electrons=int((e < 0).sum()), atoms=e.size, rows=levels.tolist(), film=np.round(film, 4).tolist(), count=np.round(count, 5).tolist(), end=float(r[up].sum()), norm=float(np.abs(N[e < 0] - 1).max()))


if __name__ == '__main__':
    t0 = time.time(); edge = 3 * sqrt(3) * S; film = [(0., pi / 2), (1.6 * edge, pi / 2), (0., -pi / 2)]; stairs = [(f * edge, pi / 2) for f in (-1.6, -1.3, -.8, -.4, .4, .8, 1.3)]; angle = [(0., a * pi / 6) for a in (-5, -4, -2, -1, 1, 2, 4, 5)]
    with Pool(int(sys.argv[2]) if len(sys.argv) > 2 else None) as P: out = P.map(pump, film + stairs + angle, 1)
    R = dict(s=S, T=T, round=NX, film=out[:3], stairs=sorted([[o['m'] / edge, o['end']] for o in out[:2] + out[3:10]]), angle=sorted([[o['phi'], o['end']] for o in [out[0], out[2]] + out[10:]]))
    for o, name in zip(out, ('C = +1', 'C = 0', 'C = -1')): print('%s: %d electrons on %d atoms; after one turn %+.4f more in the upper half; norm kept to %.0e' % (name, o['electrons'], o['atoms'], o['end'], o['norm']))
    print('against m / (3 sqrt3 s):', [[round(a, 2), round(b, 4)] for a, b in R['stairs']]); print('against phi / pi:', [[round(a / pi, 3), round(b, 4)] for a, b in R['angle']]); json.dump(R, open(sys.argv[1], 'w'), separators=(',', ':')); print('%.0f s' % (time.time() - t0))
