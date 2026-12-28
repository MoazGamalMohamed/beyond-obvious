"""words.py: every rotation that H, S and T can make, listed by the number of T gates, and how close the list comes to a rotation chosen at random.
A rotation of the sphere is kept as four numbers (cos(d/2), sin(d/2) times the axis); the two signs mean the same rotation.
Nothing here knows the formula 24 (3 2^t - 2), the law of three T gates per halving of the error, or any normal form: new products are compared with all the old ones."""
import numpy as np
from scipy.spatial import cKDTree


def mul(a, b):
    """first b, then a"""
    a0, a1, a2, a3 = np.moveaxis(np.asarray(a), -1, 0); b0, b1, b2, b3 = np.moveaxis(np.asarray(b), -1, 0)
    return np.stack([a0 * b0 - a1 * b1 - a2 * b2 - a3 * b3, a0 * b1 + a1 * b0 + a2 * b3 - a3 * b2, a0 * b2 - a1 * b3 + a2 * b0 + a3 * b1, a0 * b3 + a1 * b2 - a2 * b1 + a3 * b0], -1)


def turn(axis, d): return np.array([np.cos(d / 2), *(np.sin(d / 2) * np.asarray(axis, float))])


def inv(a): return a * np.array([1, -1, -1, -1])


def angle(a, b):
    """the angle of the turn that is left between two rotations: the error, in radians"""
    d = mul(inv(np.asarray(a)), b); return 2 * np.arctan2(np.linalg.norm(d[..., 1:], axis=-1), np.abs(d[..., 0]))


h = 2 ** -.5; H, S, T = turn([h, 0, h], np.pi), turn([0, 0, 1], np.pi / 2), turn([0, 0, 1], np.pi / 4)


def key(q):
    """one row of whole numbers for each rotation, the same for q and -q"""
    k = np.round(q * 1e8).astype(np.int64); j = (k != 0).argmax(1); s = np.sign(k[np.arange(len(k)), j]); return k * s[:, None]


def unique(q): return q[np.unique(key(q), axis=0, return_index=True)[1]]


def closure(gates):
    """all products of the gates, until nothing new comes out"""
    L = np.array([[1., 0, 0, 0]])
    while True:
        M = unique(np.concatenate([L] + [mul(g, L) for g in gates]))
        if len(M) == len(L): return M
        L = M


def levels(tmax):
    """levels[t] = the rotations that need exactly t gates T"""
    C = closure([H, S]); seen = {t.tobytes() for t in key(C)}; out = [C]
    for t in range(1, tmax + 1):
        new = unique(np.concatenate([mul(c, mul(T, out[-1])) for c in C])); k = key(new); keep = np.array([r.tobytes() not in seen for r in k]); new, k = new[keep], k[keep]; seen.update(r.tobytes() for r in k); out.append(new)
    return out


def random_turns(n, rng): q = rng.normal(size=(n, 4)); return q / np.linalg.norm(q, axis=1)[:, None]


def tree(q): return cKDTree(np.concatenate([q, -q]))


def nearest(tr, q):
    """the error angle to the nearest rotation of the list"""
    d = tr.query(q)[0]; return 4 * np.arcsin(np.minimum(d / 2, 1))


if __name__ == '__main__':
    import json, sys, time
    t0 = time.time(); rng = np.random.default_rng(1); L = levels(11); R = {'count': [len(x) for x in L], 'total': np.cumsum([len(x) for x in L]).tolist()}
    up = lambda q: np.stack([2 * (q[:, 1] * q[:, 3] + q[:, 0] * q[:, 2]), 2 * (q[:, 2] * q[:, 3] - q[:, 0] * q[:, 1]), 1 - 2 * (q[:, 1] ** 2 + q[:, 2] ** 2)], 1)      # where the state 0 goes
    P = [np.unique(np.round(up(np.concatenate(L[:t + 1])), 7) + 0., axis=0) for t in range(9)]; R['states'] = [len(p) for p in P]
    U = random_turns(400, rng); R['t'], R['mean'], R['worst'] = [], [], []; acc = None
    for t in range(12): tr = tree(np.concatenate(L[:t + 1])); e = nearest(tr, U); R['t'].append(t); R['mean'].append(float(np.exp(np.log(e).mean()))); R['worst'].append(float(e.max()))
    # more T gates: a product of a word with a gates T (one for each class) and a word with at most 11
    for a in (2, 4, 6, 8, 10):
        G = L[a]; C = L[0]; seen = set(); rep = []                                       # one word of each class: g and g c (c of the 24) lead to the same list
        cl = np.stack([key(mul(G, c)) for c in C], 1); order = np.array([min(map(tuple, row)) for row in cl]); G = G[np.unique(order, axis=0, return_index=True)[1]]
        n = 400 if a < 8 else 120; e = np.array([nearest(tr, mul(inv(G), u)).min() for u in U[:n]]); R['t'].append(11 + a); R['mean'].append(float(np.exp(np.log(e).mean()))); R['worst'].append(float(e.max())); print(a, len(G), R['mean'][-1], round(time.time() - t0, 1), flush=True)
    j = np.arange(4, len(R['t'])); R['slope'] = float(np.polyfit(-np.log2(np.array(R['mean'])[j]), np.array(R['t'])[j], 1)[0]); print(R, time.time() - t0); json.dump(R, open(sys.argv[1], 'w'))
