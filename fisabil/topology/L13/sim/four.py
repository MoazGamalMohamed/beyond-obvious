"""four.py OUT.json : one crystal, one knob, four ways to the same whole number.

The crystal of push.py. For many settings delta of the knob:
  push     houses that the electrons climb in one turn of the wheel, from Schroedinger's equation in time (push.py)
  sum      the formula of Thouless, Kohmoto, Nightingale and den Nijs: sum over all seats of the lower band of the two matrix elements with the empty level over the gap squared
  tiles    twelve by twelve tiles on the map of momenta, phases of overlaps only (Lecture 7)
  lanes    a strip of 24 houses with two edges: electrons that run to the right along the upper edge minus those that run to the left (Lecture 9), at the middle of the gap
"""
import json, os, sys
import numpy as np
from multiprocessing import Pool
from push import S0, SO, T, TAU, drive, dup, dvec, gap, lower


def tknn(D, n=160):
    k = (np.arange(n) + .5) * TAU / n; X, Y = np.meshgrid(k, k, indexing='ij'); d = dvec(X, Y, D); m, p = lower(d), lower(-d); mat = lambda a: np.einsum('...i,ijk->...jk', a, S0)
    Hx = mat(np.stack([-2 * SO * np.cos(X), 0 * X, -2 * T * np.sin(X)], -1)); Hy = mat(dup(X, Y)); br = lambda a, H, b: np.einsum('...i,...ij,...j->...', a.conj(), H, b); g = 2 * np.linalg.norm(d, axis=-1)
    F = 1j * (br(m, Hx, p) * br(p, Hy, m) - br(m, Hy, p) * br(p, Hx, m)) / g**2; return float(F.real.sum() * (TAU / n)**2 / TAU)


def tiles(D, n=12):
    k = np.arange(n) * TAU / n; X, Y = np.meshgrid(k, k, indexing='ij'); u = lower(dvec(X, Y, D)); L = lambda a, b: (a.conj() * b).sum(-1); r = lambda a, s: np.roll(a, -1, s)
    w = L(u, r(u, 0)) * L(r(u, 0), r(r(u, 0), 1)) * L(r(r(u, 0), 1), r(u, 1)) * L(r(u, 1), u); return float(-np.angle(w).sum() / TAU)


def strip(D, kx, n=24):
    A = T * S0[2] - 1j * SO * S0[1]; h = (D / 2 + 2 * T * np.cos(kx)) * S0[2] - 2 * SO * np.sin(kx) * S0[0]; H = np.kron(np.eye(n), h) + np.kron(np.eye(n, k=1), A) + np.kron(np.eye(n, k=-1), A.conj().T); return np.linalg.eigh(H)


def lanes(D, n=24, m=240):
    """net number of states at the upper edge that cross the middle of the gap with a speed to the right"""
    y = np.repeat(np.arange(n), 2); net = 0; old = None
    for kx in np.arange(m + 1) * TAU / m + .003:
        e, v = strip(D, kx, n); top = (np.abs(v)**2 * (y > n * .75)[:, None]).sum(0); i = np.where((np.abs(e) < .45 * gap(D)) & (top > .6))[0]; now = (e[i[0]] if len(i) else None)
        if old is not None and now is not None and old * now < 0: net += int(np.sign(now - old))
        old = now
    return net


def one(D):
    out = dict(D=D, sum=tknn(D), tiles=tiles(D)); g = gap(D)
    if g > .9: F = min(.2, .08 * g); Q, H, *_ = drive(D, F, 2.5, n=24, dt=.02); a, b = np.interp([1.5, 2.5], Q, H); out['push'] = float(b - a); out['lanes'] = lanes(D)
    return out


if __name__ == '__main__':
    import time; t0 = time.time(); K = [round(-11.5 + .5 * i, 2) for i in range(47)]; K = [k for k in K if abs(k) > .2 and abs(abs(k) - 8) > .2]
    with Pool(int(os.environ.get('JOBS', 4))) as P: R = P.map(one, K, chunksize=1)
    for r in R: print('knob %6.2f  sum %8.4f  tiles %7.4f  push %s  lanes %s' % (r['D'], r['sum'], r['tiles'], '%8.4f' % r['push'] if 'push' in r else '   -', r.get('lanes', '-')))
    json.dump(R, open(sys.argv[1], 'w')); print('%.0f s' % (time.time() - t0))
