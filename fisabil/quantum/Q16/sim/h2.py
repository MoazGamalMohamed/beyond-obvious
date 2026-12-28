"""h2.py: the energy of the hydrogen molecule by phase estimation with one counting qubit, as in Yamamoto et al., arXiv:2505.09133: Hamiltonian H = h1 Z + h2 X + h3, the controlled gate U^k with k = 1 ... 12, start state = Hartree-Fock state.
The circuit is followed as matrices, the clicks are random, the published loss of contrast exp(-ak-b) is put in. The exact energy comes from a diagonalisation and is used only for the comparison."""
import json, sys
import numpy as np
from scipy.linalg import expm
rng = np.random.default_rng(2505); h1, h2, h3 = .79605, -.18092, -.32096; X = np.array([[0, 1], [1, 0]]); Z = np.diag([1, -1]); H = h1 * Z + h2 * X
E, V = np.linalg.eigh(H); t = np.pi / 8 / h1; hf = np.array([0, 1]); h2t = np.round(h2 * t / np.pi * 32) / 32 * np.pi; U = expm(-1j * h1 * t * Z) @ expm(-1j * h2t * X)
R = {'exact': float(E[0] + h3), 'hartree_fock': float((hf @ H @ hf) + h3), 'overlap': float(abs(V[:, 0] @ hf) ** 2)}
w = -np.angle(np.linalg.eigvals(U)) / t + h3; R['step_error'] = float(w[np.argmin(abs(w - R['exact']))] - R['exact'])
grid = np.linspace(-np.pi, np.pi, 6001)[:-1]; near = abs(-grid / t + h3 + 1.137) < .4; a, b = .17, -.17; contrast = lambda k: min(1, np.exp(-a * k - b)); S = [np.linalg.matrix_power(U, k) @ hf for k in range(13)]


def energy(shots, kmax=12, noise=True):
    L = np.zeros(len(grid))
    for _ in range(shots // 10):
        k = rng.integers(1, kmax + 1); be = rng.choice([0, np.pi / 2]); c = contrast(k) if noise else 1.
        p0 = (1 + c * (np.exp(1j * be) * (hf @ S[k])).real) / 2; n0 = rng.binomial(10, p0); q = (1 + c * np.cos(k * grid + be)) / 2; L += n0 * np.log(q + 1e-12) + (10 - n0) * np.log(1 - q + 1e-12)
    return -grid[np.argmax(L)] / t + h3, L


summary = lambda e: [float(np.median(e)), float((np.quantile(e, .84) - np.quantile(e, .16)) / 2)]                 # middle value, half the width of the central 68 %
R['runs'] = []
for shots in (100, 500, 1000, 2180): e = np.array([energy(shots)[0] for _ in range(200)]); R['runs'].append([shots] + summary(e)); print(R['runs'][-1])
e = np.array([energy(2180, 12, False)[0] for _ in range(200)]); R['no_noise'] = summary(e)
R['curves'] = {}
for s in (100, 500, 2180): L = energy(s)[1]; R['curves'][s] = np.exp(L - L[near].max())[near].clip(0, 1).round(4).tolist()
R['energy_axis'] = (-grid / t + h3)[near].round(4).tolist(); print({k: v for k, v in R.items() if k not in ('curves', 'energy_axis')}); json.dump(R, open(sys.argv[1], 'w'))
