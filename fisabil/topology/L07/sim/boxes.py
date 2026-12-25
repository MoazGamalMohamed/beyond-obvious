"""boxes.py OUT : the missing angle at the corners of closed boxes (Lecture 7; Descartes about 1630, Euler 1752).
At a corner of a box the angles of the faces are added; what is missing to 360 degrees is the missing angle. Every angle is found with a ruler only: from the lengths of three sides.
  solids   pyramid with four faces, cube, football (12 pentagons, 20 hexagons)
  dents    300 crooked balls, pushed in and pulled out by dice, and 100 crooked rings: single corners and their sum
  blocks   figures built from cubes: a goat, a cup without a handle, a cup with a handle; how many squares meet at each corner (three: 90 degrees are missing, four: none, five: 90 too many)
  arrow    on every face an arrow is drawn in a direction chosen by dice; it is carried from face to face round every corner by unfolding the two faces that share an edge: its turn against the missing angle"""
import sys, json, time, numpy as np
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/boxes'; quick = 'quick' in sys.argv; PI = np.pi
unit = lambda v: v / np.linalg.norm(v, axis=-1, keepdims=True)


def angle(p, a, b):
    """angle at p between the directions to a and b, from the three lengths"""
    x, y, z = np.linalg.norm(a - p, axis=-1), np.linalg.norm(b - p, axis=-1), np.linalg.norm(a - b, axis=-1); return np.arccos(np.clip((x * x + y * y - z * z) / (2 * x * y), -1, 1))


def missing(V, faces):
    s = np.zeros(len(V))
    for f in faces:
        q = V[f]; np.add.at(s, f, angle(q, np.roll(q, 1, 0), np.roll(q, -1, 0)))
    return 360 - np.degrees(s)


def triangles(V, T): q = V[T]; s = np.zeros(len(V)); [np.add.at(s, T[:, i], angle(q[:, i], q[:, i - 1], q[:, (i + 1) % 3])) for i in range(3)]; return 360 - np.degrees(s)


def icosahedron():
    g = (1 + 5 ** .5) / 2; V = np.array([(0, s, t * g) for s in (1, -1) for t in (1, -1)], float); V = np.concatenate([V, np.roll(V, 1, 1), np.roll(V, 2, 1)]); D = np.linalg.norm(V[:, None] - V[None], axis=-1); near = abs(D - 2) < 1e-6
    T = [(i, j, k) if np.dot(np.cross(V[j] - V[i], V[k] - V[i]), V[i]) > 0 else (i, k, j) for i in range(12) for j in range(i + 1, 12) for k in range(j + 1, 12) if near[i, j] and near[j, k] and near[i, k]]; return V, np.array(T)


def football():
    """cut every edge of the icosahedron at one third and two thirds"""
    V, T = icosahedron(); P, at = [], {}
    for t in T:
        for a, b in zip(t, np.roll(t, -1)):
            for i, j in ((a, b), (b, a)):
                if (i, j) not in at: at[i, j] = len(P); P.append((2 * V[i] + V[j]) / 3)
    P = np.array(P); six = [[at[a, b], at[b, a], at[b, c], at[c, b], at[c, a], at[a, c]] for a, b, c in T]; five = []
    for i in range(12):
        n = [j for (a, j) in at if a == i]; e = unit(V[i]); u = unit(np.cross(e, [.3, .5, .8])); w = np.cross(e, u); five.append([at[i, j] for j in sorted(n, key=lambda j: np.arctan2(V[j] @ w, V[j] @ u))])
    return P, five + six


def ball(m):
    """triangles on a ball: every triangle of the icosahedron cut into four, m times"""
    V, T = icosahedron(); V = unit(V)
    for _ in range(m):
        E = np.sort(np.concatenate([T[:, [0, 1]], T[:, [1, 2]], T[:, [2, 0]]]), 1); U, k = np.unique(E, axis=0, return_inverse=True); k = k.reshape(3, -1).T + len(V); V = np.concatenate([V, unit(V[U].mean(1))])
        T = np.concatenate([np.stack([T[:, 0], k[:, 0], k[:, 2]], 1), np.stack([T[:, 1], k[:, 1], k[:, 0]], 1), np.stack([T[:, 2], k[:, 2], k[:, 1]], 1), k])
    return V, T


def ring(n, m, rng, w):
    a, b = np.meshgrid(2 * PI * np.arange(n) / n, 2 * PI * np.arange(m) / m, indexing='ij'); r = 1 + .45 * np.cos(b); V = np.stack([r * np.cos(a), r * np.sin(a), .45 * np.sin(b)], -1).reshape(-1, 3) + w * rng.normal(size=(n * m, 3)); i, j = np.meshgrid(np.arange(n), np.arange(m), indexing='ij'); q = lambda i, j: ((i % n) * m + j % m).ravel()
    return V, np.concatenate([np.stack([q(i, j), q(i + 1, j), q(i + 1, j + 1)], 1), np.stack([q(i, j), q(i + 1, j + 1), q(i, j + 1)], 1)])


def blocks(cubes):
    """outer faces of a figure made of cubes, corners at whole numbers"""
    S = set(map(tuple, cubes)); F = []
    for c in S:
        for ax in range(3):
            for s in (0, 1):
                d = [0, 0, 0]; d[ax] = 1 if s else -1
                if tuple(np.add(c, d)) in S: continue
                u, w = [0, 0, 0], [0, 0, 0]; u[(ax + 1) % 3] = 1; w[(ax + 2) % 3] = 1; o = np.add(c, [s * (i == ax) for i in range(3)]); q = [o, o + u, np.add(o, u) + w, o + w]; F.append([tuple(int(z) for z in p) for p in (q if s else q[::-1])])
    P = sorted({p for f in F for p in f}); k = {p: i for i, p in enumerate(P)}; return np.array(P, float), [[k[p] for p in f] for f in F]


box = lambda x0, x1, y0, y1, z0, z1: [(x, y, z) for x in range(x0, x1) for y in range(y0, y1) for z in range(z0, z1)]
GOAT = box(0, 6, 0, 3, 3, 6) + [c for x in (0, 5) for y in (0, 2) for c in box(x, x + 1, y, y + 1, 0, 3)] + box(5, 6, 1, 2, 6, 9) + box(5, 8, 0, 3, 9, 11) + box(5, 6, 0, 1, 11, 13) + box(5, 6, 2, 3, 11, 13) + box(7, 8, 1, 2, 7, 9) + box(-1, 0, 1, 2, 5, 6)     # body, legs, neck, head, horns, beard, tail
CUP = [c for c in box(0, 5, 0, 5, 0, 6) if c[2] == 0 or c[0] in (0, 4) or c[1] in (0, 4)]
HANDLE = box(5, 7, 2, 3, 4, 5) + box(5, 7, 2, 3, 1, 2) + box(7, 8, 2, 3, 1, 5)


def carried(V, faces, rng):
    """on every face an arrow with a direction chosen by dice. Two faces that share an edge are unfolded into one plane: angle of the second arrow against the first. Round every corner these angles are added; every edge appears twice with opposite signs, up to whole turns"""
    n = [unit(np.cross(V[f[1]] - V[f[0]], V[f[2]] - V[f[0]])) for f in faces]; e = [unit(V[f[1]] - V[f[0]]) for f in faces]; a = rng.uniform(0, 2 * PI, len(faces)); r = [np.cos(q) * u + np.sin(q) * np.cross(m, u) for q, u, m in zip(a, e, n)]; own = {}
    for i, f in enumerate(faces):
        for p, q in zip(f, np.roll(f, -1)): own[int(p), int(q)] = i
    def dirn(i, p, q): u = unit(V[q] - V[p]); return np.arctan2(np.cross(u, r[i]) @ n[i], u @ r[i])                       # angle of the arrow of face i against the edge p -> q
    turn = np.zeros(len(V)); link = {}
    for (p, q), i in own.items(): j = own[q, p]; link[p, q] = dirn(j, p, q) - dirn(i, p, q)
    for (p, q), i in own.items(): turn[p] += link[p, q]
    return np.degrees(turn), float(sum(link.values())) / 2 / PI


if __name__ == '__main__':
    t0 = time.time(); rng = np.random.default_rng(1637); R = {}; I, IT = icosahedron(); P4 = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]], float); C8, CF = blocks([(0, 0, 0)]); FB, FF = football()
    for name, V, f in (('pyramid', P4, [[0, 1, 2], [0, 3, 1], [0, 2, 3], [1, 3, 2]]), ('cube', C8, CF), ('football', FB, FF)): m = missing(V, f); R[name] = [len(V), float(m.min()), float(m.max()), float(m.sum())]; print('%-9s %d corners, missing angle %.4f to %.4f degrees, sum %.6f' % (name, *R[name]))
    B, BT = ball(3); n = 60 if quick else 300; D = []
    for k in range(n): m = triangles(B * np.exp(rng.uniform(.02, .3) * rng.normal(size=len(B)))[:, None] * rng.uniform(.5, 2, 3), BT); D.append([float(m.min()), float(m.max()), float(m.sum())])
    D = np.array(D); R['dents'] = D.tolist(); print('%d crooked balls with %d corners: single corners from %.0f to %.0f degrees, sums from %.6f to %.6f' % (n, len(B), D[:, 0].min(), D[:, 1].max(), D[:, 2].min(), D[:, 2].max()))
    G = np.array([(lambda m: [m.min(), m.max(), m.sum()])(triangles(*ring(24, 12, rng, rng.uniform(0, .05)))) for _ in range(n // 3)]); R['rings'] = G.tolist(); print('%d crooked rings: single corners from %.0f to %.0f degrees, sums from %.6f to %.6f' % (len(G), G[:, 0].min(), G[:, 1].max(), G[:, 2].min() + 0., G[:, 2].max() + 0.))
    for name, c in (('goat', GOAT), ('cup', CUP), ('cup with handle', CUP + HANDLE)):
        V, f = blocks(c); m = missing(V, f); k = np.bincount(np.concatenate(f)); pairs = {}
        for g in f:
            for p, q in zip(g, np.roll(g, -1)): pairs[int(p), int(q)] = pairs.get((int(p), int(q)), 0) + 1
        assert max(pairs.values()) == 1 and all((q, p) in pairs for p, q in pairs), name + ': an edge without exactly two faces'
        R[name] = dict(cubes=len(set(c)), faces=len(f), corners=len(V), edges=sum(map(len, f)) // 2, three=int((k == 3).sum()), five=int((k == 5).sum()), six=int((k == 6).sum()), sum=float(m.sum())); print('%-16s %s' % (name, R[name]))
    for name, V, f in (('football', FB, FF), ('crooked ball', B * np.exp(.2 * rng.normal(size=len(B)))[:, None], BT.tolist())): t, s = carried(V, f, rng); m = missing(V, f); w = (t - m + 180) % 360 - 180; R['arrow ' + name] = [float(abs(w).max()), s]; print('%s: turn of the carried arrow against the missing angle, largest difference %.1e degrees; sum of all links %.9f turns (each edge twice: a whole number)' % (name, abs(w).max(), s))
    json.dump(R, open(OUT + '.json', 'w')); print('%.0f s' % (time.time() - t0))
