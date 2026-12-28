"""weigh.py OUT.json : the charge of the drops from the measured noise of 1997 (measured.json). The noise of independent drops q at temperature T is S = S0 + 2 q I (coth x - 1/x), x = q V / 2 k T.
Free in the fit: q and S0. The voltage belonging to a current is taken from the paper: at 235 pA, (e/3) V = 2 k T."""
import json
import os
import sys
import numpy as np
from scipy.optimize import curve_fit

E = 1.602176634e-19

if __name__ == '__main__':
    M = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'measured.json'))); I, S = np.array(M['current_pA_noise_1e28A2perHz']).T
    def f(I, q, S0): x = 3 * q * I / M['current_at_which_eV3_is_2kT_pA']; return S0 + 2 * q * E * I * 1e-12 * 1e28 * (1 / np.tanh(x) - 1 / x)
    p, c = curve_fit(f, I, S, (.5, 6.8), sigma=np.full(len(I), M['error']), absolute_sigma=True); chi = lambda q: float(min(np.sum(((S - f(I, q, s)) / M['error']) ** 2) for s in np.linspace(6.5, 6.9, 801)))
    R = dict(q=float(p[0]), dq=float(np.sqrt(c[0, 0])), S0=float(p[1]), points=len(I), chi=dict(fit=chi(p[0]), third=chi(1 / 3), one=chi(1.)), curve=[[float(i)] + [float(f(i, q, p[1])) for q in (1 / 3, 1.)] for i in np.linspace(5, 650, 80)]); print({k: v for k, v in R.items() if k != 'curve'}); json.dump(R, open(sys.argv[1], 'w'))
