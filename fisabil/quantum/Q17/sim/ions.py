"""ions.py OUT.json : the experiment of Innsbruck, gate after gate: one ion is the counting qubit and is used three times, four ions hold a number from 0 to 15.
Multiplication by 2 with the remainder of 15 is a turn of the four bits, multiplication by 14 is a NOT on each of them; all the other bases are made of these two.
Between the measurements the counting ion is set back to 0 and the next pulse is turned according to the digits that are known. Every digit is random."""
import json, math, sys
import numpy as np
R = {}; h = 2 ** -.5; H = h * np.array([[1, 1], [1, -1]])
TURNS = {1: (0, 0), 2: (1, 0), 4: (2, 0), 8: (3, 0), 14: (0, 1), 13: (1, 1), 11: (2, 1), 7: (3, 1)}     # a = 2^k or -2^k with the remainder of 15


def times(a):
    """the permutation of the sixteen states, made from swaps of ions and NOT gates; 0 and 15 are the same number here, and neither ever appears"""
    k, neg = TURNS[a]; out = np.arange(16)
    for _ in range(k): out = (out << 1 & 15) | out >> 3
    return out ^ 15 if neg else out


for a in TURNS: assert all(times(a)[y] == a * y % 15 for y in range(1, 15))


def run(a, rng, t=3):
    psi = np.zeros((2, 16), complex); psi[0, 1] = 1; known = 0.; m = 0
    for k in range(t):
        psi = H @ psi; new = np.zeros(16, complex); new[times(pow(a, 2 ** (t - 1 - k), 15))] = psi[1]; psi[1] = new * np.exp(-2j * math.pi * known); psi = H @ psi
        p = float((abs(psi[1]) ** 2).sum()); b = int(rng.random() < p); m |= b << k; keep = psi[b] / math.sqrt(p if b else 1 - p); psi = np.zeros((2, 16), complex); psi[0] = keep; known = (known + b / 2) / 2
    return m


rng = np.random.default_rng(3); n = 4000
R['P'] = {a: (np.bincount([run(a, rng) for _ in range(n)], minlength=8) / n).tolist() for a in (2, 7, 8, 11, 13)}
# the published bars of Fig. 3, read from the drawing itself (height over the height 0.25 of the ideal bar)
R['paper'] = {7: [.240, .004, .261, .012, .217, .004, .248, .012]}
m = np.array([[run(7, rng) for _ in range(8)] for _ in range(1500)]); R['eight'] = float(np.isin(m, (2, 6)).any(1).mean())
json.dump(R, open(sys.argv[1], 'w')); print(R)
