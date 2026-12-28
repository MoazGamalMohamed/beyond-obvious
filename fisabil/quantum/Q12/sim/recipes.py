"""recipes.py: what a source of qubits lets us learn, if we do not know which state it sends each time.
(1) Four sources are measured along x, y and z, qubit after qubit: "0 or 1 by a coin", "plus or minus by a coin", "any direction at random", and the known state plus. Only the frequencies are kept.
(2) One half of an entangled pair cos(g)|00> + sin(g)|11> is measured, while the other half is measured in one of two directions or not at all: does this change what the first half shows?
(3) Two copies of the same qubit are measured together: how often is the pair found in the state (|01> - |10>)/sqrt2?
Every result is one random draw from the squares of amplitudes of a STATE VECTOR. No density matrix and no formula of the lecture is used."""
import json, sys
import numpy as np
rng = np.random.default_rng(12); R = {}; N = 40000; h = 2 ** -.5; AX = {'x': np.array([[h, h], [h, -h]], complex), 'y': np.array([[h, -1j * h], [h, 1j * h]], complex), 'z': np.eye(2, dtype=complex)}      # rows: <plus|, <minus| of each direction


def look(states, B):
    """+1 or -1 for each state vector, measured in the direction with the rows B"""
    return np.where(rng.random(len(states)) < abs(states @ B[0]) ** 2, 1, -1)


def any_direction(n): v = rng.normal(size=(n, 2)) + 1j * rng.normal(size=(n, 2)); return v / np.linalg.norm(v, axis=1)[:, None]


K = {'zero': [1, 0], 'one': [0, 1], 'plus': [h, h], 'minus': [h, -h]}; K = {k: np.array(v, complex) for k, v in K.items()}
S = {'coin01': lambda n: np.where(rng.random(n)[:, None] < .5, K['zero'], K['one']), 'coinpm': lambda n: np.where(rng.random(n)[:, None] < .5, K['plus'], K['minus']), 'any': any_direction, 'plus': lambda n: np.tile(K['plus'], (n, 1))}
R['sources'] = {s: {a: float(look(f(N), B).mean()) for a, B in AX.items()} for s, f in S.items()}; print(R['sources'])


def pairs(state, n, B1, B2):
    """draws of the two results of a pair: probabilities are the squares of the amplitudes in the measured directions"""
    a = (B1 @ state.reshape(2, 2) @ B2.T).ravel(); r = rng.choice(4, n, p=abs(a) ** 2 / np.sum(abs(a) ** 2)); return 1 - 2 * (r // 2), 1 - 2 * (r % 2)


R['half'] = []
for g in np.radians([0, 10, 20, 30, 45]):
    st = np.array([np.cos(g), 0, 0, np.sin(g)], complex); row = {'g': float(np.degrees(g))}
    for other in 'xz': row[other] = {a: float(pairs(st, N, AX[a], AX[other])[0].mean()) for a in AX}
    R['half'].append(row)
print(R['half'])
# two copies: each copy is one half of its own pair; the two halves that we hold are measured in the four Bell states, the other halves are lost
bell = np.array([[1, 0, 0, 1], [1, 0, 0, -1], [0, 1, 1, 0], [0, 1, -1, 0]], complex) * h; R['twins'] = []
for g in np.radians([0, 5, 10, 15, 20, 25, 30, 35, 40, 45]):
    p = np.array([[np.cos(g), 0], [0, np.sin(g)]], complex); full = np.einsum('ae,bf->abef', p, p).reshape(4, 4); amp = bell.conj() @ full; prob = (abs(amp) ** 2).sum(1)      # a sum over the four results of the lost halves
    n = rng.multinomial(N, prob / prob.sum()); R['twins'].append([float(np.degrees(g)), float(n[3] / N), float(np.sqrt(max(n[3], 1)) / N)])
print(R['twins']); json.dump(R, open(sys.argv[1], 'w'))
