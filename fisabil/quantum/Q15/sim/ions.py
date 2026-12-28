"""ions.py: the three beryllium ions of Chiaverini et al., Science 308, 997 (2005). No gate acts between the ions during the transform: an ion is turned, then measured, and the outcome decides how the next ion is turned.
Every game follows one run: the three ions as a density matrix, the pulses, the drawing of the outcome of each ion.
Errors: the published chance that an ion has lost its phase when it is measured (5 % for the first ion, 13 % for the third; 9 % is taken for the second), and the published preparation fidelities (the rest is taken as a random number).
The five states are the ones of Table 1. The measured values are read from Fig. 3 of the paper (about 0.01)."""
import json, sys
import numpy as np
rng = np.random.default_rng(2005); H = np.array([[1, 1], [1, -1]]) / 2 ** .5; phase = lambda t: np.diag([1, np.exp(2j * np.pi * t)])           # t in turns
STATES = {'1': (range(8), .98), '2': ((1, 3, 5, 7), .98), '3': ((1, 3, 4, 6), .90), '4': ((3, 7), .98), '8': ((7,), .99)}; LOST = (.05, .09, .13); RUNS = 5000
MEASURED = {'1': [.87, .02, .03, .01, .04, 0, .02, .01], '2': [.35, 0, .03, .01, .538, 0, .06, .01], '3': [.48, .06, .03, .14, .05, .16, .03, .05], '4': [.21, .01, .17, .01, .25, .01, .34, .02], '8': [.14, .17, .125, .11, .125, .11, .09, .13]}


def one(a, lost):
    """one run: a = amplitudes of the three ions, the first ion is the bit of x with the value 4; returns the number y"""
    a = a.reshape(2, 2, 2).copy(); y = 0
    for i in range(3):
        t = sum(((y >> k) & 1) / 2 ** (i + 1 - k) for k in range(i))                                  # the turn that the earlier outcomes ask for: a number, known before the pulse
        U = H @ phase(t)
        if rng.random() < lost[i] * 1: U = H @ np.diag([1, -1]) @ phase(t) if rng.random() < .5 else U     # the phase is lost: with equal chance turned by half a turn or not
        a = np.moveaxis(np.tensordot(U, a, (1, i)), 0, i); p1 = float((abs(np.take(a, 1, i)) ** 2).sum()); b = int(rng.random() < p1)
        s = [slice(None)] * 3; s[i] = 1 - b; a[tuple(s)] = 0; a /= np.linalg.norm(a); y |= b << i           # the first ion gives the last bit of y
    return y


R = {}
for name, (xs, F) in STATES.items():
    v = np.zeros(8, complex); v[list(xs)] = 1; v /= np.linalg.norm(v); out = {}
    for kind, lost in (('ideal', (0, 0, 0)), ('errors', LOST)):
        c = np.zeros(8)
        for _ in range(RUNS):
            a = v
            if kind == 'errors' and rng.random() > F: a = np.eye(8)[rng.integers(8)].astype(complex)
            c[one(a, lost)] += 1
        out[kind] = (c / RUNS).tolist()
    out['measured'] = MEASURED[name]; R[name] = out; print(name, 'no errors', np.round(out['ideal'], 3), '\n  errors   ', np.round(out['errors'], 3), '\n  measured ', out['measured'])
json.dump({'states': {k: list(v[0]) for k, v in STATES.items()}, 'lost': LOST, 'runs': RUNS, 'results': R}, open(sys.argv[1], 'w'))
