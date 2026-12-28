"""curve.py OUT.json : Lecture 30, notes. Four numbers per page are enough to find every PAIR of pages, but the margin is tiny.
Page a of n sits at the angle t = 2 pi a / n; its vector is (cos t, sin t, cos 2t, sin 2t) / sqrt 2. The question for the pages {a, b} is the vector of the numbers of
g(t) = -(1 - cos(t - ta)) (1 - cos(t - tb)): zero at the two pages, negative everywhere else. All pairs are checked: do the two pages win, and by how much?
Theory: the smallest margin is about 0.086 (2 pi / n)^4. Then every number of every vector gets a noise of spread e: how many pairs are still found?"""
import json, sys, numpy as np
G = np.random.default_rng(0); vectors = lambda t: np.stack([np.cos(t), np.sin(t), np.cos(2 * t), np.sin(2 * t)], -1) / 2 ** .5


def questions(ta, tb):
    """-(1 - cos(t - ta)) (1 - cos(t - tb)) = const + cos(t - ta) + cos(t - tb) - cos(2t - ta - tb) / 2 : the numbers in front of cos t, sin t, cos 2t, sin 2t"""
    q = np.stack([np.cos(ta) + np.cos(tb), np.sin(ta) + np.sin(tb), -np.cos(ta + tb) / 2, -np.sin(ta + tb) / 2], -1); return q / np.linalg.norm(q, axis=-1, keepdims=True)


def check(n, noise=0., most=200000):
    t = 2 * np.pi * np.arange(n) / n; P = vectors(t) + noise * G.normal(size=(n, 4)); a, b = np.triu_indices(n, 1)
    if len(a) > most: k = G.choice(len(a), most, replace=False); a, b = a[k], b[k]
    low, ok = np.inf, 0
    for i in range(0, len(a), 20000):
        x, y = a[i:i + 20000], b[i:i + 20000]; s = questions(t[x], t[y]) @ P.T; r = np.arange(len(x)); own = np.minimum(s[r, x], s[r, y]); s[r, x] = s[r, y] = -np.inf; m = own - s.max(1); low = min(low, m.min()); ok += (m > 0).sum()
    return float(low), float(ok / len(a))


if __name__ == '__main__':
    out = dict(margin=[], noise=[])
    for n in (25, 50, 100, 200, 400, 1000): low, ok = check(n, most=10 ** 9); out['margin'].append((n, low, .25 / (2 * 4.25) ** .5 * (2 * np.pi / n) ** 4, ok)); print('n %5d  smallest margin %.3g  theory %.3g  pairs found %.4f' % tuple(out['margin'][-1]), flush=True)
    for e in (0, 1e-6, 1e-5, 1e-4, 1e-3, 1e-2, 1e-1): out['noise'].append((e, check(1000, e, 20000)[1])); print('n 1000, noise %g: pairs found %.3f' % tuple(out['noise'][-1]), flush=True)
    json.dump(out, open(sys.argv[1], 'w'))
