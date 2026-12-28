"""spins.py : Bell's experiment with two electrons in a silicon chip, by the Schrödinger equation alone (Lecture 7, steps 3 and 8).
python3 spins.py OUT.json
The electrons, the field and the time steps are those of Lecture 6 (gate.py in this folder is an unchanged copy of its file). One pulse makes the pair. Then one pulse at each electron's own frequency turns it, so that the
detector, which only sees up or down, measures along a tilted direction. The interaction is switched off during these two pulses, as in the chip.
Nothing here knows the cosine, the number 2 or the number 2 sqrt 2: the program adds probabilities of outcomes."""
import json, sys
import numpy as np
import gate as g

W = g.W
FREE = np.array([-(g.F1 + g.F2) / 2, (g.F2 - g.F1) / 2, (g.F1 - g.F2) / 2, (g.F1 + g.F2) / 2])        # energies of two electrons without interaction, MHz, order 00 01 10 11
PULSE = .1                                                                                            # microseconds: length of a turning pulse; its strength is chosen for the angle


def turn(psi, k, angle, phase, t0):
    """a pulse of the length PULSE at the frequency of electron k (0 or 1); it turns this electron by the given angle (one for each column) about a horizontal axis. The field acts on both electrons. t0 = the time at which the pulse begins"""
    rabi = np.asarray(angle, float) / (2 * np.pi * PULSE); f = (g.F1, g.F2)[k]; n = int(round(PULSE * g.STEPS * g.F2)); dt = PULSE / n
    free, half = np.exp(-2j * np.pi * FREE * dt)[:, None], np.exp(-1j * np.pi * FREE * dt)[:, None]; psi = half * psi
    for j in range(n):
        a = 2 * np.pi * rabi * np.cos(2 * np.pi * f * (t0 + (j + .5) * dt) + phase) * dt; c, s = np.cos(a), -1j * np.sin(a)
        p = psi.reshape(2, 2, -1); p = c * p + s * p[::-1]; p = c * p + s * p[:, ::-1]; psi = free * p.reshape(4, -1)
    return half.conj() * psi, t0 + PULSE


def outcomes(pair, t0, a, b, phase):
    """probabilities of the four pairs of outcomes (rows 00 01 10 11), when electron 1 is turned by a and electron 2 by b before the detectors; one column for each entry of a, b, phase"""
    a, b, phase = np.broadcast_arrays(np.atleast_1d(np.asarray(a, float)), b, phase); psi, t = turn(np.repeat(pair, len(a), 1), 0, a, 0., t0); psi, t = turn(psi, 1, b, phase, t); return np.abs(psi) ** 2


same = lambda p: p[0] + p[3] - p[1] - p[2]


if __name__ == '__main__':
    out = {}; T = 1 / (2 * g.RABI); start = ((W[:, 0] + W[:, 2]) / 2 ** .5)[:, None]; pair = g.drive(start, g.f_when_1, g.RABI, T); q = np.pi / 2; rad = np.radians
    # the clocks of the laboratory: the phase of the second pulse is adjusted, as an experimenter does, until the two outcomes agree best for two turns by 90 degrees
    ph = np.arange(0, 360, 3.); r = same(outcomes(pair, T, q, q, rad(ph))); out['phase'] = pb = float(rad(ph[int(np.argmax(r))])); print('largest agreement for 90 + 90 degrees: %.4f' % r.max())
    # 1. the correlation as a function of the angle between the two directions, for two different directions of the first electron
    deg = np.arange(-90, 271, 10.); out['deg'] = deg.tolist()
    for name, a in (('E0', 0), ('E45', 45)):
        E = same(outcomes(pair, T, rad(a), rad((a + deg + 180) % 360 - 180), pb)); out[name] = E.tolist(); print('first direction %d degrees: largest distance from cos(angle) %.4f' % (a, abs(E - np.cos(rad(deg))).max()))
    # 2. the four pairs of directions of the lecture: 0, 90 degrees at the first station, 45, -45 degrees at the second
    P = outcomes(pair, T, rad([0, 0, 90, 90]), rad([45, -45, 45, -45]), pb).T; keys = ('11', '12', '21', '22'); E = same(P.T); out['P'] = dict(zip(keys, P.tolist())); out['E'] = dict(zip(keys, E.tolist())); out['S'] = float(E[0] + E[1] + E[2] - E[3])
    print('E =', np.round(E, 4).tolist(), ' S = %.4f, share of won trials %.4f' % (out['S'], .5 + out['S'] / 8))
    # 3. what the first station sees alone (its two directions, for each choice of the other station)
    out['alone'] = (P[:, 0] + P[:, 1]).tolist(); print('probability of 0 at the first station alone:', np.round(out['alone'], 4).tolist())
    # 4. outcomes one by one: S after n trials
    rng = np.random.default_rng(3); n = 4000; pick = rng.integers(4, size=n); o = np.array([rng.choice(4, p=P[k] / P[k].sum()) for k in pick]); s = np.where((o == 0) | (o == 3), 1, -1); run = []
    for m in range(60, n + 1, 20): e = [s[:m][pick[:m] == k].mean() for k in range(4)]; run.append([m, float(e[0] + e[1] + e[2] - e[3])])
    out['run'] = run; print('S after %d trials: %.3f' % tuple(run[-1]))
    json.dump(out, open(sys.argv[1], 'w'))
