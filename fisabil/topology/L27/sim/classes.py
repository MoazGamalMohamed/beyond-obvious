"""classes.py : the ten symmetry classes, written once for all programs of Lecture 27.

A gapped one-particle matrix H (zero energy lies in the gap) may obey
  T : T H(k) T^-1 = +H(-k),  T antiunitary, T^2 = +1 or -1   (the film run backwards)
  C : C H(k) C^-1 = -H(-k),  C antiunitary, C^2 = +1 or -1   (particle <-> hole)
  S : S H(k) S^-1 = -H(k),   S unitary,     S^2 = 1           (the chiral symmetry)
T = U_T K and C = U_C K, where K is complex conjugation. The table below lists (T^2, C^2, S); 0 means "absent".
Nothing about topology is written here: the programs find it.
"""
import itertools
import numpy as np

CLASSES = {  # name: (T^2, C^2, S)
    'A': (0, 0, 0), 'AIII': (0, 0, 1),
    'AI': (1, 0, 0), 'BDI': (1, 1, 1), 'D': (0, 1, 0), 'DIII': (-1, 1, 1),
    'AII': (-1, 0, 0), 'CII': (-1, -1, 1), 'C': (0, -1, 0), 'CI': (1, -1, 1)}
REAL = ['AI', 'BDI', 'D', 'DIII', 'AII', 'CII', 'C', 'CI']  # the eight classes round the compass, s = 0 ... 7

P1 = {'I': np.eye(2, dtype=complex), 'X': np.array([[0, 1], [1, 0]], complex),
      'Y': np.array([[0, -1j], [1j, 0]]), 'Z': np.diag([1, -1]).astype(complex)}


def kron(*a):
    m = np.eye(1, dtype=complex)
    for x in a:
        m = np.kron(m, x)
    return m


def mat(word):
    """product of Pauli matrices, 'XY' = sigma_x on the first two-level system, sigma_y on the second"""
    return kron(*[P1[c] for c in word]) if word else np.eye(1, dtype=complex)


def anti(a, b):
    """do two Pauli words anticommute?"""
    return sum(x != y and x != 'I' and y != 'I' for x, y in zip(a, b)) % 2 == 1


def conj(a):
    """sign of a word under complex conjugation: only sigma_y changes"""
    return -1 if a.count('Y') % 2 else 1
