# pages.py RESULTS OUT.json: the numbers that the pages of the film draw: the results of the four programs, and the states that H, S and at most t gates T reach from |0>, as points of the Bloch sphere
import json, sys
import numpy as np
R, out = sys.argv[1:3]; W, G, K, O = (json.load(open(f'{R}/{n}.json')) for n in ('words', 'angle', 'kitaev', 'anyop')); r = lambda v, k=5: [round(float(x), k) for x in v]
X, Y, Z = np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]); H = (X + Z) / 2 ** .5; S = np.diag([1, 1j]); T = np.diag([1, np.exp(1j * np.pi / 4)])
point = lambda v: tuple(np.round([np.real(v.conj() @ P @ v) for P in (X, Y, Z)], 9) + 0.)


def close(new, seen):                                     # all new states that H and S make of the states in `new`
    out = []
    while new:
        v = new.pop(); p = point(v)
        if p in seen: continue
        seen[p] = 1; out.append(v); new += [H @ v, S @ v]
    return out


seen, pts, n = {}, [], []; level = close([np.array([1, 0], complex)], seen)
for t in range(8):
    pts += [[*r(point(v), 3), t] for v in level]; n.append(len(pts)); level = close([T @ v for v in level], seen)
assert n == W['states'][:8], n                            # the same numbers as words.py, which counts them in another way
json.dump({'pts': pts, 'states': n, 't': W['t'], 'mean': r(W['mean']), 'count': W['count'], 'total': W['total'], 'slope': round(W['slope'], 2), 'degrees': round(G['degrees'], 3), 'axis': [r(a) for a in G['axis'][:2]] if isinstance(G['axis'][0], list) else r(G['axis']), 'N': G['N'], 'gap': r(G['gap'], 3), 'square': [r(v, 7) for v in zip(K['d'], K['left'])], 'level': [[a, float('%.3g' % b), round(c)] for a, b, c in K['level']], 'fewer': [r(v, 15) for v in O['fewer']], 'apart': O['apart']}, open(out, 'w'))
print(n, len(pts))
