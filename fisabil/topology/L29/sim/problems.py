"""problems.py OUT.json : the answers of the problems of Lecture 29, each found a second time without the formula of the solution (integration, counting all cases, random numbers).
Lengths in magnetic lengths, energies in e^2 / (4 pi epsilon l), charges in units of e unless a unit is named."""
import itertools
import json
import math
import sys
import numpy as np

KB, E, H = 1.380649e-23, 1.602176634e-19, 6.62607015e-34


def pair(m):
    """two electrons with relative exponent m: root of the mean square distance and mean of 1/r, by a sum over r with the weight r^(2m) exp(-r^2/4) r"""
    r = np.linspace(0, 40, 400001)[1:]; w = r ** (2 * m + 1) * np.exp(-r ** 2 / 4); return math.sqrt((w * r ** 2).sum() / w.sum()), float((w / r).sum() / w.sum())


def ring(n, k):
    """k passengers on a ring of n seats with at least two empty seats between neighbours: count of all cases"""
    return sum(all((c[(i + 1) % k] - c[i]) % n >= 3 for i in range(k)) for c in itertools.combinations(range(n), k))


def fermions(N, Q2):
    """N particles without repulsion in the reduced field: fill the shells and couple the open one, by counting the states of every L_z"""
    f = abs(Q2 - 2 * (N - 1)); left, l2 = N, f
    while left > l2 + 1: left -= l2 + 1; l2 += 2
    return max(sum(c) for c in itertools.combinations(range(-l2, l2 + 1, 2), left)) / 2


if __name__ == '__main__':
    R = {}; rng = np.random.default_rng(29)
    R['pairs'] = [[m, *pair(m), 2 * math.sqrt(m + 1), math.gamma(m + .5) / (2 * math.gamma(m + 1))] for m in (0, 1, 2, 3, 5, 7)]
    R['ring'] = [[n, k, ring(n, k)] for n, k in ((12, 4), (13, 4), (14, 4), (15, 5))]
    x = E / 3 * 40e-6 / (2 * KB * .05); up, dn = 1., math.exp(-2 * x); W = 4_000_000; T = 20.; c = rng.poisson(up * T, W) - rng.poisson(dn * T, W); R['noise'] = dict(x=x, coth=1 / math.tanh(x), counted=float(c.var() / c.mean()), S=2 * E / 3 * 200e-12)
    a, b = rng.poisson(30., W), rng.poisson(90., W); c = a + b / 3; R['mixed'] = dict(counted=float(c.var() / c.mean()), rule=2 / 3)
    n = 1.2e15; f = n * H / E; R['field'] = [[p, 2 * p + 1, f * (2 * p + 1) / p, f * (2 * p + 1) / p - 2 * f] for p in (1, 2, 3)]; kf = math.sqrt(4 * math.pi * n); R['orbit'] = dict(kF=kf, r=H / (2 * math.pi) * kf / (E * .5), whole=H / (2 * math.pi) * kf / (E * 2 * f))
    R['sphere'] = [[N, Q, fermions(N, Q)] for N, Q in ((7, 13), (8, 14), (7, 16))]
    q, p, d = 5, 2, 0; U = np.diag(np.exp(2j * np.pi * p * np.arange(q) / q)); V = np.roll(np.eye(q), 1, 0); R['torus'] = dict(error=float(abs(U @ V - np.exp(2j * np.pi * p / q) * V @ U).max()), size=q)
    for k, v in R.items(): print(k, v)
    json.dump(R, open(sys.argv[1], 'w'))
