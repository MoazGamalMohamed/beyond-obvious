"""folds.py OUT.json : a curve built from folds (one rectifier, one fold), the law of the error 1 / n^2, and depth: k layers of two neurons fold a line 2^k times."""
import json, sys
import numpy as np
r = lambda s: np.maximum(s, 0); f = lambda x: np.sin(np.pi * x); u = np.linspace(-1, 1, 200001); R = dict(fit={}, law=[])
def build(n):
    """n rectifiers: values of f at n + 1 equal places, slope m_k on every piece; the weight of a rectifier is the change of the slope"""
    t = np.linspace(-1, 1, n + 1); m = np.diff(f(t)) / np.diff(t); a = np.r_[m[0], np.diff(m)]; return t[:-1], a, float(f(-1.))
for n in (2, 3, 4, 6, 8, 12, 16, 32, 64, 128):
    t, a, c = build(n); g = c + (a * r(u[:, None] - t)).sum(1) if n <= 16 else c + sum(ak * r(u - tk) for ak, tk in zip(a, t)); R['law'].append([n, float(np.abs(g - f(u)).max()), np.pi ** 2 * (2 / n) ** 2 / 8]);  R['fit'][n] = [t.round(4).tolist(), a.round(4).tolist()]
tent = lambda x: 2 * r(x) - 4 * r(x - .5); x = np.linspace(0, 1, 2 ** 20 + 1); g = x; R['depth'] = []
for k in range(1, 11): g = tent(g); s = np.sign(np.diff(g)); R['depth'].append([k, 2 * k, int((np.diff(s) != 0).sum()) + 1])
# shallow against deep: random networks on a line, the largest number of pieces found; one layer of n: at most n + 1
def pieces(layers, w, seed):
    q = np.random.default_rng(seed); z = np.linspace(-4, 4, 400001)[None]
    for l in range(layers): s = q.normal(size=(w, z.shape[0])) @ z + q.normal(size=(w, 1)); z = r(s); M = (s > 0); C = M if l == 0 else np.r_[C, M]
    return int((np.diff(C.astype(np.int8), axis=1) != 0).any(0).sum()) + 1
R['random'] = {f'{l}x{w}': [max(pieces(l, w, s) for s in range(12)), l * w] for l, w in ((1, 12), (3, 4), (1, 24), (3, 8))}
R['moon'] = [1e-4 * 2 ** 42, 384400e3]; json.dump(R, open(sys.argv[1], 'w')); print(R['law'], R['depth'], R['random'], R['moon'])
