"""A microwave pulse on a transmon and on an LC circuit: the Schroedinger equation with the full oscillating voltage (no rotating-wave approximation, no two-level approximation).
H(t) = H_levels + A s(t) cos(2 pi f t) X, X = charge operator of the circuit, 7 levels.  python drive.py out.json"""
import json, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from levels import transmon
EC, EJ, K = .25, 12.5, 7

def circuit(kind):
    if kind == 'lc':                                      # 40 levels: the state climbs high
        a = np.diag(np.sqrt(np.arange(1, 40)), 1); return np.arange(40) * F01, a + a.T
    E, V, n = transmon(EJ, EC, k=K, vec=True); X = V.T @ (n[:, None] * V); return E - E[0], X / abs(X[0, 1])
F01 = (lambda E: E[1] - E[0])(transmon(EJ, EC))

def evolve(E, X, env, f, T, dt=.004, psi=None, keep=0):
    """env(t): size of the drive in GHz, so that a resonant two-level system turns env(t) times a second (times 1e9)"""
    steps = int(round(T / dt)); half = np.exp(-1j * np.pi * E * dt); w, V = np.linalg.eigh(X); psi = np.eye(len(E), dtype=complex)[0] if psi is None else psi.astype(complex); out = []
    for s in range(steps):
        t = (s + .5) * dt
        if keep and s % keep == 0: out.append([s * dt] + list(abs(psi) ** 2))
        psi = half * psi; psi = V @ (np.exp(-2j * np.pi * dt * env(t) * np.cos(2 * np.pi * f * t) * w) * (V.T @ psi)); psi = half * psi
    return psi, out

def gauss(T, area):
    """a Gaussian of total length T, width T/4, that starts and ends at zero; area = number of turns"""
    s = T / 4; g = lambda t: np.exp(-(t - T / 2) ** 2 / 2 / s ** 2) - np.exp(-T ** 2 / 8 / s ** 2); x = np.linspace(0, T, 4001); n = np.trapezoid(g(x), x); return lambda t: area * g(t) / n

def best(E, X, T):
    """the area and the frequency that give the largest P1, found by trying (start: half a turn, f01)"""
    from scipy.optimize import minimize
    go = lambda v, dt=.01: evolve(E, X, gauss(T, v[0]), F01 + v[1] / T, T, dt=dt)[0]
    r = minimize(lambda v: 1 - abs(go(v)[1]) ** 2, [.5, 0], method='Nelder-Mead', options=dict(xatol=2e-4, fatol=1e-7, maxfev=70, initial_simplex=[[.5, 0], [.52, 0], [.5, -.03]])); return r.x, abs(go(r.x, .005)) ** 2

if __name__ == '__main__':
    R = {'f01': F01}; E, X = circuit('t'); L, XL = circuit('lc')
    R['X12'] = abs(X[1, 2])
    env = lambda t: .02
    R['rabi'] = evolve(E, X, env, F01, 100, keep=125)[1]; R['ladder'] = evolve(L, XL, env, F01, 60, keep=125)[1]
    R['leak'] = []
    for T in (4, 5, 6, 7, 8, 10, 12, 14, 16, 20, 25, 30, 40):
        a, p = best(E, X, T); R['leak'].append([T, *a, p[1], p[2], 1 - p[1]]); print(T, a, p[:3], 1 - p[1])
    # half a turn, a quarter turn: the state after the pulse
    q = evolve(E, X, gauss(20, .25), F01, 20)[0]; R['quarter'] = list(abs(q[:3]) ** 2)
    json.dump(R, open(sys.argv[1], 'w'), default=float); print(R['quarter'], R['X12'], R['ladder'][-1], max(r[2] for r in R['rabi']), max(r[3] for r in R['rabi']))
