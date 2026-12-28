#!/usr/bin/env python3
"""Lecture 5, test 2: thousands of random states of two qubits.

For every state the program does what a laboratory would do: it turns ONE qubit (three settings), measures it alone, and gets the three components of its Bloch vector.
It then finds, by trying (alternating search), the product state that is closest to the given state. Neither step uses the determinant.
Only at the end these numbers are compared with C = 2|a00 a11 - a01 a10|:
      length of the Bloch vector = sqrt(1 - C^2),      closest product state: overlap squared = (1 + sqrt(1 - C^2))/2,      density of C over random states: 3 C sqrt(1 - C^2).
      python3 tables.py OUT.json        about 10 seconds"""
import json, sys
import numpy as np

rng = np.random.default_rng(5); M = 1000000                                 # states for the histogram; the first 2000 are also measured
r2 = 1 / np.sqrt(2); H = r2 * np.array([[1, 1], [1, -1]], complex); Sd = np.diag([1, -1j])
TURN = dict(x=H, y=H @ Sd, z=np.eye(2))                                      # the turn that brings the direction x, y or z to the axis of the detector
a = rng.normal(size=(M, 2, 2)) + 1j * rng.normal(size=(M, 2, 2)); a /= np.sqrt((abs(a) ** 2).sum((1, 2)))[:, None, None]

def bloch(t, which):
    """the Bloch vector of one qubit of the pair: turn it, then (chance of 0) - (chance of 1), whatever the other qubit shows"""
    v = []
    for g in TURN.values():
        b = g @ t if which == 0 else t @ g.T                                  # a gate on the first qubit mixes the rows, a gate on the second mixes the columns
        p = (abs(b) ** 2).sum(axis=1 - which); v.append(p[0] - p[1])
    return np.array(v)
def closest(t):
    """the largest overlap squared with a product state u x w: keep u and take the best w, then keep w and take the best u, again and again"""
    best = 0
    for _ in range(3):
        u = rng.normal(size=2) + 1j * rng.normal(size=2); u /= np.linalg.norm(u)
        for _ in range(400): w = u.conj() @ t; w /= np.linalg.norm(w); u = t @ w.conj(); q = np.linalg.norm(u); u /= q
        best = max(best, q * q)
    return best

if __name__ == '__main__':
    C = 2 * abs(a[:, 0, 0] * a[:, 1, 1] - a[:, 0, 1] * a[:, 1, 0]); n = 2000
    r = np.array([[np.linalg.norm(bloch(t, 0)), np.linalg.norm(bloch(t, 1))] for t in a[:n]]); near = np.array([closest(t) for t in a[:300]])
    print(f'{n} states: largest |r^2 + C^2 - 1| = {abs(r[:, 0] ** 2 + C[:n] ** 2 - 1).max():.1e}, largest difference between the two lengths = {abs(r[:, 0] - r[:, 1]).max():.1e}')
    print(f'300 states: closest product state, largest difference from (1 + r)/2 = {abs(near - (1 + np.sqrt(1 - C[:300] ** 2)) / 2).max():.1e}')
    h, e = np.histogram(C, 40, (0, 1)); F = 1 - (1 - e * e) ** 1.5; law = M * np.diff(F); err = (h - law) / np.sqrt(law)                    # F: the part of all states with a smaller C
    print(f'{M} states: mean of C = {C.mean():.4f} (law {3 * np.pi / 16:.4f}), smallest C = {C.min():.4f}, states with C < 0.01: {(C < .01).sum()} (law {M * (1 - (1 - 1e-4) ** 1.5):.0f}), C = 0 exactly: {(C == 0).sum()}')
    print(f'histogram, 40 columns: chi^2 = {(err ** 2).sum():.0f} (40 +- 9 expected), largest difference {abs(err).max():.1f} times the chance error')
    json.dump(dict(C=[round(float(c), 4) for c in C[:n]], r=[round(float(q), 4) for q in r[:, 0]], hist=[round(float(q) * 40 / M, 4) for q in h], n=M, mean=float(C.mean()), smallest=float(C.min())), open(sys.argv[1], 'w'))
