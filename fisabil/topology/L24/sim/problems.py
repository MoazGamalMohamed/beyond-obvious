"""problems.py OUT.json : the theorems and the problems of the notes of Lecture 24, checked by programs that do not use them

matrix  a Weyl point with any velocity matrix V in a field: a matrix of ladder operators is diagonalized. Formula: E_0 = - (det V / |V_x x V_y|) q_z, E_N = +- sqrt(E_0^2 + 2 N |V_x x V_y| / l^2)
double  a point with chi = 2, H = [[k_z, A (q_x - i q_y)^2], [A (q_x + i q_y)^2, -k_z]]: how many levels run in one direction only? Formula: |chi| = 2
count   filled levels per cell of two slices of the crystal of ladder.py for many fluxes phi = 1/q. Formula of Streda: n = 2 + C phi with C = 0 (k_z = 0) and C = -1 (k_z = pi)
jump    an electron of the level -N is pushed through k_z = 0: Schroedinger's equation. Formula of Landau and Zener for the share that jumps to +N: exp(- 2 pi N v B / E)
rest    the current of level zero of the crystal without a push, for many surfaces and temperatures. Formula: 0 (Bloch)
angle   resistance and planar Hall effect: the tensor sigma_0 + sigma_chi b b (b = direction of B) is inverted. Formulas: rho_xx = rho_t - D cos^2(theta), rho_yx = - D sin(theta) cos(theta), D = rho_t - rho_l
lanes   two one-way lanes with random changes of the lane: walkers drawn by lot. Formula for the share that arrives: 1 / (1 + L / l_b)
heat    the same two lanes between a hot and a cold end, energy by energy: heat that arrives for every degree over T times the charge that arrives for every volt, in (k_B / e)^2. Formula of Wiedemann and Franz: pi^2 / 3
moment  Boltzmann's equation of balance.py for weak fields: extra conductivity / Son-Spivak = 1 - c tau / tau_chi. Formula: c = 11/15 with the energy of the turning electron, 7/15 without it
thin    a thin plate: no current through its thickness. Drude's tensor is inverted for one kind of carriers and for equal numbers of electrons and holes. Formulas: sigma_perp = sigma_0, and sigma_0 / (1 + (omega_c tau)^2)
pion    width and life of the neutral pion from the coefficient of the anomaly
sizes   numbers for v = 5e5 m/s"""
import json, sys
import numpy as np
from model import *
from balance import sigma

pi = np.pi; R = {}; rng = np.random.default_rng(24)


# ---- a point with any velocity matrix ----
def ladder(n): a = np.diag(np.sqrt(np.arange(1, n)), 1).astype(complex); return (a + a.T) / 2 ** .5, 1j * (a - a.T) / 2 ** .5                                      # q_x, q_y with [q_x, q_y] = -i (field along +z, charge -e, l = 1)


def point(V, qz, n=260):
    """levels of sum_i q_i V_i.sigma that do not feel the end of the list of ladder states"""
    X, Y = ladder(n); S = [sx, sy, sz]; H = sum(np.kron(X, V[0, j] * S[j]) + np.kron(Y, V[1, j] * S[j]) + qz * V[2, j] * np.kron(np.eye(n), S[j]) for j in range(3)); E, u = np.linalg.eigh(H); w = (abs(u.reshape(n, 2, -1)) ** 2).sum(1); return E[w[:n // 2].sum(0) > .999]


rows = []; bad = 0.; same = 0
while len(rows) < 60:
    V = rng.normal(size=(3, 3)); c = np.cross(V[0], V[1]); A = np.linalg.norm(c); g = V[:2] @ V[:2].T; det = float(np.linalg.det(V))
    if np.linalg.cond(g) > 12 or A < .3 or abs(det) < .1: continue
    q = .4; e0 = -det / A * q; E = point(V, q); F = np.r_[e0, [s * np.sqrt(e0 ** 2 + 2 * N * A) for N in (1, 2, 3) for s in (1, -1)]]; d = max(min(abs(E - f)) for f in F); lone = E[abs(E) < np.sqrt(e0 ** 2 + 2 * A) - 1e-6]
    bad = max(bad, d); same += len(lone) == 1 and np.sign(lone[0]) == -np.sign(det); rows.append([det, e0, float(lone[0]) if len(lone) else None])
R['matrix'] = dict(points=len(rows), largest_error=float(bad), one_level_with_the_right_direction=int(same), rows=rows[:40])
# ---- chi = 2 ----
n = 200; a = np.diag(np.sqrt(np.arange(1, n)), 1).astype(complex); q = 2 ** .5 * a; T = []
for kz in np.linspace(-2, 2, 9):
    M = np.block([[kz * np.eye(n), .5 * q @ q], [.5 * (q @ q).conj().T, -kz * np.eye(n)]]); E, u = np.linalg.eigh(M); w = (abs(u.reshape(2, n, -1)) ** 2).sum(0); T.append([float(kz), sorted(float(e) for e in E[w[:n // 2].sum(0) > .999] if abs(e) < abs(kz) + 1e-6)])
R['double'] = dict(rows=T, levels=[sum(abs(e + k) < 1e-9 for e in L) for k, L in T], others=[sum(abs(e - k) < 1e-9 for e in L) for k, L in T if abs(k) > .1])


# ---- the filled levels of two slices ----
rows = []
for q in (8, 10, 12, 16, 20, 24, 32): E = np.linalg.eigvalsh(in_field(building(1.), q, np.array([[0, 0, 0], [0, 0, pi]], float))); rows.append([1 / q, *[float((e < 0).sum() / q) for e in E], 2., 2 - 1 / q])
R['count'] = rows


# ---- the jump ----
def jump(N, F, L=60., dt=2e-3):
    """share of the electrons of level -N that are found on +N after the push F = e E l^2 / (hbar v) = E / (v B)"""
    d = np.sqrt(2 * N); t = np.arange(-L / F, L / F, dt); k = F * (t + dt / 2); w = np.sqrt(k * k + d * d); c, s = np.cos(w * dt), np.sin(w * dt); e = np.array([-d, w[0] + k[0]]); psi = (e / np.linalg.norm(e)).astype(complex)                 # state of -N: (k, d; d, -k) psi = - w psi
    for i in range(len(t)): x, y = psi; psi = np.array([c[i] * x - 1j * s[i] * (k[i] * x + d * y) / w[i], c[i] * y - 1j * s[i] * (d * x - k[i] * y) / w[i]])
    up = np.array([w[-1] + k[-1], d]); up /= np.linalg.norm(up); return float(abs(up @ psi) ** 2)


R['jump'] = [[N, F, jump(N, F), float(np.exp(-2 * pi * N / F))] for N, F in ((1, 1.5), (1, 2.5), (1, 4.), (1, 8.), (2, 4.), (2, 8.))]
# ---- no current at rest ----
J, t1, t2 = 1., P['t1'], P['t2']; k = (np.arange(200001) + .5) * 2 * pi / 200001; E0 = J - abs(t1 + t2 * np.exp(1j * k)); v = t1 * t2 * np.sin(k) / abs(t1 + t2 * np.exp(1j * k))
R['rest'] = [[mu, T, float((v / (np.exp(np.clip((E0 - mu) / T, -300, 300)) + 1)).mean()), float((abs(v) / (np.exp(np.clip((E0 - mu) / T, -300, 300)) + 1)).mean())] for mu in (-.3, 0., .4) for T in (.01, .1)]
# ---- the angle ----
rows = []
for th in np.radians(np.arange(0, 181, 15)):
    s0_, sc = 1., .8; b = np.array([np.cos(th), np.sin(th)]); rho = np.linalg.inv(s0_ * np.eye(2) + sc * np.outer(b, b)); rt, rl = 1 / s0_, 1 / (s0_ + sc); D = rt - rl; rows.append([float(np.degrees(th)), float(rho[0, 0]), float(rt - D * np.cos(th) ** 2), float(rho[1, 0]), float(-D * np.sin(th) * np.cos(th))])
R['angle'] = rows
# ---- two lanes ----
rows = []
for ratio in (.5, 1., 2., 5.):
    n = 200000; L = 1.; lb = L / ratio; x = np.zeros(n); d = np.ones(n); live = np.ones(n, bool); got = 0
    while live.any():
        i = np.flatnonzero(live); x[i] += d[i] * rng.exponential(lb, len(i)); out = i[x[i] >= L]; back = i[x[i] <= 0]; got += len(out); live[out] = False; live[back] = False; d[i] *= -1
    rows.append([ratio, got / n, 1 / (1 + ratio)])
R['lanes'] = rows


# ---- heat in the same two lanes ----
def heat(L, lb=1., n=2000, d=.02):
    """one lane runs to the right, one to the left, and a walker changes the lane once in the length lb; occupations at every place from the equations of the two lanes, energy in units of k_B T"""
    h = L / n; a = np.zeros(n + 1); b = np.zeros(n + 1); M = np.eye(2); S = np.linalg.inv(np.eye(2) + .5 * h / lb * np.array([[1, -1], [1, -1.]])) @ (np.eye(2) - .5 * h / lb * np.array([[1, -1], [1, -1.]]))
    for _ in range(n): M = S @ M                                                                                                                              # (a, b) at the right end = M (a, b) at the left end
    arrive = M[0, 0] - M[0, 1] * M[1, 0] / M[1, 1]                                                                                                            # left end feeds 1, right end feeds 0
    E = np.linspace(-40, 40, 160001); f = lambda T, m: 1 / (np.exp((E - m) / T) + 1); I = np.trapezoid(arrive * (f(1, d) - f(1, -d)), E) / (2 * d); J = np.trapezoid(E * arrive * (f(1 + d, 0) - f(1 - d, 0)), E) / (2 * d); return float(arrive), float(J / I)


R['heat'] = [dict(L=L, arrive=heat(L)[0], formula=1 / (1 + L), ratio=heat(L)[1]) for L in (.5, 2., 8.)] + [dict(wiedemann_franz=pi ** 2 / 3)]


# ---- the energy of the turning electron ----
def loss(moment):
    B, tau, out = 1e-3, 1., []
    for tv in (20., 50., 100.): s = [sigma(1., b, tau, tv, moment) for b in (0., B)]; out.append([tv, (s[1] - s[0]) / (B ** 2 / (4 * pi ** 2)) / tv, ])
    return [[tv, r, (1 - r) * tv / tau] for tv, r in out]


R['moment'] = dict(formula_with=11 / 15, formula_without=7 / 15, with_it=loss(True), without_it=loss(False))
# ---- the thin plate: field along x ----
rows = []
for x in (0., 1., 3., 10.):
    T, Hh = 1 / (1 + x * x), x / (1 + x * x); one = np.array([[1, 0, 0], [0, T, -Hh], [0, Hh, T]]); both = np.diag([1., T, T]); f = lambda s: 1 / np.linalg.inv(s[1:, 1:])[0, 0]                              # j_z = 0: sigma_y = 1 / rho_yy
    rows.append([x, float(f(one)), 1., float(f(both)), float(T)])
R['thin'] = rows
# ---- the pion ----
al, m, f, hb = 1 / 137.035999, 134.9768, 92.28, 6.582119569e-22; G = al ** 2 * m ** 3 / (64 * pi ** 3 * f ** 2); R['pion'] = dict(width_eV=float(G * 1e6), life_s=float(hb / G), way_nm=float(hb / G * 299792458 * 1e9), measured_eV=[7.802, .052, .105], with_corrections_eV=8.10)
# ---- sizes ----
e, h = 1.602176634e-19, 6.62607015e-34; hbar = h / 2 / pi; v = 5e5; mu = .03 * e; B = 1.; tau = 1e-13; tc = 5e-12; E1 = np.sqrt(2 * e * hbar * v * v * B); n = (mu / hbar / v) ** 3 / 6 / pi ** 2; sD = e * e * mu ** 2 * tau / (3 * pi ** 2 * hbar ** 3 * v); sX = e ** 4 * v ** 3 * tc * B * B / (4 * pi ** 2 * hbar * mu ** 2)
BQ = (2 ** .5 / 3) ** (2 / 3) * mu ** 2 / (hbar * e * v * v)
R['sizes'] = dict(E1_meV_1T=float(E1 / e * 1e3), kelvin=float(E1 / 1.380649e-23), quantum_limit_T=float(BQ), electrons_per_cm3=float(n * 1e-6), rate_per_mm3_s_1V_m_1T=float(e * e / h / h * 1e-9), moved_share=float(e * e / h / h * tc / n), jump_field_V_m=float(v * B), sigma_ratio_1T=float(sX / sD), formula=float(3 / 16 * tc / tau * (E1 / mu) ** 4), sigma_D=float(sD), leak_way_um=float(v * tc * 1e6))
if __name__ == '__main__':
    json.dump(R, open(sys.argv[1], 'w'), indent=1)
    for key in ('matrix', 'double', 'count', 'jump', 'rest', 'lanes', 'heat', 'moment', 'thin', 'pion', 'sizes'): print(key, {a: b for a, b in R[key].items() if a != 'rows'} if isinstance(R[key], dict) else R[key])
    print('angle, largest error', max(max(abs(r[1] - r[2]), abs(r[3] - r[4])) for r in R['angle']))
