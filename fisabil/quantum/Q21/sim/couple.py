"""Two circuits side by side.
1. transmon + resonator: the frequency of the resonator for every state of the qubit (all levels, exact diagonalisation), and the wave that the resonator sends back
2. two transmons joined by a small capacitor: 11 and 20 exchange, and 11 comes back with a minus sign.  python couple.py out.json"""
import json, sys, os
import numpy as np
from scipy.linalg import eigh
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from levels import transmon

def ops(EJ, EC, k):
    E, V, n = transmon(EJ, EC, k=k, vec=True); X = V.T @ (n[:, None] * V); return E - E[0], X / abs(X[0, 1])

def readout(fr=7.0, g=.12, EJ=12.5, EC=.25, k=6, m=10):
    E, X = ops(EJ, EC, k); a = np.diag(np.sqrt(np.arange(1, m)), 1)
    H = np.kron(np.diag(E), np.eye(m)) + np.kron(np.eye(k), fr * np.diag(np.arange(m))) + g * np.kron(X, a + a.T); w, V = np.linalg.eigh(H)
    lev = lambda q, p: w[np.argmax(abs(V[q * m + p]) ** 2)]; f = [lev(q, 1) - lev(q, 0) for q in (0, 1, 2)]
    # theory: second order in g, every pair of levels: S_j = sum_i g_ij^2 [1/(E_j-E_i+fr) + 1/(E_j-E_i-fr)]
    d = np.subtract.outer(E, E); S = (g * X) ** 2 * (1 / (d + fr) + 1 / (d - fr)); return f, list(fr + S.sum(1)[:3]), E[1] - fr, E[2] - 2 * E[1]

def reflect(f, f0, kap):
    """steady state of a resonator with one line: phase of the wave that comes back, in turns"""
    r = 1 - kap / (kap / 2 - 1j * (f - f0)); return np.angle(-r) / 2 / np.pi

def cz(g=.01, EC=(.25, .25), f2=4.8, k=4, dt=None):
    """the frequency of transmon 1 is moved (by its EJ) until 11 and 20 have the same energy"""
    from scipy.optimize import brentq
    def EJof(f, ec): return brentq(lambda ej: np.diff(transmon(ej, ec)[:2])[0] - f, 5, 60)
    E2, X2 = ops(EJof(f2, EC[1]), EC[1], k)
    def pair(f1):
        E1, X1 = ops(EJof(f1, EC[0]), EC[0], k); H0 = np.add.outer(E1, E2).ravel(); return E1, H0, np.diag(H0) + g * np.kron(X1, X2)
    # resonance: f1 + alpha1 = f2
    f1 = brentq(lambda f: (lambda E: E[2] - E[1] - E2[1])(ops(EJof(f, EC[0]), EC[0], k)[0]), f2 + .1, f2 + .5); E1, H0, H = pair(f1); w, V = np.linalg.eigh(H); i = lambda a, b: a * k + b; out = []
    for t in np.linspace(0, 80, 161):
        U = V @ np.diag(np.exp(-2j * np.pi * w * t)) @ V.T; amp = lambda s: U[s, s] * np.exp(2j * np.pi * H0[s] * t)
        # phase of 11 that is not the sum of the phases of 01 and 10
        ph = np.angle(amp(i(1, 1)) * amp(i(0, 0)) / amp(i(0, 1)) / amp(i(1, 0))) / 2 / np.pi
        out.append([t, abs(U[i(1, 1), i(1, 1)]) ** 2, abs(U[i(2, 0), i(1, 1)]) ** 2, ph])
    X = ops(EJof(f1, EC[0]), EC[0], k)[1]; return f1, abs(X[1, 2]), out

if __name__ == '__main__':
    f, form, D, al = readout(); R = {'fr': f, 'formula': form, 'D': D, 'alpha': al, 'gap': f[1] - f[0]}
    kap = abs(f[1] - f[0]); x = np.linspace(min(f) - .004, max(f[:2]) + .004, 161); R['kappa'] = kap; R['phase'] = [[v, reflect(v, f[0], kap), reflect(v, f[1], kap)] for v in x]
    mid = (f[0] + f[1]) / 2; R['mid'] = [reflect(mid, f[0], kap), reflect(mid, f[1], kap)]
    R['scan'] = [[g, (lambda r: r[0][1] - r[0][0])(readout(g=g)), (lambda r: r[1][1] - r[1][0])(readout(g=g))] for g in np.linspace(.01, .12, 12)]
    f1, m12, out = cz(); R['cz'] = out; R['f1'] = f1; k = max(range(20, 161), key=lambda j: out[j][1] if out[j][0] < 50 else 0); R['back'] = out[k]; R['theory'] = 1 / (2 * m12 * .01)
    json.dump(R, open(sys.argv[1], 'w'), default=float)
    print('resonator', f, 'formula', form, 'D', D, 'alpha', al); print('mid', R['mid']); print('cz f1', f1, 'back', out[k], 'theory', R['theory'], m12)
    for s in R['scan'][::3]: print(s)
