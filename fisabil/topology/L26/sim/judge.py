"""judge.py OUT.json : the statements of step five of Lecture 26, each tested with matrices that know nothing of its proof

list    a state of six halves is a list of three pairs with signs; the parity of two halves from different pairs is read: chance one half, and the two pairs and signs afterwards
round   a half travels round k others and meets itself: overlap of the state with the one that did not travel (what an interferometer sees), for both parities of the first pair inside
again   the helpers came back with the wrong parity: one more reading of (2, 3) and of (3, 4) gives the same exchange, whatever the readings say
magic   an eighth of a turn from a magic state, one reading of the common parity of two bits, one reading of the second bit and at most one exchange
far     the turn R = (45 degrees about x) after (45 degrees about z): its angle, its distance from the 24 turns of the braids, and the farthest turn found by climbing from random ones"""
import json, sys
from itertools import product
import numpy as np

X, Y, Z, I2 = np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]).astype(complex), np.eye(2); rng = np.random.default_rng(26); R = {}


def halves(n):
    """2 n halves as matrices of n lamps (Jordan and Wigner)"""
    g = [None]
    for k in range(n):
        for P in (X, Y):
            M = np.eye(1)
            for j in range(n): M = np.kron(M, Z if j < k else P if j == k else I2)
            g.append(M)
    return g


par = lambda g, a, b: -1j * g[a] @ g[b]                                                      # parity of the pair (a, b)
part = lambda g, a, b, s: (np.eye(len(g[1])) + s * par(g, a, b)) / 2                         # what a reading with the result s leaves


def density(g, pairs, signs):
    M = np.eye(len(g[1]))
    for (a, b), s in zip(pairs, signs): M = M @ part(g, a, b, s)
    return M


g, worst, n = halves(3), 0., 0
for _ in range(300):
    q = [int(v) for v in rng.permutation(np.arange(1, 7))]; pairs = [q[:2], q[2:4], q[4:]]; s = [int(v) for v in rng.choice([1, -1], 3)]; M = density(g, pairs, s); (a, c), (b, d) = pairs[:2]
    for r in (1, -1):
        N = part(g, a, b, r) @ M @ part(g, a, b, r); w = np.trace(N).real; N = N / w; e = lambda x, y: np.trace(N @ par(g, x, y)).real; n += 1
        worst = max(worst, abs(w - .5), abs(e(a, b) - r), abs(e(c, d) + r * s[0] * s[1]), abs(e(*pairs[2]) - s[2]))
R['list'] = dict(cases=n, worst=float(worst)); print('list: %d readings, largest deviation from the rule %.1e' % (n, worst))

g = halves(4); R['round'] = []
for k, sg in product(range(1, 5), (1, -1)):
    psi = np.linalg.eigh(density(g, [(1, 2), (3, 4), (5, 6), (7, 8)], [1, sg, 1, 1]))[1][:, -1]; W = np.eye(16)
    for b in range(3, 3 + k): W = g[1] @ g[b] @ W
    v = np.vdot(psi, W @ psi); R['round'].append([k, sg, float(v.real), float(v.imag)]); print('round %d halves, parity of the first pair inside %+d: overlap %+.3f %+.3f i' % (k, sg, v.real, v.imag))

g, bad = halves(2), 0.
for s0, s2, s3 in product((1, -1), repeat=3):
    A, B = part(g, 3, 4, s0) @ part(g, 2, 3, s3) @ part(g, 3, 4, -s0) @ part(g, 2, 3, s2), part(g, 3, 4, s0) @ part(g, 2, 3, s2); c = np.vdot(B, A) / np.vdot(B, B); bad = max(bad, abs(A - c * B).max(), abs(abs(c) - .5))
R['again'] = float(bad); print('repeated readings: deviation %.1e' % bad)

T, U1, H = np.diag([np.exp(1j * np.pi / 8), np.exp(-1j * np.pi / 8)]), np.diag([np.exp(1j * np.pi / 4), np.exp(-1j * np.pi / 4)]), np.array([[1, 1], [1, -1]]) / 2 ** .5; A, bad = T @ H[0], 0.
for _ in range(200):
    v = rng.normal(size=2) + 1j * rng.normal(size=2); v /= np.linalg.norm(v)
    for s, x in product((1, -1), repeat=2):
        o = np.kron(I2, H[0 if x == 1 else 1].reshape(1, 2)) @ (np.eye(4) + s * np.kron(Z, Z)) @ np.kron(v, A); o = (U1 if s == -1 else I2) @ o; o = (Z if x == -1 else I2) @ o; bad = max(bad, 1 - abs(np.vdot(T @ v, o)) / np.linalg.norm(o))
R['magic'] = float(bad); print('eighth of a turn by a magic state: largest loss of overlap %.1e' % bad)


def mul(a, b): (w, x, y, z), (W, P, Q, S) = a, b; return np.array([w * W - x * P - y * Q - z * S, w * P + x * W + y * S - z * Q, w * Q - x * S + y * W + z * P, w * S + x * Q - y * P + z * W])


c = 2 ** -.5; G = [np.array([1., 0, 0, 0])]; i = 0
while i < len(G):
    for h in (np.array([c, c, 0, 0]), np.array([c, 0, 0, c])):
        q = mul(h, G[i])
        if all(abs(abs(q @ p) - 1) > 1e-9 for p in G): G.append(q)
    i += 1
G, a = np.array(G), np.pi / 8; turn = mul(np.array([np.cos(a), np.sin(a), 0, 0]), np.array([np.cos(a), 0, 0, np.sin(a)])); away = lambda q: 2 * np.degrees(np.arccos(min(1., abs(G @ q).max())))
P = rng.normal(size=(100000, 4)); P /= np.linalg.norm(P, axis=1)[:, None]; q, s = P[abs(P @ G.T).max(1).argmin()], .05
for k in range(12000):
    p = q + s * rng.normal(size=4); p /= np.linalg.norm(p)
    if abs(G @ p).max() < abs(G @ q).max(): q = p
    elif k % 150 == 149: s *= .8
R['far'] = dict(turns=len(G), angle=float(2 * np.degrees(np.arccos(turn[0]))), away=away(turn), farthest=away(q), formula=float(2 * np.degrees(np.arccos((2 + 2 ** .5) / 4)))); print('far:', {k: round(v, 5) for k, v in R['far'].items()})
json.dump(R, open(sys.argv[1], 'w'))
