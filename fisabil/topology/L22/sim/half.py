"""half.py : the charge that a magnetic field gathers on one face (step 4 of Lecture 22).
A slab of the crystal, Nz cells thick, endless in the face. Magnets sit only on the outermost cells. The arrow of an electron likes to stand with the arrow of the magnet: energy -J s_z, J = +1 for a magnet that points up, J = -1 for one that points down. Usually the top magnet points up and the bottom magnet down, both out of the slab. The inside keeps time reversal.
A field through the slab: phi flux quanta h/e through every cell of the face. The gauge has the period q for phi = p / q. The bands under the gap are full; the program adds up the electrons in every layer.
Nothing in the program knows the number one half.
 python3 half.py OUT.json"""
import json, sys, time
import numpy as np
from model import *

V = (1.6, 1.6, 1.6)


def slab(h, Nz, J=(0., 0.), p=0, q=1, kx=0., ky=0.):
    """H for a cell of q houses along x, Nz layers (layer 0 = the bottom face), n orbitals. The field points up, A = (0, B x, 0), and the charge of the electron is -e: a step of d2 along y from the column x turns the clock by -2 pi phi x d2."""
    n = 4; H = np.zeros((q, Nz, n, q, Nz, n), complex)
    for (a, b, c), x in h.items():
        for i in range(q):
            j = (i + a) % q; w = (i + a - j) // q; f = np.exp(-1j * (kx * w * q + ky * b) - 2j * np.pi * p / q * (i + a / 2) * b)
            for z in range(max(0, -c), min(Nz, Nz - c)): H[j, z + c, :, i, z, :] += f * x
    for i in range(q): H[i, -1, :, i, -1, :] -= J[0] * kr(sz, s0); H[i, 0, :, i, 0, :] -= J[1] * kr(sz, s0)
    return H.reshape(q * Nz * n, -1)


def fill(h, Nz, J, p, q, extra=0, mesh=2):
    """electrons in every layer, for one cell of the face; extra = electrons added to the big cell; and the gap above the filled states"""
    N = np.zeros(Nz); lo, hi = -9., 9.; m = mesh if q > 1 else 40
    for kx in 2 * np.pi * (np.arange(m) + .5) / m / q:
        for ky in 2 * np.pi * (np.arange(m) + .5) / m / (q if p else 1):
            E, u = np.linalg.eigh(slab(h, Nz, J, p, q, kx, ky)); f = 2 * Nz * q + extra; lo = max(lo, E[f - 1]); hi = min(hi, E[f]); N += (np.abs(u[:, :f]) ** 2).sum(1).reshape(q, Nz, 4).sum((0, 2)) / q
    return N / m ** 2, float(hi - lo)


def line(h, Nz, J, Q, per=0):
    """top half minus its value without a field, for phi = 1/q"""
    N0, g0 = fill(h, Nz, J, 0, 1); out = []
    for q in Q:
        N, g = fill(h, Nz, J, 1, q, extra=per); d = N - N0; out.append(dict(phi=1 / q, top=float(d[Nz // 2:].sum()), floor=float(d[:Nz // 2].sum()), layers=np.round(d, 6).tolist(), gap=g))
    return out, g0


if __name__ == '__main__':
    out = sys.argv[1]; t = time.time(); res = {}; Q = (40, 20, 12, 8, 6)
    for name, m, J, per in (('odd', -2., (1., -1.), 0), ('odd, both magnets up', -2., (1., 1.), -1), ('even', 1.5, (1., -1.), 0)):
        r, g = line(block(m, v=V), 8, J, Q if name == 'odd' else Q[1::2], per); res[name] = dict(gap=g, rows=r); print(name, 'gap without a field', round(g, 3), [(round(x['phi'], 4), 'top per flux quantum', round(x['top'] / x['phi'], 4), 'bottom', round(x['floor'] / x['phi'], 4), 'gap', round(x['gap'], 3)) for x in r], '%.0f s' % (time.time() - t), flush=True)
    res['thick'] = []
    for Nz in (2, 4, 6, 8, 10): r, g = line(block(-2., v=V), Nz, (1., -1.), (12,)); res['thick'].append([Nz, r[0]['top'] * 12, r[0]['gap']]); print('layers', Nz, 'top per flux quantum', round(r[0]['top'] * 12, 5), 'gap', round(r[0]['gap'], 3), '%.0f s' % (time.time() - t), flush=True)
    json.dump(res, open(out, 'w')); print('%.0f s' % (time.time() - t))
