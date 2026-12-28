"""pe.py: phase estimation, followed gate by gate.
A random 4 x 4 unitary U stands for the unknown gate. The circuit gets only U and a start state; the true phases come from a numerical diagonalisation and are used only to judge the outcome.
(1) the full circuit: t counting qubits, Hadamard gates, controlled U^(2^k), inverse Fourier transform from its gates; (2) the version with a single counting qubit that is measured, reset and used again, all 2^t branches;
(3) a start state that is a superposition of two eigenstates: how often does each phase appear, and what state is left? (4) extra counting qubits. No formula of the lecture is used here."""
import json, sys
import numpy as np
from scipy.stats import unitary_group
rng = np.random.default_rng(16); R = {}
had = np.array([[1, 1], [1, -1]]) / 2 ** .5


def full(U, u, t):
    """returns the amplitudes [outcome y, system]"""
    a = np.zeros((2,) * t + (len(u),), complex); a[(0,) * t] = u
    for i in range(t): a = np.moveaxis(np.tensordot(had, a, (1, i)), 0, i)
    W = U.copy()
    for i in range(t - 1, -1, -1):                                       # the last counting qubit controls U, the one before it U^2, then U^4 ...
        s = [slice(None)] * (t + 1); s[i] = 1; a[tuple(s)] = a[tuple(s)] @ W.T; W = W @ W
    # the counting register now holds a running phase in x: first qubit = largest value of x. The inverse transform leaves the last bit of y on the first qubit
    for i in range(t):                                                   # read x -> y, from the qubit with the largest x: it holds the last bit of y
        for j in range(i): s = [slice(None)] * (t + 1); s[i] = s[j] = 1; a[tuple(s)] *= np.exp(-2j * np.pi / 2 ** (i - j + 1))
        a = np.moveaxis(np.tensordot(had, a, (1, i)), 0, i)
    return a.transpose(tuple(range(t - 1, -1, -1)) + (t,)).reshape(2 ** t, -1)


def single(U, u, t):
    """one counting qubit, used t times: the largest power first; before each reading the arrow is turned back by the bits that are already known. All branches are followed"""
    P = [U]
    for _ in range(t - 1): P.append(P[-1] @ P[-1])
    B = [((), u.astype(complex))]
    for k in range(t - 1, -1, -1):
        new = []
        for bits, s in B:
            back = sum(b / 2 ** (len(bits) - i + 1) for i, b in enumerate(bits))             # known bits, the last one read stands at 1/4
            zero, one = s / 2 ** .5, np.exp(-2j * np.pi * back) * (P[k] @ s) / 2 ** .5
            new += [(bits + (0,), (zero + one) / 2 ** .5), (bits + (1,), (zero - one) / 2 ** .5)]
        B = new
    out = np.zeros((2 ** t, len(u)), complex)
    for bits, s in B: out[sum(b << i for i, b in enumerate(bits))] = s                       # the first bit read is the last digit
    return out


def eig(U): w, V = np.linalg.eig(U); return (np.angle(w) / 2 / np.pi) % 1, V
prob = lambda a: (abs(a) ** 2).sum(1)
dist = lambda a, b: abs((a - b + .5) % 1 - .5)

d = 0
for t in range(1, 9):
    for _ in range(5): U = unitary_group.rvs(4, random_state=rng); u = rng.normal(size=4) + 1j * rng.normal(size=4); u /= np.linalg.norm(u); d = max(d, abs(full(U, u, t) - single(U, u, t)).max())
R['single_against_full'] = float(d); print('one qubit against the full circuit, largest difference', d)
D = np.diag(np.exp(2j * np.pi * np.array([5 / 8, .3]))); R['fits'] = prob(full(D, np.array([1, 0]), 3)).round(9).tolist(); print('5/8 with three bits', R['fits'])
R['not'] = prob(full(D, np.array([0, 1]), 4)).round(6).tolist(); print('0.3 with four bits', R['not'])
t = 7; q, w = [], []
for _ in range(400):
    U = unitary_group.rvs(4, random_state=rng); f, V = eig(U); p = prob(full(U, V[:, 0], t)); e = dist(np.arange(2 ** t) / 2 ** t, f[0]); o = np.argsort(e); q.append(p[o[0]]); w.append(p[o[:2]].sum())
R['nearest'] = {'mean': float(np.mean(q)), 'min': float(min(q)), 'two_mean': float(np.mean(w)), 'two_min': float(min(w))}; print('nearest outcome', R['nearest'])
R['extra'] = []; n = 4                                                   # wanted: phase correct within 1/2^n of a turn
for extra in range(0, 6):
    q = []
    for _ in range(150): U = unitary_group.rvs(4, random_state=rng); f, V = eig(U); p = prob(full(U, V[:, 0], n + extra)); q.append(1 - p[dist(np.arange(2 ** (n + extra)) / 2 ** (n + extra), f[0]) <= 1 / 2 ** n].sum())
    R['extra'].append([extra, float(np.mean(q)), float(max(q))])
print('extra qubits, chance of an error above 1/2^n: mean, worst', R['extra'])
U = unitary_group.rvs(4, random_state=rng); f, V = eig(U); c = np.array([.8, .6]); a = full(U, V[:, :2] @ c / np.linalg.norm(V[:, :2] @ c), 9); p = prob(a); near = [dist(np.arange(512) / 512, f[i]) < .03 for i in (0, 1)]
left = [float(sum(abs(V[:, i].conj() @ a[y]) ** 2 for y in np.where(m)[0]) / p[m].sum()) for i, m in enumerate(near)]
R['two'] = {'phases': f[:2].tolist(), 'weights': [float(p[m].sum()) for m in near], 'state_left': left}; print('superposition of two eigenstates', R['two'])
json.dump(R, open(sys.argv[1], 'w'))
