"""gate.py : two electron spins in a silicon chip, moved by nothing but the Schrödinger equation (Lecture 6, step 3).
python3 gate.py OUT.json

    i d|Psi>/dt = 2 pi H(t) |Psi>,     H(t) = f1 S1z + f2 S2z + J (S1.S2 - 1/4) + 2 F cos(2 pi f t) S2x        (all numbers in MHz, t in microseconds)

The first spin is the control, the second is the target; 0 = spin down (low energy), 1 = spin up. The microwave field is kept as the oscillating field it is: no rotating frame, no approximation.
Nothing in this file knows a gate, a table or a rule about entanglement. Numbers of the chip: D. M. Zajac et al., Science 359, 439 (2018): the two spins differ by about 200 MHz, J = 1/(204 ns) = 4.9 MHz."""
import json, sys
import numpy as np

F1, F2, J = 18300.0, 18500.0, 1 / .204                 # MHz: resonance frequencies of the two electrons without the interaction, and the exchange interaction
RABI = J / 3 ** .5                                      # MHz: strength of the microwaves. With this value the electron that must not move makes one whole turn while the other makes half a turn
STEPS = 24                                              # time steps in one oscillation of the microwaves

s0 = np.eye(2); sx = np.array([[0, 1], [1, 0]]) / 2; sy = np.array([[0, 1j], [-1j, 0]]) / 2; sz = np.array([[-1, 0], [0, 1]]) / 2      # basis: down = 0, up = 1
one = lambda a: np.kron(a, s0); two = lambda a: np.kron(s0, a)
H0 = F1 * one(sz) + F2 * two(sz) + J * (one(sx) @ two(sx) + one(sy) @ two(sy) + one(sz) @ two(sz) - np.eye(4) / 4)
E, W = np.linalg.eigh(H0)                               # levels and stationary states of the two electrons without microwaves
name = [int(np.argmax(abs(W[:, k]))) for k in range(4)]; order = np.argsort(name); E, W = E[order], W[:, order] * np.sign(W[range(4), order])      # 00, 01, 10, 11
f_when_0, f_when_1 = E[1] - E[0], E[3] - E[2]           # what it costs to turn the second electron when the first is 0, and when it is 1


def drive(psi, f, rabi, time, keep=0, phase=0.):
    """microwaves of the frequency f act on both electrons for the given time; psi has the shape (4, columns), f may be a list with one frequency for each column"""
    f = np.broadcast_to(np.asarray(f, float), (psi.shape[1],)); dt0 = 1 / (STEPS * F2); n = int(round(time / dt0)); dt = time / n
    free = (W * np.exp(-2j * np.pi * E * dt)) @ W.conj().T; half = (W * np.exp(-1j * np.pi * E * dt)) @ W.conj().T; out = []; psi = half @ psi; every = max(1, n // keep) if keep else n + 1
    for k in range(n):
        a = 2 * np.pi * 2 * rabi * np.cos(2 * np.pi * f * (k + .5) * dt + phase) * dt / 2; c, s = np.cos(a), -1j * np.sin(a)                    # the field turns both spins about x by the angle 2a
        p = psi.reshape(2, 2, -1); p = c * p + s * p[::-1]; p = c * p + s * p[:, ::-1]; psi = free @ p.reshape(4, -1)
        if keep and (k + 1) % every == 0: out.append(((k + 1) * dt, half.conj().T @ psi))
    return (half.conj().T @ psi, out) if keep else half.conj().T @ psi


prob = lambda psi: np.abs(W.conj().T @ psi) ** 2        # probabilities of the four stationary states
area = lambda t: 2 * np.abs(t[0] * t[3] - t[1] * t[2])  # concurrence of a pair state, amplitudes in the order 00 01 10 11


def best_directions(psi):
    """(P same - P different) for the direction 0/1, and the largest value over horizontal directions (the same angle convention for both electrons is not needed: each electron has its own clock)"""
    a = W.conj().T @ psi; vertical = abs(a[0]) ** 2 + abs(a[3]) ** 2 - abs(a[1]) ** 2 - abs(a[2]) ** 2; best = 0
    for u in np.linspace(0, 2 * np.pi, 181):
        for v in np.linspace(0, 2 * np.pi, 181):
            A = np.array([[1, np.exp(-1j * u)], [1, -np.exp(-1j * u)]]) / 2 ** .5; B = np.array([[1, np.exp(-1j * v)], [1, -np.exp(-1j * v)]]) / 2 ** .5; b = np.abs(A @ a.reshape(2, 2) @ B.T) ** 2; best = max(best, b[0, 0] + b[1, 1] - b[0, 1] - b[1, 0])
    return float(vertical), float(best)


if __name__ == '__main__':
    out = {'F1': F1, 'F2': F2, 'J': J, 'rabi': RABI, 'levels': [float(e - E[0]) for e in E], 'f0': float(f_when_0), 'f1': float(f_when_1)}
    print('turning the second electron costs %.3f MHz when the first is 0 and %.3f MHz when it is 1: difference %.3f, J = %.3f' % (f_when_0, f_when_1, f_when_1 - f_when_0, J))
    T = 1 / (2 * RABI); out['T'] = T
    # 1. one pulse at the second frequency, the first electron 0 or 1
    psi, film = drive(W[:, [0, 2]], f_when_1, RABI, T, keep=60); film = [(0., W[:, [0, 2]])] + film
    out['time'] = [t for t, _ in film]; out['flip0'] = [float(prob(p)[1, 0]) for _, p in film]; out['flip1'] = [float(prob(p)[3, 1]) for _, p in film]
    print('pulse of %.0f ns: the second electron turns with probability %.5f when the first is 1, %.5f when it is 0 (largest on the way %.3f)' % (T * 1e3, out['flip1'][-1], out['flip0'][-1], max(out['flip0'])))
    # 2. the same pulse, the first electron in a superposition
    start = ((W[:, 0] + W[:, 2]) / 2 ** .5)[:, None]; pair, film = drive(start, f_when_1, RABI, T, keep=60); a = W.conj().T @ pair[:, 0]
    out['C'] = [0.] + [float(area(W.conj().T @ p[:, 0])) for _, p in film]; out['pair'] = [float(abs(x) ** 2) for x in a]; out['E'] = best_directions(pair[:, 0])
    print('first electron in a superposition: probabilities', np.round(out['pair'], 4), ' amount of entanglement %.4f,  agreement in the direction 0/1: %.4f, in the best horizontal direction: %.4f' % (out['C'][-1], *out['E']))
    # 3. two lines of resonance: weak long pulses, the frequency is changed step by step
    f = np.linspace(f_when_0 - 4, f_when_1 + 4, 91); weak = .35; tw = 1 / (2 * weak); many = np.repeat(W[:, [0]], len(f), 1); lines = {}
    for c, col in ((0, 0), (1, 2)): lines[c] = prob(drive(np.repeat(W[:, [col]], len(f), 1), f, weak, tw))[col + 1]
    out['scan'] = {'f': [float(x - F2) for x in f], 'zero': [float(x) for x in lines[0]], 'one': [float(x) for x in lines[1]]}
    print('scan: largest answer at %.2f MHz (first is 0) and %.2f MHz (first is 1) from the middle' % (f[lines[0].argmax()] - F2, f[lines[1].argmax()] - F2))
    # 4. a pulse that is too short cannot tell the two frequencies apart
    short = []
    for r in (.25, .5, 1 / 3 ** .5, 1, 2, 4):
        p = drive(W[:, [0, 2]], f_when_1, r * J, 1 / (2 * r * J)); short.append([float(r), float(1 / (2 * r * J) * 1e3), float(prob(p)[1, 0]), float(prob(p)[3, 1])])
        print('microwaves %.2f J, pulse %.0f ns: second electron turns by mistake with probability %.3f' % tuple(short[-1][:3]))
    out['short'] = short
    json.dump(out, open(sys.argv[1], 'w'))
