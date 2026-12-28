"""maze.py: a maze of two binary trees whose leaves are joined at random (Childs et al. 2003). The particle moves on every room of the whole maze; nothing is reduced to a line here.
Quantum: i d|psi>/dt = H |psi>, H = g x (1 for two rooms joined by a door, 0 otherwise), g = 1/sqrt(2) as in the paper. The time step is a Taylor series of the exponential.
Random walker: at every step one of the doors of the present room, all with the same probability.
Use: python maze.py OUT.json"""
import json, sys
import numpy as np


def maze(n, rng):
    """rooms and doors: two trees of height n; every leaf has two doors to leaves of the other tree. Room 0 is the entrance, the last one the exit. Returns the doors as pairs, and the column of every room"""
    V = 2 ** (n + 1) - 1; E = [(i, 2 * i + s) for i in range(2 ** n - 1) for s in (1, 2)]; f = 2 * V - 1; E += [(f - a, f - b) for a, b in E]
    left = rng.permutation(np.arange(2 ** n - 1, V)); right = f - rng.permutation(np.arange(2 ** n - 1, V)); k = 2 ** n
    for i in range(k): E += [(left[i], right[i]), (right[i], left[(i + 1) % k])]
    d = np.floor(np.log2(np.arange(V) + 1)).astype(int); return 2 * V, np.array(E), np.concatenate([d, (2 * n + 1 - d)[::-1]])


def quantum(n, rng, T, dt=.1):
    """probability of the exit at the times 0, dt, ..., T, and the probability of every column"""
    V, E, col = maze(n, rng); a, b = np.concatenate([E[:, 0], E[:, 1]]), np.concatenate([E[:, 1], E[:, 0]]); g = 1 / np.sqrt(2)
    H = lambda p: g * (np.bincount(a, p.real[b], V) + 1j * np.bincount(a, p.imag[b], V)); s = np.zeros(V, complex); s[0] = 1; P, C = [0.], [np.bincount(col, abs(s) ** 2, 2 * n + 2)]
    for _ in range(int(round(T / dt))):
        t = s.copy()
        for j in range(1, 13): t = -1j * dt / j * H(t); s = s + t
        P.append(float(abs(s[-1]) ** 2)); C.append(np.bincount(col, abs(s) ** 2, 2 * n + 2))
    return P, C


def walker(n, runs, steps, rng):
    """share of the random walkers that reach the exit within the steps. Only the column matters for them: the doors forward and backward are counted from the maze"""
    c = np.zeros(runs, int); done = np.zeros(runs, bool)
    for _ in range(steps):
        r = rng.random(runs); f = np.where(c == 0, 1., np.where(c <= n, 2 / 3, 1 / 3)); c = np.where(done, c, c + np.where(r < f, 1, -1)); done |= c == 2 * n + 1
    return float(done.mean())


if __name__ == '__main__':
    rng = np.random.default_rng(3); R = {'peak': [], 'walker': []}
    for n in range(2, 13):
        P, C = quantum(n, rng, 1.0 * n + 5); k = int(np.argmax(P)); R['peak'].append([n, k * .1, P[k]])
        if n == 8: R['cols8'] = [np.round(c, 5).tolist() for c in C[::5]]; R['exit8'] = P
        R['walker'].append([n, walker(n, 400000, 4 * n, rng)]); print(n, 'rooms', 2 ** (n + 2) - 2, 'quantum: best time', round(k * .1, 1), 'probability', round(P[k], 4), 'random walkers after 4n steps', R['walker'][-1][1], flush=True)
    json.dump(R, open(sys.argv[1], 'w'))
