"""light.py OUT.json: which part of the light does one sheet of carbon swallow?

Every photon lifts one electron from the lower ladder to the upper one at the same momentum; the light's push is the operator of the speed, dH / hbar dk. Counting all momenta on the line 2 |h| = energy of the photon:
    sigma = (4 copies come from the sum over both valleys and the factor 2 for the spin) pi e^2 / omega * sum |<up| v_x |low>|^2 delta(2 |h| - hbar omega),   swallowed share = sigma / (eps0 c).
Theory of the cone: sigma = e^2 / 4 hbar, share = pi alpha with alpha = e^2 / (4 pi eps0 hbar c) = 1 / 137.036, whatever the speed v and the colour of the light.
Theory of the honeycomb to the next order (proof in the notes): share = pi alpha (1 + (hbar omega)^2 / (9 t^2)).
Second test, the sum rule: sigma added up over all colours is fixed by the energy of the bridges alone, (pi / 2) (b^2 / 2) * |energy of the bridges| per area in units of e^2 / hbar^2 (Kubo)."""
import json, sys
from math import pi, sqrt
import numpy as np
from scipy.optimize import brentq
from honey import A1, A2, C, E, EPS0, HBAR, HOUSE, TIP, T_EV, h, steps

ALPHA = E * E / (4 * pi * EPS0 * HBAR * C); R = dict(alpha=ALPHA, share=pi * ALPHA)


def swallowed(w, t=1., stretch=1., n=720):
    """share for a photon of energy w, bridges t. The line 2 |h| = w is followed round one tip, angle by angle (w < 2 t: the line is closed); average of the two directions of the light"""
    a = (np.arange(n) + .5) * 2 * pi / n; u = np.stack([np.cos(a), np.sin(a)], -1); f = lambda q, i: 2 * t * abs(h(*steps(TIP + q * u[i]))) - w; q = np.array([brentq(f, 1e-9, .95, args=(i,)) for i in range(n)]); k = TIP + q[:, None] * u
    k1, k2 = steps(k); z = t * h(k1, k2); e = np.abs(z); p = z / e                                                            # H = -((0, z*), (z, 0))
    dz = [1j * t * (A1[c] * np.exp(1j * k1) + A2[c] * np.exp(1j * k2)) - 1j * (0, 1)[c] * z for c in (0, 1)]                  # the last term: the second atom really stands one bridge above the first
    pull = [np.imag(np.conj(p) * d) for d in dz]                                                                              # <up| dH |low> = i Im(p* dz) up to a sign
    slope = 2 * sum(np.real(np.conj(p) * d) * u[:, c] for c, d in enumerate(dz)); weight = q / np.abs(slope) * (2 * pi / n) / (2 * pi)**2                     # d2k delta(2 e - w) along the ray
    s = sum((x**2 * weight).sum() for x in pull) / 2 * 2 * 2 * pi / w; return 4 * s * pi * ALPHA                               # in units of e^2 / hbar: 2 valleys, 2 spins; share = s * 4 pi alpha


if __name__ == '__main__':
    print('pi alpha = %.4f %%, 1 / alpha = %.3f' % (100 * pi * ALPHA, 1 / ALPHA)); R['curve'] = []
    for ev in (.05, .1, .3, .5, 1., 1.6, 2., 2.4, 3., 3.2, 4., 5.):
        x = ev / T_EV; s = swallowed(x); f = pi * ALPHA * (1 + x * x / 9); R['curve'].append([ev, s, f]); print('photon %.2f eV: swallowed %.4f %%, formula %.4f %%' % (ev, 100 * s, 100 * f))
    R['speed'] = [[t, swallowed(.1 * t, t)] for t in (.5, 1., 2.)]; print('bridges half, once, twice as strong (speed of the cone half, once, twice):', ['%.4f %%' % (100 * s) for _, s in R['speed']])
    N = 1800; k = (np.arange(N) + .5) * 2 * pi / N; total = bridge = 0.
    for i in range(0, N, 200):
        k1, k2 = np.meshgrid(k[i:i + 200], k, indexing='ij'); e1, e2 = np.exp(1j * k1), np.exp(1j * k2); z = 1 + e1 + e2; e = np.abs(z); pull = [np.imag(np.conj(z / e) * d) for d in (1j * (A1[0] * e1 + A2[0] * e2), 1j * (A1[1] * e1 + A2[1] * e2) - 1j * z)]
        total += 2 * pi * ((pull[0]**2 + pull[1]**2) / 2 / (2 * e)).sum() / (HOUSE * N * N); bridge += 2 * e.sum() / (HOUSE * N * N)
    R['sum'] = [float(total), float(pi / 2 * .5 * bridge)]; print('sigma added over all colours: %.4f, sum rule %.4f' % tuple(R['sum']))
    R['layers'] = [[n, (1 + pi * ALPHA / 2)**(-2 * n)] for n in range(6)]; print('share that passes 1, 2, 3 sheets:', ['%.3f' % v for _, v in R['layers'][1:4]]); json.dump(R, open(sys.argv[1], 'w'))
