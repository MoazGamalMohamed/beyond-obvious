"""helium.py OUT.json : what grows like T^p at the walls of superfluid helium three?

The inside of the liquid has a gap Delta, so its heat capacity falls like (Delta/k_B T)^{3/2} exp(-Delta/k_B T), Delta = 1.764 k_B T_c (weak pairing, zero pressure).
A cone on a surface has no gap. The number of its excitations below k_B T grows like T^2 and each carries k_B T, so its heat capacity grows like T^2.
Measured is the ratio r = C / C_inside in two cells (measured.json). Everything above 1 comes from somewhere else than the inside: (r - 1) C_inside = a T^p.
The program finds p and one number a for each cell from the points alone. It is not told that p = 2. The errors come from drawing the points again at random (bootstrap)."""
import json
import os
import sys
import numpy as np

M = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'measured.json')))['helium']; D = 1.764 * M['Tc']
inside = lambda T: (D / T) ** 1.5 * np.exp(-D / T)
X = [(np.array(M[c]['T']), np.array(M[c]['C'])) for c in 'AB']


def fit(X, p=None):
    """least squares for r = 1 + a_cell T^p / inside(T) with the same weight for every point of a cell relative to r; returns p, a_A, a_B"""
    from scipy.optimize import least_squares
    f = lambda v: np.concatenate([(1 + np.exp(v[c]) * T ** (v[2] if p is None else p) / inside(T) - r) / r for c, (T, r) in enumerate(X)])
    q = 2.0 if p is None else p; s = [np.log(np.median((r - 1) * inside(T) / T ** q)) for T, r in X]
    v = least_squares(f, s + ([2.0] if p is None else [])).x
    return (v[2] if p is None else p), np.exp(v[0]), np.exp(v[1])


p, _, _ = fit(X); rng = np.random.default_rng(1); B = []
for _ in range(400):
    I = [rng.integers(0, len(T), len(T)) for T, r in X]
    try: B.append(fit([(T[i], r[i]) for (T, r), i in zip(X, I)])[0])
    except Exception: pass
def scatter(p):
    _, a, b = fit(X, p); return float(np.sqrt(np.mean(np.concatenate([(1 + k * T ** p / inside(T)) / r - 1 for k, (T, r) in zip((a, b), X)]) ** 2)))


_, a, b = fit(X, 2.0); rms = scatter(2.0)
out = dict(others={str(k): scatter(float(k)) for k in (-2, -1, 0, 1, 2, 3, 4)}, p=float(p), error=float(np.std(B)), aA=float(a), aB=float(b), ratio=float(b / a), surface=M['B']['S'] / M['B']['V'] / (M['A']['S'] / M['A']['V']), rms=rms, gap=D, half=[float(k) for k in np.percentile(B, [16, 84])])
json.dump(out, open(sys.argv[1], 'w')); print(out)
