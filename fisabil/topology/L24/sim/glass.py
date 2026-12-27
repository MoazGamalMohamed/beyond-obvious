"""glass.py OUT.json : how wide is the glass? (step 4 of Lecture 24)

A pumped electron raises the surface by 1 / g, g = density of states of one Weyl point at the surface of the sea mu. In a field B the states of a point stand on the chiral level (g is the same at every energy) and on the turning levels
E = sqrt(k_z^2 + 2 N B),  hbar = v = e = 1, 1 / l^2 = B:
    g(E) = B / (4 pi^2) [1 + 2 sum over N >= 1, 2 N B < E^2, of |E| / sqrt(E^2 - 2 N B)]
    formulas: weak field  g = mu^2 / (2 pi^2),   strong field (only the chiral level is occupied)  g = B / (4 pi^2)
The number of electrons of the crystal is fixed, so mu is found again for every field. Extra conductivity of a pair of points: sigma = 2 e^4 tau B^2 / (h^4 g) = 2 tau B^2 / ((2 pi)^4 g), tau (the time of leaking) held fixed.
Everything is given in units of its value for the surface mu0 at B = 0; the temperature T smooths the edges of the levels. B_Q = field above which only the chiral level is occupied at T = 0: B_Q = (sqrt 2 / 3)^(2/3) mu0^2."""
import json, sys
import numpy as np

pi = np.pi; BQ = (2 ** .5 / 3) ** (2 / 3)


def count(mu, B, T, N=None):
    """electrons of one point above E = 0 minus holes below it, and its density of states g_T = dn / dmu. For every level the integral over k_z is done first with numbers; levels far above mu + 20 T do not matter"""
    if B == 0:
        x = np.linspace(-1, 1, 40001) * (abs(mu) + 25 * T); f = 1 / (4 * T * np.cosh(np.clip((x - mu) / 2 / T, -300, 300)) ** 2); w = x[1] - x[0]; return float((x ** 3 / (6 * pi ** 2) * f).sum() * w), float((x ** 2 / (2 * pi ** 2) * f).sum() * w)
    top = abs(mu) + 25 * T; k = np.linspace(0, top, 6001); w = (k[1] - k[0]) * np.r_[.5, np.ones(len(k) - 2), .5]; n = B * mu / (4 * pi ** 2); g = B / (4 * pi ** 2); fd = lambda e: 1 / (np.exp(np.clip(e / T, -300, 300)) + 1); df = lambda e: 1 / (4 * T * np.cosh(np.clip(e / 2 / T, -300, 300)) ** 2)
    for N in range(1, int(top ** 2 / (2 * B)) + 1): E = np.sqrt(k * k + 2 * N * B); n += 2 * B / (4 * pi ** 2) * ((fd(E - mu) - fd(E + mu)) * w).sum(); g += 2 * B / (4 * pi ** 2) * ((df(E - mu) + df(E + mu)) * w).sum()
    return float(n), float(g)


def surface(n, B, T):
    lo, hi = 0., 3.
    for _ in range(60):
        m = (lo + hi) / 2
        if count(m, B, T)[0] < n: lo = m
        else: hi = m
    return (lo + hi) / 2


if __name__ == '__main__':
    T = .05; n = count(1., 0, 1e-3)[0]; m0 = surface(n, 0, T); g0 = 1 / (2 * pi ** 2); s0 = 2 * BQ ** 2 / (2 * pi) ** 4 / g0; b = np.r_[np.arange(.08, 1., .02), np.arange(1., 3.01, .05)]; rows = []
    for x in b: B = x * BQ; m = surface(n, B, T); g = count(m, B, T)[1]; rows.append([float(x), m, g / g0, 2 * B * B / (2 * pi) ** 4 / g / s0])
    R = np.array(rows); weak = R[:, 0] ** 2; strong = 2 * R[:, 0] * BQ / (2 * pi) ** 4 * 4 * pi ** 2 / s0; print('number of electrons %.6f (formula 1 / (6 pi^2) = %.6f); surface at B = 0: %.4f; B_Q = %.4f mu0^2' % (n, 1 / 6 / pi ** 2, m0, BQ))
    for i in (0, 4, 9, 20, 46, 60, len(R) - 1): print('B / B_Q %.2f  surface %.3f  width of the glass / weak formula %.4f, / strong formula %.4f' % (R[i, 0], R[i, 1], R[i, 3] and weak[i] / R[i, 3], strong[i] / R[i, 3]))
    json.dump(dict(T=T, BQ=BQ, rows=rows, weak=weak.tolist(), strong=strong.tolist()), open(sys.argv[1], 'w'))
