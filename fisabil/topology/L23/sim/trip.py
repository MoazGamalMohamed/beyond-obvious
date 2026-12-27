"""trip.py OUT.json : the loop through the crystal (end of step 3 of Lecture 23)

A plate of the building (J = 1), walls y = 0 and y = W - 1, in a magnetic field B along +y. Gauge: only A_z(x) = -B x, so the momentum along z becomes
    k_z(x) = k_z0 - 2 pi phi x,   phi = B a c / (h/e) = flux through one tile of the x-z plane, in flux quanta,
and the ring of k_z is laid out along x: with phi = 1/L every place x of the ring of L cells has its own k_z.
film   : a packet at the energy of the points starts on the front wall, in the middle of the line. It is moved by exp(-i H t) alone (series of Chebyshev); nothing about points or lines is put in.
levels : the levels of the same plate near the energy of the points (Lanczos). Formula (Potter, Kimchi and Vishwanath 2014), for equal speeds v on the wall and inside:
             distance of the levels = pi hbar v / (W + Q l^2),   Q = 2 pi - 2 K = length of the line, l^2 = 1 / (2 pi phi),
         and the time of one round is 2 (W + Q l^2) / v. The formula walks round four sharp corners; the electron cuts them, about one magnetic length l at each,
         so the way read off the levels, pi hbar v / distance, is shorter than W + Q l^2 by up to 2 l. It must grow by one cell for every cell of thickness: that is the test
         that the electron goes through the crystal."""
import json, sys, time
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as sl
from multiprocessing import Pool
from scipy.special import jv
from model import *

pi = np.pi; K = float(np.arccos(-.25)); Q = 2 * pi - 2 * K; V = P['s']


def plate(h, L, W, kz0=0.):
    """sparse H of the plate, L cells round a ring along x, W cells between the walls, flux 1/L through every tile. A bridge that climbs feels k_z in the middle of its way"""
    n = next(iter(h.values())).shape[0]; H = sp.csr_matrix((L * W * n, L * W * n), dtype=complex); X, Y = np.meshgrid(np.arange(L), np.arange(W), indexing='ij')
    for (dx, dy, dz), m in h.items():
        ok = (Y + dy >= 0) & (Y + dy < W); x, y = X[ok], Y[ok]; f = np.exp(-1j * dz * (kz0 - 2 * pi / L * (x + dx / 2)))
        H = H + sp.kron(sp.csr_matrix((f, (((x + dx) % L) * W + y + dy, x * W + y)), shape=(L * W, L * W)), sp.csr_matrix(m), format='csr')
    return H


def series(H, psi, coeff, R):
    """sum over n of coeff[n] T_n(H / R) psi"""
    a, b = psi, H @ psi / R; out = coeff[0] * a + coeff[1] * b
    for c in coeff[2:]: a, b = b, 2 / R * (H @ b) - a; out = out + c * b
    return out


def narrow(H, psi, E, d, R, n=600):
    """keeps the part of the packet with energies near E: exp(-(H - E)^2 / 2 d^2)"""
    t = np.cos(pi * (np.arange(2 * n) + .5) / (2 * n)); f = np.exp(-(R * t - E) ** 2 / 2 / d ** 2); c = np.array([(2 if k else 1) * np.mean(f * np.cos(k * np.arccos(t))) for k in range(n)]); psi = series(H, psi, c, R); return psi / np.linalg.norm(psi)


def spacing(a):
    L, W = a; H = plate(building(1.), L, W); lu = sl.splu(sp.csc_matrix(H - 1e-4 * sp.identity(H.shape[0])), permc_spec='COLAMD')
    E = np.sort(sl.eigsh(H, k=8, sigma=1e-4, OPinv=sl.LinearOperator(H.shape, matvec=lu.solve, dtype=complex), return_eigenvectors=False)); return L, W, E.tolist()


if __name__ == '__main__':
    out = sys.argv[1]; t0 = time.time(); L, W = 140, 24; H = plate(building(1.), L, W); R = 1.02 * float(abs(H).sum(0).max()); res = dict(L=L, W=W, K=K, Q=Q, v=V); print('H hermitian', abs(H - H.getH()).max(), 'amplitudes', H.shape[0])
    x = np.arange(L); s = 9.; x0 = L / 2; g = np.exp(-((x - x0) / 2 / s) ** 2); u = np.linalg.eigh(strip({(d[1], d[0]): m for d, m in sheet(building(1.), 2, pi).items()}, 1e-3, 24)); i = np.argsort(abs(u[0]))[:2]; j = max(i, key=lambda q: (abs(u[1][:4, q]) ** 2).sum())
    psi = np.kron(g, u[1][:, j]).astype(complex); psi = narrow(H, psi / np.linalg.norm(psi), 0., .03, R); T = 2 * (W + Q * L / 2 / pi) / V; dt = T / 96; c = np.array([(2 if k else 1) * (-1j) ** k * jv(k, R * dt) for k in range(int(R * dt) + 40)]); F = []; mid = []
    for k in range(97 + 24):
        r = (abs(psi) ** 2).reshape(L, W, 4).sum(-1); F.append(r); a = np.exp(2j * pi * x / L); mid.append([round(float(np.angle((r.sum(1) * a).sum()) * L / 2 / pi % L), 2), round(float((r.sum(0) * np.arange(W)).sum()), 2), round(float(r[:, :4].sum()), 3), round(float(r[:, -4:].sum()), 3)]); psi = series(H, psi, c, R)
    F = np.array(F); back = [float(np.sqrt(F[0] * f).sum()) for f in F]; best = int(np.argmax(back[60:]) + 60); print('one round by the formula', round(T, 1), 'in hbar / t2; the packet is home again after', round(best * dt, 1), 'overlap of the clouds', round(back[best], 3), 'norm', round(float(F[-1].sum()), 6))
    print('x, y, share at the front wall, share at the back wall:', mid[::8]); res['film'] = dict(dt=dt, T=T, home=best * dt, back=np.round(back, 4).tolist(), mid=mid, F=np.round(F / F.max(), 5).tolist(), k=[round(float((-2 * pi / L * q) % (2 * pi)), 4) for q in x])
    with Pool(4) as p: S = p.map(spacing, [(l, w) for l in (60, 90, 120) for w in (12, 20, 28, 40, 60)], chunksize=1)
    res['levels'] = []
    for l, w, E in S: lb = np.sqrt(l / 2 / pi); way = pi * V / np.mean(np.diff(E)[2:5]); f = w + Q * lb ** 2; res['levels'].append(dict(L=l, W=w, l=lb, E=np.round(E, 6).tolist(), way=way, formula=f)); print('flux 1/%d, W %d: way read off the levels %.1f, W + Q l^2 = %.1f, cut off %.2f l' % (l, w, way, f, (f - way) / lb))
    for l in (60, 90, 120): r = [x for x in res['levels'] if x['L'] == l and x['W'] > 12]; print('  flux 1/%d: the way grows by %.3f cells for every cell of thickness' % (l, np.polyfit([x['W'] for x in r], [x['way'] for x in r], 1)[0]))
    print(round(time.time() - t0, 1), 's'); json.dump(res, open(out, 'w'))
