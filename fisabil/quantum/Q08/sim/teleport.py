"""teleport.py : three electron spins in a silicon chip carry out the whole protocol, by the Schrödinger equation alone (Lecture 8, steps 3 and 8).
python3 teleport.py OUT.json

    i d|Psi>/dt = 2 pi H(t) |Psi>,   H = f1 S1z + f2 S2z + f3 S3z + J (Sa.Sb - 1/4) + 2 F cos(2 pi f t + phase) (S1x + S2x + S3x)        (MHz, microseconds)

The numbers are those of Lecture 6 (D. M. Zajac et al., Science 359, 439 (2018)); the third electron is 200 MHz above the second. The interaction is on only between the pair that needs it. No rotating frame.
Four pulses: (1) half turn of electron 2, (2) electrons 2 and 3 entangled, (3) electrons 1 and 2 with the same pulse, (4) quarter turn of electron 1, then electrons 1 and 2 are measured.
The program is not told what to do at the end: it only compares the Bloch vector of electron 3 with the one that was put in electron 1, for each of the four outcomes, and finds the rotation between them."""
import json, sys
import numpy as np

F = np.array([18300., 18500., 18700.]); J = 1 / .204; RABI = J / 3 ** .5; STEPS = 24; PULSE = .1
s0 = np.eye(2); S = np.array([[[0, 1], [1, 0]], [[0, 1j], [-1j, 0]], [[-1, 0], [0, 1]]]) / 2                     # basis: down = 0, up = 1
op = lambda a, k: np.kron(np.kron(a if k == 0 else s0, a if k == 1 else s0), a if k == 2 else s0)
SPIN = [[op(S[i], k) for i in range(3)] for k in range(3)]; Z = sum(F[k] * SPIN[k][2] for k in range(3))
rng = np.random.default_rng(4); t = 0.                                                                           # one clock for the whole experiment


def pulse(psi, f, rabi, time, pair=None, phase=0.):
    """microwaves of the frequency f on all three electrons; pair = the two electrons whose interaction is on; rabi may have one value for each column"""
    global t
    H = Z + (J * (sum(SPIN[pair[0]][i] @ SPIN[pair[1]][i] for i in range(3)) - np.eye(8) / 4) if pair else 0); E, W = np.linalg.eigh(H); n = int(round(time * STEPS * F[2])); dt = time / n; U = lambda x: (W * np.exp(-2j * np.pi * E * x)) @ W.conj().T
    free, half = U(dt), U(dt / 2); psi = half @ psi
    for k in range(n):
        a = 2 * np.pi * rabi * np.cos(2 * np.pi * f * (t + (k + .5) * dt) + phase) * dt; c, s = np.cos(a), -1j * np.sin(a); p = psi.reshape(2, 2, 2, -1)
        p = c * p + s * p[::-1]; p = c * p + s * p[:, ::-1]; p = c * p + s * p[:, :, ::-1]; psi = free @ p.reshape(8, -1)
    t += time; return half.conj().T @ psi


def line(a, b):
    """frequency that turns electron b when electron a is 1 and the interaction between them is on (read from the energy levels)"""
    H = Z + J * (sum(SPIN[a][i] @ SPIN[b][i] for i in range(3)) - np.eye(8) / 4); E, W = np.linalg.eigh(H); w = [4, 2, 1]; lev = {int(np.argmax(abs(W[:, k]))): E[k] for k in range(8)}; return lev[w[a] + w[b]] - lev[w[a]]


def bloch(q):
    """Bloch vector of the qubit states in the columns of q (2, n), up to the length of q"""
    x = 2 * (q[0].conj() * q[1]); return np.array([x.real, x.imag, np.abs(q[0]) ** 2 - np.abs(q[1]) ** 2])


def protocol(states, share=np.pi / 2):
    """states (2, n) are put in electron 1. share = angle of the first pulse, which sets the amount of entanglement of the pair. Returns the amplitudes [outcome of 1, outcome of 2, electron 3, column]"""
    global t
    t = 0.; psi = np.zeros((8, states.shape[1]), complex); psi[0], psi[4] = states                               # electrons 2 and 3 begin in 0
    psi = pulse(psi, F[1], share / (2 * np.pi * PULSE), PULSE); psi = pulse(psi, line(1, 2), RABI, 1 / (2 * RABI), (1, 2)); pair = psi
    psi = pulse(psi, line(0, 1), RABI, 1 / (2 * RABI), (0, 1)); psi = pulse(psi, F[0], .25 / PULSE, PULSE); return psi.reshape(2, 2, 2, -1), pair


def rotation(a, b):
    """the rotation that takes the vectors a (3, n) to b (3, n), least squares"""
    u, _, v = np.linalg.svd(b @ a.T); return u @ np.diag([1, 1, np.linalg.det(u @ v)]) @ v


angle = lambda R: float(np.degrees(np.arccos(np.clip((np.trace(R) - 1) / 2, -1, 1))))


def axis(R): w, v = np.linalg.eigh((R + R.T) / 2); return v[:, -1]


if __name__ == '__main__':
    q = rng.normal(size=(2, 240)) + 1j * rng.normal(size=(2, 240)); q /= np.linalg.norm(q, axis=0); n0 = bloch(q); learn, test = slice(0, 40), slice(40, 240); out = {}
    psi, pair = protocol(q); prob = (np.abs(psi) ** 2).sum(2); out['prob'] = [[float(prob[i, j].min()), float(prob[i, j].max())] for i in (0, 1) for j in (0, 1)]; print('probability of the outcomes 00 01 10 11, smallest and largest over 240 states:', np.round(out['prob'], 4).tolist())
    n3 = {(i, j): bloch(psi[i, j]) / prob[i, j] for i in (0, 1) for j in (0, 1)}; R = {k: rotation(n0[:, learn], v[:, learn]) for k, v in n3.items()}; good = {}
    for k in R: rel = R[k] @ R[0, 0].T; good[k] = (1 + (n0 * (R[k].T @ n3[k])).sum(0)) / 2; out['%d%d' % k] = {'angle': angle(rel), 'axis': (R[0, 0].T @ axis(rel)).tolist() if angle(rel) > 1 else None, 'fidelity': float(good[k][test].mean())}; print('outcome %d%d: electron 3 differs from the outcome 00 by a rotation of %.2f degrees about' % (*k, angle(rel)), None if out['%d%d' % k]['axis'] is None else np.round(out['%d%d' % k]['axis'], 3), ' fidelity after the opposite rotation %.4f' % good[k][test].mean())
    total = sum(prob[k] * good[k] for k in R)[test]; out['F'] = [float(total.mean()), float(total.min())]; print('fidelity over 200 new states: average %.4f, smallest %.4f' % tuple(out['F']))
    blind = sum(bloch(psi[i, j]) for i in (0, 1) for j in (0, 1)); out['before'] = float(np.linalg.norm(blind, axis=0).max()); print('electron 3 before the message arrives: longest Bloch vector %.4f' % out['before'])
    rho1 = sum(bloch(psi[:, j, k]) for j in (0, 1) for k in (0, 1)); out['cloud'] = {'in': n0[:, :120].round(4).tolist(), 'out': (R[0, 0].T @ n3[1, 0])[:, :120].round(4).tolist()}
    # less entanglement: the first pulse is shorter in angle
    six = np.array([[1, 0], [0, 1], [1, 1], [1, -1], [1, 1j], [1, -1j]]).T / np.linalg.norm([[1, 0], [0, 1], [1, 1], [1, -1], [1, 1j], [1, -1j]], axis=1); v = bloch(six); row = []
    for deg in range(0, 91, 10):
        psi, pair = protocol(six, np.radians(deg)); a = pair[:4, 0]; C = 2 * abs(a[0] * a[3] - a[1] * a[2]); f = sum((((np.abs(psi[k]) ** 2).sum(0)) + (v * (R[k].T @ bloch(psi[k]))).sum(0)) / 2 for k in R); row.append([float(C), float(f.mean())])
    out['less'] = row; print('entanglement C and average fidelity:', np.round(row, 4).tolist())
    json.dump(out, open(sys.argv[1], 'w'))
