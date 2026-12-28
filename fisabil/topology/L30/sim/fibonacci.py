"""fibonacci.py OUT.json : two kinds of particles whose exchange is a matrix, three particles each, and every braid up to 14 exchanges.
majorana: the halves of Lecture 26 (exchange = quarter turn about one of two perpendicular axes).   fibonacci: particles with one rule, two of them join to nothing or to one of the same kind.
The exchange matrices of the second kind are not typed in: they are searched for, as the pair of equal turns that obeys the braid law about the axes that the rule tau x tau = 1 + tau fixes.
Then: how close does the best braid come to an eighth of a turn, and to twenty random turns?"""
import json
import sys
import numpy as np
from scipy.optimize import brentq

phi = (1 + 5 ** .5) / 2
turn = lambda axis, a: np.cos(a / 2) * np.eye(2) - 1j * np.sin(a / 2) * (axis[0] * np.array([[0, 1], [1, 0]]) + axis[1] * np.array([[0, -1j], [1j, 0]]) + axis[2] * np.diag([1., -1.]))


def pair(cosine):
    """two equal turns about axes with this cosine between them, with A B A = B A B; returns the angle and both matrices"""
    z, w = [0, 0, 1], [np.sqrt(1 - cosine ** 2), 0, cosine]
    miss = lambda a: abs((turn(z, a) @ turn(w, a) @ turn(z, a) - turn(w, a) @ turn(z, a) @ turn(w, a))).max(); g = np.linspace(.2, np.pi, 20001); k = int(np.argmin([miss(a) for a in g])); lo, hi = g[max(k - 1, 0)], g[min(k + 1, 20000)]
    for _ in range(80):
        a, b = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        if miss(a) < miss(b): hi = b
        else: lo = a
    return (lo + hi) / 2, turn(z, (lo + hi) / 2), turn(w, (lo + hi) / 2), miss((lo + hi) / 2)


def quaternion(u): u = u / np.sqrt(np.linalg.det(u)); return np.array([u[0, 0].real, -u[0, 1].imag, -u[0, 1].real, -u[0, 0].imag])


def product(p, q): a, b, c, d = p.T; e, f, g, h = q; return np.stack([a * e - b * f - c * g - d * h, a * f + b * e + c * h - d * g, a * g - b * h + c * e + d * f, a * h + b * g - c * f + d * e], 1)


def reach(A, B, targets, longest):
    """best distance to every target after n exchanges (angle in degrees of the turn that is still missing), and the number of different turns found"""
    gen = [quaternion(m) for m in (A, B, np.linalg.inv(A), np.linalg.inv(B))]; now = np.array([[1., 0, 0, 0]]); seen = {(1000000, 0, 0, 0)}; best = np.full(len(targets), 360.); out, count = [], []
    for n in range(longest + 1):
        c = np.abs(now @ targets.T).max(0) if len(now) else np.zeros(len(targets)); best = np.minimum(best, np.degrees(2 * np.arccos(np.minimum(c, 1)))); out.append(best.tolist()); count.append(len(seen))
        if n == longest or not len(now): continue
        new = np.concatenate([product(now, g) for g in gen]); lead = np.take_along_axis(new, (np.abs(new) > 1e-6).argmax(1)[:, None], 1); new *= np.sign(lead); key = np.unique(np.round(new * 1e6).astype(np.int64), axis=0); fresh = [k for k in map(tuple, key.tolist()) if k not in seen]; seen.update(fresh); now = np.array(fresh, float).reshape(-1, 4) / 1e6
        if len(now): now /= np.linalg.norm(now, axis=1)[:, None]
    return out, count


if __name__ == '__main__':
    longest = int(sys.argv[2]) if len(sys.argv) > 2 else 13; rng = np.random.default_rng(3); t = rng.normal(size=(20, 4)); t /= np.linalg.norm(t, axis=1)[:, None]; targets = np.vstack([[np.cos(np.pi / 8), 0, 0, np.sin(np.pi / 8)], t]); R = {}
    ways = [1, 0];  R['ways'] = []                                                                           # (nothing, tau) after joining n particles one by one
    for n in range(12): R['ways'].append(sum(ways)); ways = [ways[1], ways[0] + ways[1]]
    print('ways of joining', R['ways'], 'last ratio', round(R['ways'][-1] / R['ways'][-2], 4))
    for name, cosine in (('majorana', 0.), ('fibonacci', 1 / phi ** 2 - 1 / phi)):                           # F = [[1, sqrt(phi)], [sqrt(phi), -1]] / phi carries the z axis to this axis
        a, A, B, miss = pair(cosine); out, count = reach(A, B, targets, longest); R[name] = dict(angle=float(a / 2 / np.pi), miss=float(miss), eighth=[o[0] for o in out], random=[float(np.median(o[1:])) for o in out], count=count)
        print(name, 'one exchange turns by', round(a / 2 / np.pi, 5), 'of a full turn; braid law missed by', '%.1e' % miss); print('  different turns', count); print('  eighth of a turn missed by', np.round(R[name]['eighth'], 2)); print('  random turns, median ', np.round(R[name]['random'], 2), flush=True)
    json.dump(R, open(sys.argv[1], 'w'))
