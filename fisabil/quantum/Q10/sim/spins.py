"""spins.py OUT.json : the gate of Toffoli with one pulse of microwaves on three electron spins in silicon, by the Schrödinger equation alone.

    i d|Psi>/dt = 2 pi H(t) |Psi>,   H = f1 S1z + f2 S2z + f3 S3z + J (S1.S2 - 1/4) + J (S2.S3 - 1/4) + 2 RABI cos(2 pi f t) (S1x + S2x + S3x)        (MHz, microseconds)

The frequencies and J are those of Lectures 6 and 8 (D. M. Zajac et al., Science 359, 439 (2018)); the electron in the middle feels both neighbours, so the frequency that turns it depends on both of them. No rotating frame, and the truth table is not written into the program.
Change F, J, TURNS (whole turns that the electron makes when only one neighbour is 1: more turns, slower and better), STEPS."""
import json, sys, time
import numpy as np
F = np.array([18300., 18500., 18700.]); J = 1 / .204; TURNS, STEPS = 2, 20; RABI = (J / 2) / (4 * TURNS ** 2 - 1) ** .5; TIME = 1 / (2 * RABI)
s0 = np.eye(2); S = np.array([[[0, 1], [1, 0]], [[0, 1j], [-1j, 0]], [[-1, 0], [0, 1]]]) / 2                     # basis: down = 0, up = 1
op = lambda a, k: np.kron(np.kron(a if k == 0 else s0, a if k == 1 else s0), a if k == 2 else s0)
SPIN = [[op(S[i], k) for i in range(3)] for k in range(3)]; H = sum(F[k] * SPIN[k][2] for k in range(3)) + J * sum(SPIN[a][i] @ SPIN[a + 1][i] for a in (0, 1) for i in range(3)) - J / 2 * np.eye(8)
E, W = np.linalg.eigh(H); level = {int(np.argmax(abs(W[:, k]))): E[k] for k in range(8)}; lines = {(a, b): level[a * 4 + 2 + b] - level[a * 4 + b] for a in (0, 1) for b in (0, 1)}      # what turns the middle electron, for each state of its neighbours


def pulse(psi, f, time):
    n = int(round(time * STEPS * F[2])); dt = time / n; U = lambda x: (W * np.exp(-2j * np.pi * E * x)) @ W.conj().T; free, half = U(dt), U(dt / 2); psi = half @ psi; c = np.cos(2 * np.pi * RABI * np.cos(2 * np.pi * f * (np.arange(n) + .5) * dt) * dt); s = -1j * np.sin(2 * np.pi * RABI * np.cos(2 * np.pi * f * (np.arange(n) + .5) * dt) * dt)
    for k in range(n): p = psi.reshape(2, 2, 2, -1); p = c[k] * p + s[k] * p[::-1]; p = c[k] * p + s[k] * p[:, ::-1]; p = c[k] * p + s[k] * p[:, :, ::-1]; psi = free @ p.reshape(8, -1)
    return half.conj().T @ psi


t0 = time.time(); out = pulse(np.eye(8, dtype=complex), lines[1, 1], TIME); P = np.abs(out) ** 2; ideal = np.eye(8)[[0, 1, 2, 3, 4, 7, 6, 5]]
R = {'lines': {f'{a}{b}': v for (a, b), v in lines.items()}, 'time': TIME, 'rabi': RABI, 'table': P.T.round(5).tolist(), 'truth': float((P * ideal).sum() / 8), 'worst': float((P * ideal).sum(0).min())}
json.dump(R, open(sys.argv[1], 'w')); print({k: v for k, v in R.items() if k != 'table'}); print(P.T.round(3)); print('%.0f s' % (time.time() - t0))
