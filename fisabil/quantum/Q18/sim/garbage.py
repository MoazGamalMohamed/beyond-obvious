"""garbage.py OUT.json : what happens when the work qubits are not cleaned.
For every value x of the counting register the program follows the ordinary bits of the circuit: the number y, and every bit that is left behind. Two values of x can interfere
only if the machine ends in the same state for both. So the probabilities of the outcomes are the Fourier transforms of the groups of x with the same final state, added up.
No formula of the lecture is used."""
import json, math, sys
import numpy as np


def left(a, N, x, t, clean):
    """runs the multiplications chosen by the bits of x; returns the number and the bits left in the work qubits"""
    n = N.bit_length(); y = 1; junk = []
    for k in range(t):
        c = x >> k & 1; ak = pow(a, 2 ** k, N)
        for v0, reg in ((ak, 'forward'), (-pow(ak, -1, N), 'back')):
            b = 0 if reg == 'forward' else (y * pow(ak, -1, N) % N if c else 0); src = y
            for i in range(n):
                v = v0 * 2 ** i % N if c and src >> i & 1 else 0; below = b + v < N; b = (b + v) % N
                if 'compare' not in clean: junk.append(below)
            if reg == 'forward':
                if c: old, y = y, b
                else: old = 0
                if 'product' not in clean: junk.append(old); break                                      # the old number stays in the second register
    return y, tuple(junk)


def outcomes(a, N, t, clean):
    M = 1 << t; g = {}
    for x in range(M): g.setdefault(left(a, N, x, t, clean), []).append(x)
    P = np.zeros(M)
    for xs in g.values(): v = np.zeros(M); v[xs] = 1; P += abs(np.fft.fft(v)) ** 2 / M ** 2
    return P, len(g)


R = {}; ALL = ('compare', 'product')
for key, a, N, t in (('15', 7, 15, 3), ('21', 2, 21, 9)):
    for name, clean in (('clean', ALL), ('compare', ('product',)), ('product', ('compare',))):
        P, k = outcomes(a, N, t, clean); R[f'{key} {name}'] = {'P': P.tolist(), 'groups': k}; q = np.round(P[:8], 4) if t == 3 else [round(float(P[m]), 4) for m in (0, 85, 171, 256, 341, 427)]; print(key, name, 'final states', k, q, 'largest', round(float(P.max()), 5))
json.dump(R, open(sys.argv[1], 'w'))
