"""ring.py OUT.json : the chain closed to a ring. Is the number of electrons in its lowest state even or odd?

clean   the ring of 12 rooms from the full matrix, for many heights mu of the sea, without a magnetic flux in the hole and with half a quantum h / 2e (an electron that goes round changes its sign).
        Rule to be tested: k = 0 and k = pi have no partner -k; each is filled when its energy is negative: -2t - mu < 0 and 2t - mu < 0. The lowest state is odd when exactly one of them is filled
dirty   the same with random mu_j: the parity of the lowest state against the sign of the determinant of the matrix of the halves (the Pfaffian of the antisymmetric matrix of the 2N halves)
gap     the lowest excitation energy E(k) of a pair of momenta (k, -k): sqrt((2t cos k + mu)^2 + 4 D^2 sin^2 k), against the levels of a long ring
arrow   the number of turns of the arrow (2t cos k + mu, 2 D sin k) when k goes round once
Energies in units of t."""
import json, sys
import numpy as np
from model import many, parity, halves, excitations, bogo
from chain import lowest
from scipy.sparse.linalg import eigsh

N = 12; R = {}; rng = np.random.default_rng(7); Q = parity(N)


def low(mu, twist, D=1.):
    H = many(mu, 1., D, ring=True, twist=twist); return [float(eigsh(H[Q == p][:, Q == p], k=1, which='SA', v0=np.ones(2 ** (N - 1)), tol=1e-10, return_eigenvectors=False)[0]) for p in (0, 1)]


mu = np.round(np.arange(-4, 4.01, .25), 3); T = {}
for name, tw in (('no flux', 1.), ('half a quantum', -1.)):
    rows = []
    for m in mu: a, b = low(np.full(N, m), tw); k = 2 * np.pi * (np.arange(N) + (0 if tw > 0 else .5)) / N; lone = [q for q in k if abs(np.sin(q)) < 1e-9]; rows.append([float(m), a - b, int(b < a), int(sum(-2 * np.cos(q) - m < 0 for q in lone) % 2)])
    T[name] = rows; ok = [r for r in rows if abs(r[1]) > 1e-6]; print(name, ': the lowest state is odd for mu in', sorted({r[0] for r in ok if r[2]}), '; agrees with the count of filled lonely momenta in %d of %d cases' % (sum(r[2] == r[3] for r in ok), len(ok)))
R['clean'] = T; good = 0; rows = []
for i in range(60):
    m = rng.uniform(-3.5, 3.5); x = m - 1.5 * (rng.random(N) - .5); tw = [1., -1.][i % 2]; a, b = low(x, tw); d = np.linalg.det(halves(x, 1., 1., ring=True, twist=tw)); rows.append([float(m), tw, a - b, float(d)]); good += (b < a) == (d < 0)
R['dirty'] = rows; print('rings with random mu_j: odd exactly when the determinant is negative: %d of %d' % (good, len(rows)))
bad = 0
for m, D in ((.8, 1.), (1.5, .4), (3., .7)):
    n = 200; k = 2 * np.pi * np.arange(n) / n; bad = max(bad, abs(np.sort(np.sqrt((2 * np.cos(k) + m) ** 2 + 4 * D * D * np.sin(k) ** 2)) - excitations(np.full(n, m), 1., D, ring=True)).max())
R['gap'] = float(bad); print('levels of a ring of 200 rooms against E(k): %.1e' % bad)
turns = []
for m in (-3, -1, 0, 1.5, 1.9, 2.1, 3):
    k = np.linspace(-np.pi, np.pi, 4001); z = 2 * np.cos(k) + m + 2j * .6 * np.sin(k); turns.append([m, int(round(np.angle(z[1:] / z[:-1]).sum() / 2 / np.pi))])
R['arrow'] = turns; print('turns of the arrow:', turns); json.dump(R, open(sys.argv[1], 'w'))
