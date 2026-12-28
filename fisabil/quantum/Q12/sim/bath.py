"""bath.py: one qubit that begins in (|0> + |1>)/sqrt2 among n other spins: how do its phase and its entropy change?
The Schroedinger equation is solved for ALL the spins together, with the full Hamiltonian, by diagonalization: each spin of the surroundings has its own field in a random direction and its own coupling to z of the qubit. Then only the qubit is kept: its three averages <X>, <Y>, <Z> are read from the state of the whole.
No formula for the loss of the phase is used."""
import json, sys
import numpy as np
rng = np.random.default_rng(5); X, Y, Z = np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]).astype(complex); P = [X, Y, Z]; R = {}


def on(op, k, n): return np.kron(np.kron(np.eye(2 ** k), op), np.eye(2 ** (n - 1 - k)))


def run(n, J, field, T, seed, start=None):
    r = np.random.default_rng(seed); H = np.zeros((2 ** (n + 1),) * 2, complex); g = J * (.5 + r.random(n)); psi = np.array([1, 1], complex) / 2 ** .5
    for k in range(n):
        b = r.normal(size=3); b *= field / np.linalg.norm(b); H += g[k] / 2 * on(Z, 0, n + 1) @ on(Z, k + 1, n + 1) + sum(b[i] / 2 * on(P[i], k + 1, n + 1) for i in range(3))
        v = r.normal(size=2) + 1j * r.normal(size=2); psi = np.kron(psi, v / np.linalg.norm(v) if start is None else start)
    E, V = np.linalg.eigh(H); c = V.conj().T @ psi; out = []
    for t in T:
        s = (V @ (np.exp(-1j * E * t) * c)).reshape(2, -1); m = s @ s.conj().T; out.append([float(np.trace(m @ p).real) for p in P])      # the average over everything that the other spins may show
    return out, g.tolist()


T = np.linspace(0, 6, 61); R['t'] = T.tolist()
R['one'], R['g'] = run(1, 1., 0., T, 3, np.array([1, 1]) / 2 ** .5); R['many'], _ = run(9, 1., .6, T, 7)
D = []                                                                                    # loss of the phase against the number of spins
for n in (1, 2, 3, 4, 5, 6, 7, 8): o = [run(n, 1., .6, [0, .4], 100 + s)[0] for s in range(200 if n < 6 else 30 if n < 8 else 10)]; D.append([n, float(np.mean([np.log(np.linalg.norm(a[1][:2])) for a in o]))])
R['n'] = D; print(D); print([[round(x, 3) for x in v] for v in R['many'][::6]]); json.dump(R, open(sys.argv[1], 'w'))
