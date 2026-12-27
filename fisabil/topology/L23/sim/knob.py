"""knob.py OUT.json : the building opens (step 4 of Lecture 23)

The arrow of the magnet, J, is turned from 0 to 2 in the building of Lecture 18 (three momenta). Formulas:
    touching points on the axis k_x = k_y = 0 where |t1 + t2 exp(i k_z)| = J, that is cos K = (J^2 - t1^2 - t2^2) / (2 t1 t2), for t2 - t1 < J < t2 + t1;
    Hall conductivity of one floor = -(e^2/h) (2 pi - 2 K) / 2 pi  (Burkov and Balents 2011): 0 below, -(e^2/h) above.
points : places of the points from the census (flux and handedness), which knows nothing of the formula.
hall   : the curvature of the filled bands added up over the whole map (Kubo's formula of Lecture 13), without asking where the bands touch.
gap    : smallest distance of the filled and the empty levels over the map."""
import json, sys, time
import numpy as np
from multiprocessing import Pool
from model import *
from taps import census, wrap

pi = np.pi; T1, T2 = P['t1'], P['t2']


def place(J):
    c = (J * J - T1 ** 2 - T2 ** 2) / 2 / T1 / T2; return float(np.arccos(c)) if abs(c) < 1 else None


def hall_formula(J): K = place(J); return 0. if J <= T2 - T1 else -1. if K is None else -(1 - K / pi)


def hall(h, occ=2, N=40):
    """curvature F_z added over the map, divided by 2 pi: conductivity of one floor in units of e^2/h. The grid in k_x, k_y is squeezed towards the axis, where the curvature is high"""
    x, w = np.polynomial.legendre.leggauss(N); s = 3.; k = pi * np.sinh(s * x) / np.sinh(s); dk = pi * s * np.cosh(s * x) / np.sinh(s) * w; z = (np.arange(3 * N) + .5) * 2 * pi / 3 / N; tot = 0.
    for q in z:
        G = np.stack(np.meshgrid(k, k, [q], indexing='ij'), -1)[:, :, 0]; E, u = np.linalg.eigh(bloch(h, G)); D = [u.conj().swapaxes(-1, -2) @ slope(h, G, a) @ u for a in (0, 1)]
        g = 1 / (E[..., :occ, None] - E[..., None, occ:]) ** 2; F = -2 * np.imag(D[0][..., :occ, occ:] * D[1][..., occ:, :occ].swapaxes(-1, -2) * g).sum((-1, -2)); tot += (F * dk[:, None] * dk).sum()
    return float(tot / 3 / N / 2 / pi)


def one(J):
    h = building(J); Q, bad = census(h, 2, 36); g = np.linspace(-1, 1, 21) * .8; Z = np.linspace(0, 2 * pi, 121); G = np.stack(np.meshgrid(g, g, Z, indexing='ij'), -1).reshape(-1, 3)
    return dict(J=J, K=place(J), points=[[*np.round(wrap(p[:2]), 5).tolist(), round(float(p[2]), 5), b] for p, b in Q], hall=hall(h), formula=hall_formula(J), gap=round(float(direct(h, G, 2).min()), 4))


if __name__ == '__main__':
    out = sys.argv[1]; t = time.time(); A = [.2, .4, .47, .53, .6, .7, .8, .9, 1., 1.1, 1.2, 1.3, 1.4, 1.47, 1.53, 1.6, 1.8, 2.]
    with Pool(4) as p: R = p.map(one, A, chunksize=1)
    for r in R: print('J %.2f points %s formula K %s | Hall %.4f formula %.4f | gap %.3f' % (r['J'], [(round(q[2], 4), q[3]) for q in r['points']], None if r['K'] is None else (round(r['K'], 4), round(2 * pi - r['K'], 4)), r['hall'], r['formula'], r['gap']))
    print('largest difference of the Hall conductivity %.4f' % max(abs(r['hall'] - r['formula']) for r in R), round(time.time() - t, 1), 's'); json.dump(dict(rows=R, t1=T1, t2=T2), open(out, 'w'))
