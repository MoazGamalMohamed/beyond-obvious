"""A qubit in level 1 beside many modes of the surroundings (Schrodinger's equation, no decay law put in), and single runs of a decaying qubit.
1. one excitation shared by the qubit and M modes around its frequency: the probability of level 1 with 4 modes and with 2000 modes
2. single runs: in every short step the qubit sends its photon into a detector or not; the state after no click, and the average of all runs.  python decay.py out.json"""
import json, sys
import numpy as np


def share(M, g, width, t):
    """qubit (frequency 0) and M modes, evenly spaced over the band `width` (MHz), coupling g (MHz) to each; amplitude of the qubit at the times t (microseconds)"""
    f = (np.arange(M) - (M - 1) / 2) * width / M if M > 1 else np.zeros(1); H = np.diag(np.r_[0, f]); H[0, 1:] = H[1:, 0] = g
    E, V = np.linalg.eigh(H); return abs((V[0] ** 2 * np.exp(-2j * np.pi * np.outer(t, E))).sum(1)) ** 2


def runs(psi, T1, t, shots, rng):
    """weak coupling to a fresh detector mode in every step: |1>|0> -> cos|1>|0> + sin|0>|1>, then the detector is read"""
    dt = t[1] - t[0]; s = np.sqrt(-np.expm1(-dt / T1)); c = np.sqrt(1 - s * s); a = np.full(shots, psi[0], complex); b = np.full(shots, psi[1], complex); out = []; jump = np.full(shots, np.inf)
    for k, tt in enumerate(t):
        out.append([np.mean(abs(b) ** 2), np.mean((np.conj(a) * b).real), *(abs(b[:6]) ** 2)])
        p = abs(b * s) ** 2; click = rng.random(shots) < p; jump[click] = np.minimum(jump[click], tt + dt); n = np.sqrt(1 - p); a, b = np.where(click, 1, a / n), np.where(click, 0, b * c / n)
    return np.array(out), jump


if __name__ == '__main__':
    T1 = 12.; R = {'T1': T1}; t = np.linspace(0, 40, 401); width = 8.; M = 2000
    # the coupling that gives T1 = 12 us by the golden rule 1/T1 = (2 pi g)^2 M / width; this is the only place where T1 enters
    g = np.sqrt(width / M / T1) / 2 / np.pi; P = share(M, g, width, t); P4 = share(4, np.sqrt(.5 / 4 / T1) / 2 / np.pi, .5, t)
    R['many'] = [[a, b] for a, b in zip(t, P)]; R['few'] = [[a, b] for a, b in zip(t, P4)]; R['g'] = g
    fit = -1 / np.polyfit(t[10:300], np.log(P[10:300]), 1)[0]; R['fit'] = fit; print('fit T1', fit, 'largest difference from exp', abs(P - np.exp(-t / T1)).max(), 'four modes', P4.min(), P4[-1])
    rng = np.random.default_rng(22); t = np.arange(0, 48.01, .1); one, jump = runs((0, 1), T1, t, 20000, rng); plus, j2 = runs((2 ** -.5, 2 ** -.5), T1, t, 20000, rng)
    R['runs'] = [[a, *r] for a, r in zip(t[::4], one[::4])]; R['plus'] = [[a, *r] for a, r in zip(t[::4], plus[::4])]; R['jumps'] = [float(x) if np.isfinite(x) else None for x in jump[:400]]
    k = 120; R['quiet'] = float(np.mean(np.isinf(j2))); print('at 12 us: level 1', one[k, 0], np.exp(-1), 'coherence x2', 2 * plus[k, 1], np.exp(-.5), 'at 24:', 2 * plus[240, 1], 'never clicked', R['quiet'])
    # the state of a run without a click, started in the equal superposition
    a = b = 2 ** -.5; s = np.sqrt(-np.expm1(-.1 / T1)); c = np.sqrt(1 - s * s); Q = []
    for tt in t: Q.append([tt, b * b]); n = np.sqrt(1 - (b * s) ** 2); a, b = a / n, b * c / n
    R['noclick'] = Q[::4]; print('no click, 12 us', Q[120], 1 / (1 + np.e)); json.dump(R, open(sys.argv[1], 'w'), default=float)
