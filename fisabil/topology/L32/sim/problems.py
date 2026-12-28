"""problems.py OUT.json : the answers of the problems of the notes, each found a second time by a computation that does not use the formula of the notes."""
import json
import os
import sys
os.environ.setdefault('OMP_NUM_THREADS', '1')
import numpy as np
from scipy.integrate import quad
from scipy.special import spence
R = {}

# 1: the Kelvin wave of the Pacific
c, beta = 2.4, 2 * 7.292e-5 / 6.371e6; Le = (c / beta) ** .5; y = np.linspace(0, 1.5e6, 200001); h = np.exp(-np.cumsum(beta * y / c) * (y[1] - y[0])); R['pacific'] = dict(Le_km=Le / 1e3, half_km=float(y[np.argmin(abs(h - .5))] / 1e3), days=1e7 / c / 86400, unit_days=1 / (c * beta) ** .5 / 86400)

# 2, 3, 4: waves near the equator for a given f(y): count of branches through the gap, the Yanai branch at k = 0, slope of the first Rossby branch
def levels(f, k, L=8., n=110):
    y = np.linspace(-L, L, n); d = y[1] - y[0]; m = (y[1:] + y[:-1]) / 2; F = f(m); i = np.arange(n - 1); H = np.zeros((3 * n - 1,) * 2); H[np.arange(n), n + np.arange(n)] = k
    for s, q in ((0, -1), (1, 1)): H[2 * n + i, i + s] = -F / 2; H[2 * n + i, n + i + s] = -q / d
    e, w = np.linalg.eigh(H + H.T); p = w[:n] ** 2 + w[n:2 * n] ** 2; return e, p[abs(y) < L / 2].sum(0) + (w[2 * n:][abs(m) < L / 2] ** 2).sum(0)
def count(f, mid=.8):
    E = [levels(f, k) for k in np.linspace(-4, 4, 61)]; up = down = 0
    for (a, na), (b, nb) in zip(E[:-1], E[1:]): here = na + nb > 1; up += int(((a < mid) & (b >= mid) & here).sum()); down += int(((a >= mid) & (b < mid) & here).sum())
    return up, down
R['profiles'] = {'y': count(lambda y: y), '-y': count(lambda y: -y), '|y|': count(abs)}
e, p = levels(lambda y: y, 0.); R['yanai'] = dict(frequency=float(min(e[(p > .8) & (e > .3)])), days=2 * np.pi / (c * beta) ** .5 / 86400)
s = []
for k in (.05, .1): e, p = levels(lambda y: y, -k); r = e[(p > .8) & (e > 1e-3) & (e < .3)]; s.append(float(max(r) / k))
R['rossby'] = dict(speed_over_c=s)

# 5: a spin of size s that follows a direction once round a cone: phase against the solid angle
def spin(s): m = np.arange(s, -s - 1, -1); up = np.diag(np.sqrt(s * (s + 1) - m[1:] * (m[1:] + 1)), 1); return (up + up.T) / 2, (up - up.T) / 2j, np.diag(m)
def monopole(s, j, n=36):
    S = spin(s); th = np.linspace(1e-3, np.pi - 1e-3, n + 1); ph = np.linspace(0, 2 * np.pi, 2 * n + 1)[:-1]; V = np.array([[np.linalg.eigh(np.sin(t) * np.cos(q) * S[0] + np.sin(t) * np.sin(q) * S[1] + np.cos(t) * S[2])[1][:, j] for q in ph] for t in th]); o = lambda a, b: (a.conj() * b).sum(-1); W = np.roll(V, -1, 1)
    return float(-np.angle(o(V[:-1], V[1:]) * o(V[1:], W[1:]) * o(W[1:], W[:-1]) * o(W[:-1], V[:-1])).sum() / 2 / np.pi)
R['spin'] = {str(s): [round(monopole(s, j), 4) for j in range(int(2 * s + 1))] for s in (.5, 1, 1.5)}

# 6: gap of the magnon sheet at the corner of the zone; 7: thermal Hall conductivity when the magnet is hot (formal limit of the linear theory)
D = .1; a1, a2 = np.array([3 ** .5, 0]), np.array([3 ** .5 / 2, 1.5]); second = (a1, a2 - a1, -a2); first = (np.array([0, 1.]), np.array([3 ** .5 / 2, -.5]), np.array([-3 ** .5 / 2, -.5]))
def H(K): g = -sum(np.exp(1j * (K @ d)) for d in first); m = 2 * D * sum(np.sin(K @ b) for b in second); M = np.zeros(K.shape[:-1] + (2, 2), complex); M[..., 0, 0], M[..., 1, 1], M[..., 0, 1], M[..., 1, 0] = 3.05 + m, 3.05 - m, g, g.conj(); return M
G = 2 * np.pi * np.linalg.inv(np.array([a1, a2])).T; n = 180; s = np.arange(n + 1) / n; K = s[:, None, None] * G[0] + s[None, :, None] * G[1]; e, v = np.linalg.eigh(H(K)); R['gap'] = dict(computed=float((e[..., 1] - e[..., 0]).min()), formula=6 * 3 ** .5 * D)
ov = lambda x, y: np.einsum('ijkn,ijkn->ijn', x.conj(), y); F = -np.angle(ov(v[:-1, :-1], v[1:, :-1]) * ov(v[1:, :-1], v[1:, 1:]) * ov(v[1:, 1:], v[:-1, 1:]) * ov(v[:-1, 1:], v[:-1, :-1])); E = (e[1:, 1:] + e[:-1, :-1] + e[1:, :-1] + e[:-1, 1:]) / 4
c2n = lambda q: quad(lambda t: np.log1p(1 / t) ** 2, 0, q, limit=200)[0]; c2f = lambda q: (1 + q) * np.log((1 + q) / q) ** 2 - np.log(q) ** 2 - 2 * spence(1 + q); R['c2'] = [[q, c2n(q), float(c2f(q))] for q in (.01, .1, 1., 10., 1000.)]
kap = lambda T: float(-T * (c2f(1 / np.expm1(E / T)) * F).sum() / (2 * np.pi) ** 2); R['hot'] = dict(T=[5, 20, 80], kappa=[kap(T) for T in (5., 20., 80.)], limit=float((E * F).sum() / (2 * np.pi) ** 2))
# electrons: the same integral with the Fermi function
R['wiedemann'] = quad(lambda x: x * x / (4 * np.cosh(x / 2) ** 2), -60, 60)[0]

# 8: altermagnet: rotation of the crystal by a quarter turn exchanges the two branches
def two(kx, ky, J0=1., J1=.45, J2=.05): A = 4 * J0 + 2 * J1 * (1 - np.cos(kx)) + 2 * J2 * (1 - np.cos(ky)); B = 4 * J0 + 2 * J2 * (1 - np.cos(kx)) + 2 * J1 * (1 - np.cos(ky)); g = 4 * J0 * np.cos(kx / 2) * np.cos(ky / 2); w = np.linalg.eigvals(np.array([[A, g], [-g, -B]])); return float(max(w.real)), float(-min(w.real))
R['split'] = dict(x=two(2., 0.), y=two(0., 2.), corner=two(np.pi, 0.))

# 9: loop with hopping to the first and to the second neighbour on the right: windings and states at the right wall
t1, t2 = .5, 1.; k = np.linspace(0, 2 * np.pi, 4001); loop = t1 * np.exp(-1j * k) + t2 * np.exp(-2j * k); m = 120; T = t1 * np.eye(m, k=-1) + t2 * np.eye(m, k=-2); R['second'] = {}
for E0 in (0., 1.2, 1.7): u, sv, vh = np.linalg.svd(T - E0 * np.eye(m)); R['second'][str(E0)] = [int(round(np.unwrap(np.angle(loop - E0))[[0, -1]] @ [-1, 1] / 2 / np.pi)), int((sv < 1e-6).sum())]
# 10: contacts whose arms carry a times the conductance of the edge
R['arms'] = {str(a): float(np.linalg.solve((1 + a) * np.eye(8) - np.diag(np.ones(7), -1), np.eye(8)[0])[4] / np.linalg.solve((1 + a) * np.eye(8) - np.diag(np.ones(7), -1), np.eye(8)[0])[3]) for a in (.5, 1., 2.)}
# 11: exceptional point: size of the splitting for a small change
R['ep'] = [[d, float(abs(np.linalg.eigvals(np.array([[1j + d / 2, 1], [1, -1j - d / 2]]))).max() * 2)] for d in (1e-2, 1e-4, 1e-6)]
json.dump(R, open(sys.argv[1], 'w'), indent=1); [print(k, v) for k, v in R.items()]
