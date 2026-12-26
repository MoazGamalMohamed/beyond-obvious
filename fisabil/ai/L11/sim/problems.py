"""problems.py OUT.json : the numbers of the problems in the written notes, each checked in a second way."""
import json, sys
import numpy as np
r = lambda s: np.maximum(s, 0); R = {}; q = np.random.default_rng(0); x, y = q.normal(size=(2, 100000)); R['abs_max'] = [float(np.abs(r(x) + r(-x) - np.abs(x)).max()), float(np.abs(x + r(y - x) - np.maximum(x, y)).max())]
u = np.linspace(-1, 4, 5001); hat = r(u) - 2 * r(u - 1) + r(u - 2); R['hat'] = float(np.abs(hat - r(1 - np.abs(u - 1))).max())
# x^2 on [0, 1]: n folds in one layer against m layers of tents (x minus the sum of tents over powers of four)
t = np.linspace(0, 1, 2 ** 18 + 1); R['wide'] = [[n, float((np.interp(t, np.linspace(0, 1, n + 1), np.linspace(0, 1, n + 1) ** 2) - t * t).max()), 1 / (4 * n * n)] for n in (4, 8, 16, 32)]; g, s, R['deep'] = t, t.copy(), []
for m in range(1, 8): g = 2 * r(g) - 4 * r(g - .5); s = s - g / 4 ** m; R['deep'].append([m, 2 * m, float(np.abs(s - t * t).max()), 4. ** -(m + 1)])
# a rectifier that sleeps for all four stairs: weights and bias normal
w = q.normal(size=(3, 20_000_000)); R['sleep'] = float((np.maximum(np.maximum(w[0], w[1]), np.maximum(w[0] + w[1], 0)) + w[2] < 0).mean())
from math import erf; P = lambda z: .5 * (1 + np.vectorize(erf)(z / 2 ** .5)); z = np.linspace(-8, 8, 1601); d = z[1] - z[0]; n = np.exp(-z * z / 2) / np.sqrt(2 * np.pi) * d; A, B = np.meshgrid(z, z); R['sleep_integral'] = float((n[:, None] * n[None] * P(-np.maximum(np.maximum(A, B), np.maximum(A + B, 0)))).sum()); R['both'] = [1 - (1 - R['sleep']) ** 2, R['sleep'] ** 8]
# the fence of three neurons at 120 degrees: s = 1 - sum of [w_i . x]+ ; farthest point of the fence
a = np.linspace(0, 2 * np.pi, 3601); k = sum(r(np.cos(a - c)) for c in (0, 2 * np.pi / 3, 4 * np.pi / 3)); R['fence'] = [float((1 / k).max()), float((1 / k).min())]
json.dump(R, open(sys.argv[1], 'w')); print(json.dumps(R, indent=0))
