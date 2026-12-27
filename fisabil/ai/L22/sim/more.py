"""more.py OUT.json : checks of the deeper pages of Lecture 22.
1 the smooth rectifier GELU(x) = x Phi(x): its slope against a difference quotient, and the mean of a rectifier whose threshold comes from the lot; 2 a feed-forward part written by hand that passes every arrow on unchanged, with either rectifier;
3 the notebook: the arrow after l floors is the first arrow plus everything the floors said"""
import json, math, sys
import numpy as np
g = np.random.default_rng(0); R = {}; Phi = np.vectorize(lambda x: .5 * (1 + math.erf(x / 2 ** .5))); phi = lambda x: np.exp(-x * x / 2) / (2 * math.pi) ** .5
gelu, relu = lambda x: x * Phi(x), lambda x: np.maximum(0, x); x = np.linspace(-5, 5, 1001); h = 1e-5
R['slope'] = float(np.abs((gelu(x + h) - gelu(x - h)) / 2 / h - Phi(x) - x * phi(x)).max()); R['slope_at'] = {str(v): float(Phi(v) + v * phi(v)) for v in (-3., -2., -1., 0., 1., 2., 3.)}
u = g.normal(size=2_000_000); R['lot'] = float(max(abs((v * (u < v)).mean() - gelu(v)) for v in (-2., -1., -.5, .5, 1., 2.)))
d = 64; X = g.normal(size=(1000, d)); A = np.vstack([np.eye(d), -np.eye(d)]); B = np.hstack([np.eye(d), -np.eye(d)]); R['copy'] = {n: float(np.abs(f(X @ A.T) @ B.T - X).max()) for n, f in (('rectifier', relu), ('gelu', gelu))}
W = [(g.normal(size=(d, 4 * d)) / d ** .5, g.normal(size=(4 * d, d)) / (4 * d) ** .5) for _ in range(12)]; y = X[:50]; said = []
for a, b in W: f = relu(y @ a) @ b * .3; said.append(f); y = y + f
R['board'] = float(np.abs(y - X[:50] - sum(said)).max()); print(R); json.dump(R, open(sys.argv[1], 'w'))
