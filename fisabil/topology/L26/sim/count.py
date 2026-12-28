"""count.py OUT.json : how often the arrow of the plane superconductor p + ip covers the ball, against the height mu of the sea (rooms on a square, bridge t = 1, strength of the bank D = 1)

A pair of rooms k, -k has the matrix [[e, 2 D (sin kx + i sin ky)], [conj., -e]] with e = -2 t (cos kx + cos ky) - mu ; excitation energy E = its upper level.
number   the number of the lower level from the phases round small squares of the zone (the method of Lecture 13); the program knows no formula for it
energy   the smallest excitation energy in the whole zone
shapes   the same attraction V, once with pairs of the shape g = sqrt 2 cos(alpha) and once with g = e^{i alpha} (mean of |g|^2 is 1): the equation of the bank, 1 = N0 V <|g|^2 asinh(w / D |g|)>, is solved for D,
         then the energy won, the sum of (E - |e|) over the layer minus D^2 / V, is added up; ratio of the two against 2 / e"""
import json, sys
import numpy as np

T, D = 1., 1.


def lower(mu, n=40):
    k = 2 * np.pi * np.arange(n) / n; x, y = np.meshgrid(k, k, indexing='ij'); e = -2 * T * (np.cos(x) + np.cos(y)) - mu; d = 2 * D * (np.sin(x) + 1j * np.sin(y)); H = np.empty((n, n, 2, 2), complex); H[..., 0, 0] = e; H[..., 1, 1] = -e; H[..., 0, 1] = d; H[..., 1, 0] = d.conj(); E, u = np.linalg.eigh(H); return E[..., 1], u[..., 0]


def number(u):
    f = lambda a, b: (a.conj() * b).sum(-1); r = lambda a, s: np.roll(a, -1, s); ux, uy, uxy = r(u, 0), r(u, 1), r(r(u, 0), 1); return float(-np.angle(f(u, ux) * f(ux, uxy) * f(uxy, uy) * f(uy, u)).sum() / 2 / np.pi)      # minus: the connection of the course is A = i <n|dn>


def shape(g, v, n=4000):
    """strength of the bank D (unit w) and the energy won (unit N0 w^2) for a shape g(alpha) and an attraction N0 V = v"""
    a = 2 * np.pi * (np.arange(n) + .5) / n; q = abs(g(a)); f = lambda D: 1 - v * np.mean(q ** 2 * np.arcsinh(1 / np.maximum(D * q, 1e-300))); lo, hi = 1e-12, 10.
    for _ in range(200):
        m = np.sqrt(lo * hi); lo, hi = (m, hi) if f(m) < 0 else (lo, m)
    e = np.sinh(np.linspace(0, np.arcsinh(1 / lo), 4001)) * lo; E = np.sqrt(e[None] ** 2 + (lo * q[::40, None]) ** 2); y = E - e[None]; won = np.mean((y[:, 1:] + y[:, :-1]) @ np.diff(e)); return float(lo), float(won - lo ** 2 / v)


if __name__ == '__main__':
    M = np.round(np.arange(-6, 6.01, .25) + .0, 3); C, P = [], []
    for m in M:
        C.append(None if min(abs(m - z) for z in (-4, 0, 4)) < 1e-9 else number(lower(m)[1])); P.append(float(lower(m, 240)[0].min()))
    fine = np.linspace(-6, 6, 241); F = [float(lower(m, 120)[0].min()) for m in fine]; w = [abs(c - round(c)) for c in C if c is not None]
    print('number of the lower level:', [(float(m), None if c is None else round(c)) for m, c in zip(M, C)][::4], 'farthest from a whole number %.1e' % max(w), '; energy zero at mu =', [float(m) for m, p in zip(M, P) if p < 1e-9])
    G = [(v, *shape(lambda a: np.sqrt(2) * np.cos(a), v), *shape(lambda a: np.ones_like(a), v)) for v in (.5, .3, .2)]; R = [[v, d1 / d2, w1 / w2] for v, d1, w1, d2, w2 in G]; print('cos(alpha) against e^{i alpha}: (N0 V, ratio of the banks, ratio of the energies won):', np.round(R, 4).tolist(), '; formulas %.4f, %.4f' % (np.sqrt(2 / np.e), 2 / np.e))
    json.dump(dict(mu=M.tolist(), number=[None if c is None else round(c) for c in C], worst=max(w), fine=fine.round(4).tolist(), energy=np.round(F, 5).tolist(), shapes=R), open(sys.argv[1], 'w'))
