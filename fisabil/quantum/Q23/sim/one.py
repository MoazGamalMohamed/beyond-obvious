"""one.py OUT.json: one qubit. (1) the same gate again and again, or random gates: how the error grows. (2) Randomized benchmarking with a bad detector, beside the error computed directly from its definition.
Every state is followed gate by gate as a density matrix written as a Bloch vector v -> M v + c. No decay formula is used: the points are averages over random sequences and binomial counts."""
import json, sys
import numpy as np
from scipy.optimize import curve_fit
R = np.random.default_rng(23)
def rot(ax, t):
    a = np.array(ax, float) / np.linalg.norm(ax); K = np.array([[0, -a[2], a[1]], [a[2], 0, -a[0]], [-a[1], a[0], 0]])
    return np.eye(3) + np.sin(t) * K + (1 - np.cos(t)) * K @ K
# the 24 gates: every rotation made of quarter turns about x and y
G = [np.eye(3)]; Q = [np.round(rot(a, s * np.pi / 2)) for a in ([1, 0, 0], [0, 1, 0]) for s in (1, -1)]
for g in G:
    for q in Q:
        n = np.round(q @ g)
        if not any(np.array_equal(n, h) for h in G): G.append(n)
G = np.array(G); assert len(G) == 24
find = {tuple(g.ravel().astype(int)): i for i, g in enumerate(G)}; MUL = np.array([[find[tuple(np.round(a @ b).ravel().astype(int))] for b in G] for a in G]); INV = np.array([find[tuple(np.round(g.T).ravel().astype(int))] for g in G])
def decay(t, T1, T2): return np.diag([np.exp(-t / T2)] * 2 + [np.exp(-t / T1)]), np.array([0, 0, 1 - np.exp(-t / T1)])
def error(M, c):
    """the definition: start from many states on the sphere, compare with the state that we wanted, average"""
    u = R.normal(size=(200000, 3)); u /= np.linalg.norm(u, axis=1)[:, None]; return float(np.mean((1 - np.einsum('ij,ij->i', u, u @ M.T + c)) / 2))
def bench(E, lengths, k, shots, up, down):
    """E = (M, c): what goes wrong after each gate. up = P(says 1 | 0), down = P(says 0 | 1). Returns the share of the expected result."""
    M, c = E; out = []
    for m in lengths:
        g = R.integers(0, 24, size=(k, m)); v = np.tile([0., 0., 1.], (k, 1)); tot = np.zeros(k, int)
        for j in range(m): v = np.einsum('kab,kb->ka', G[g[:, j]], v) @ M.T + c; tot = MUL[g[:, j], tot]
        flip = R.integers(0, 2, k); last = np.einsum('kab,kb->ka', G[INV[tot]], v) @ M.T + c; last = np.where(flip[:, None] > 0, last * [1, -1, -1], last)      # the expected result is 0 or 1 at random
        P0 = (1 + last[:, 2]) / 2; says0 = P0 * (1 - up) + (1 - P0) * down; good = np.where(flip > 0, 1 - says0, says0); out.append(R.binomial(shots, np.clip(good, 0, 1)) / shots)
    return np.array(out)
D = {}
# 1: the same gate or random gates; the error of each is an angle of one degree too much about x
th = np.radians(1); X = rot([1, 0, 0], th); ms = np.unique(np.round(np.geomspace(1, 180, 26)).astype(int)); same = []; rnd = []
for m in ms: same.append((1 - (np.linalg.matrix_power(X, m) @ [0, 0, 1])[2]) / 2)
rnd = 1 - bench((X, np.zeros(3)), ms, 4000, 10**6, 0, 0).mean(1)
D['grow'] = dict(m=ms.tolist(), same=same, random=rnd.tolist(), r=error(X, np.zeros(3)))
# paths of one run: the total rotation error, straight or wandering
w = []
for s in range(3):
    e = np.eye(3); T = np.eye(3); P = [[0, 0, 0]]
    for j in range(60):
        g = G[R.integers(24)]; T = g @ T; e = T.T @ X @ T @ e; a = np.array([e[2, 1] - e[1, 2], e[0, 2] - e[2, 0], e[1, 0] - e[0, 1]]) / 2; P.append((a / np.radians(1)).round(3).tolist())
    w.append(P)
D['walk'] = w
# 2: benchmarking of five kinds of error, with a detector that is wrong in 3 and 7 of a hundred
M1, c1 = decay(.05, 12, 23); z = np.zeros(3)
KIND = {'angle': (rot([1, 0, 0], np.radians(6)), z), 'phase': (rot([0, 0, 1], np.radians(8)), z), 'relax': decay(.15, 12, 20), 'loss': (np.diag([.99] * 3), z), 'all': ((lambda M, c: (rot([1, 1, 0], np.radians(5)) @ M, rot([1, 1, 0], np.radians(5)) @ c))(*decay(.1, 12, 15)))}
L = [1, 5, 10, 20, 35, 50, 75, 100, 150, 200, 300, 400, 600, 900]; f = lambda m, A, p, B: A * p ** m + B; D['bench'] = {'m': L}
for n, E in KIND.items():
    y = bench(E, L, 1000, 200, .03, .07); q, cv = curve_fit(f, L, y.mean(1), [.45, .99, .5], sigma=y.std(1) / 1000 ** .5 + 1e-4); r = (1 - q[1]) / 2
    D['bench'][n] = dict(y=y.mean(1).tolist(), dev=(y.std(1) / 1000 ** .5).tolist(), some=y[:, :12].tolist(), A=q[0], p=q[1], B=q[2], r=r, dr=float(cv[1, 1] ** .5 / 2), direct=error(*E)); print(n, 'benchmark %.5f +- %.5f, definition %.5f' % (r, cv[1, 1] ** .5 / 2, D['bench'][n]['direct']), 'A %.3f B %.3f' % (q[0], q[2]))
# the same error, three detectors
D['detector'] = []
for u, d in ((0, 0), (.03, .07), (.15, .25)):
    y = bench(KIND['all'], L, 1000, 200, u, d).mean(1); q, _ = curve_fit(f, L, y, [.4, .99, .5]); D['detector'].append(dict(up=u, down=d, y=y.tolist(), A=q[0], p=q[1], B=q[2], r=(1 - q[1]) / 2)); print('detector', u, d, 'r %.5f' % ((1 - q[1]) / 2))
json.dump(D, open(sys.argv[1], 'w')); print('24 gates;', 'r of one degree %.3e' % D['grow']['r'], 'after 100: same', same[list(ms).index(min(ms, key=lambda x: abs(x - 100)))])
