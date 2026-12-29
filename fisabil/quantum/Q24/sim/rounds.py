"""rounds.py OUT.json : the code used again and again, with helpers that also make mistakes. Only flips: every qubit is a bit that is flipped or not.
   scan     n = 3, 5, 7, 9 qubits, n rounds; in every round each qubit is flipped with probability p and each helper is read wrongly with the same p. How often is the stored bit lost?
   life     n = 3, 5, 9 and p = 0.02: the loss after 1, 2, 4 ... rounds; and one bare qubit
   believe  the same with n = 3 if every single outcome is believed at once
   chip     the chain of nine qubits of Kelly et al., Nature 519, 66 (2015), with the error of every step from Table S1 of their supplement: two-qubit gate 1 %, one-qubit gate 0.1 %, 0.05 % for 20 ns of waiting, start 2.5 %, reading 1.5 % and 3 %; eight rounds
The decoder follows all 2^n sets of flipped qubits and keeps, for each, the smallest number of mistakes that explains the outcomes so far."""
import json, sys, time
import numpy as np
t0 = time.time(); g = np.random.default_rng(7); R = {}
def decode(b, last, wd, wm):
    """b (shots, rounds, n-1): parities as read; last (shots, n-1): parities of the final reading of all qubits. Returns the most likely set of flipped qubits"""
    N, T, k = b.shape; n = k + 1; E = np.arange(2 ** n); bits = (E[:, None] >> np.arange(n)) & 1; par = bits[:, 1:] ^ bits[:, :-1]; code = par @ (1 << np.arange(k)); C = np.full((N, 2 ** n), 1e6, np.float32); C[:, 0] = 0
    ham = np.array([bin(x).count('1') for x in range(2 ** k)], np.float32); s = b @ (1 << np.arange(k)); z = last @ (1 << np.arange(k))
    def spread():
        for j in range(n): D = C[:, E ^ (1 << j)] + wd; np.minimum(C, D, out=C)
    for t in range(T): spread(); C[:] += wm * ham[code[None, :] ^ s[:, t, None]]
    spread(); C[code[None, :] != z[:, None]] = 1e6; return bits[C.argmin(1)]
def play(n, T, p, q, N):
    e = np.cumsum(g.random((N, T, n)) < p, 1) % 2; b = (e[:, :, 1:] ^ e[:, :, :-1]) ^ (g.random((N, T, n - 1)) < q); f = e[:, -1]; r = decode(b, f[:, 1:] ^ f[:, :-1], 1., np.log((1 - q) / q) / np.log((1 - p) / p) if 0 < q < .5 and p < .5 else 1.); return float((r != f).any(1).mean())
P = (.01, .02, .03, .05, .07, .09, .11, .13, .15); R['scan'] = {n: [[p, play(n, n, p, p, 100000 if n < 7 else 20000 if n < 9 else 8000)] for p in P] for n in (3, 5, 7, 9)}
T = (1, 2, 4, 8, 16, 32); R['life'] = {n: [[t, play(n, t, .02, .02, 40000 if n < 9 else 6000)] for t in T] for n in (3, 5, 9)}
R['life'][1] = [[t, float(((g.random((200000, t)) < .02).sum(1) % 2).mean())] for t in T]
def naive(T, p, N=100000):
    e = np.zeros((N, 3), int)
    for _ in range(T): e ^= g.random((N, 3)) < p; a = e[:, 0] ^ e[:, 1] ^ (g.random(N) < p); b = e[:, 1] ^ e[:, 2] ^ (g.random(N) < p); e[:, 0] ^= a & (1 - b); e[:, 1] ^= a & b; e[:, 2] ^= (1 - a) & b
    return float((e.sum(1) > 1).mean())
R['believe'] = [[t, naive(t, .02)] for t in T]
def chip(n, N, T=8, cz=.01, x=.001, idle=.0005, init=.025, rm=.015, rd=.03, wait=33):
    e = (g.random((N, n)) < init).astype(int); m0 = (g.random((N, n - 1)) < init).astype(int); state = m0.copy(); seen = np.zeros((N, n - 1), int); B = []
    for _ in range(T):
        for side in (0, 1):                                                     # the helper meets its left neighbour, then its right one; an error of the gate is one of 15 pairs of I, X, Y, Z
            d = slice(0, n - 1) if side == 0 else slice(1, n); state ^= e[:, d]; k = np.where(g.random((N, n - 1)) < cz, g.integers(1, 16, (N, n - 1)), 0); e[:, d] ^= np.isin(k >> 2, (1, 2)); state ^= np.isin(k & 3, (1, 2))
        state ^= g.random((N, n - 1)) < 2 * x * 2 / 3; m = state ^ (g.random((N, n - 1)) < rm); B.append(m ^ seen); seen = m
        e ^= g.random((N, n)) < wait * idle * 2 / 3 + x * 2 / 3; state ^= g.random((N, n - 1)) < wait * idle * 2 / 3
    f = e ^ (g.random((N, n)) < rd); r = decode(np.stack(B, 1), f[:, 1:] ^ f[:, :-1], 1., .9); return float((r != f).any(1).mean())
R['chip'] = {'five': chip(3, 200000), 'nine': chip(5, 100000)}
json.dump(R, open(sys.argv[1], 'w')); print('%.0f s' % (time.time() - t0)); [print(k, v) for k, v in R.items()]
