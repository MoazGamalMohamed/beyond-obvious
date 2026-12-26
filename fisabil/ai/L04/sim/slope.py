"""slope.py OUT.json : derivatives and gradients tested by plain differences.
quotient: (f(w+h)-f(w))/h for f = w^2 at w = 3.  error: how wrong the computer's difference is as the step h shrinks, one-sided and two-sided, for f = sin at w = 1, with the two theories:
too large a step costs |f''| h/2 (one-sided) or |f'''| h^2/6 (two-sided); too small a step costs about eps |f| / h because the computer rounds.  chain: a chain of two machines.
around: the slope of f(w1,w2) = w1^2 + 2 w2^2 at (1,1) in every direction, measured, against |gradient| cos(angle).  random: the best of a blind direction in n dimensions: average |cos| against sqrt(2/(pi n))."""
import json, math, sys
import numpy as np

R = {}; f = lambda w: w * w; R['quotient'] = [[h, (f(3 + h) - f(3)) / h] for h in (1, .1, .01, .001)]
E = []
for k in np.arange(0, 15.01, .25):
    h = 10. ** -k; h = (1 + h) - 1                 # a step the computer stores exactly
    a = np.linspace(1, 1.01, 401); t = np.cos(a); one = np.abs((np.sin(a + h) - np.sin(a)) / h - t); two = np.abs((np.sin(a + h) - np.sin(a - h)) / (2 * h) - t); E.append([h, float(np.sqrt((one ** 2).mean())), float(np.sqrt((two ** 2).mean()))])
R['error'] = E; best = lambda c: min(E, key=lambda r: r[c]); R['best_one'], R['best_two'] = [best(1)[0], best(1)[1]], [best(2)[0], best(2)[2]]
g, w, h = lambda u: u * u, 5., 1e-6; ch = lambda w: g(3 * w - 6); R['chain'] = dict(simulation=(ch(w + h) - ch(w - h)) / (2 * h), formula=2 * (3 * w - 6) * 3)
F = lambda p: p[0] ** 2 + 2 * p[1] ** 2; p, G = np.array([1., 1.]), np.array([2., 4.]); A = np.radians(np.arange(0, 360, 15)); m = []
for a in A: u = np.array([math.cos(a), math.sin(a)]); m.append([float(a), float((F(p + h * u) - F(p - h * u)) / (2 * h)), float(np.linalg.norm(G) * math.cos(a - math.atan2(4, 2)))])
R['around'] = m; R['around_error'] = max(abs(x[1] - x[2]) for x in m); R['step'] = [[e, float(F(p - e * G)), float(F(p) - e * G @ G)] for e in (.1, .01, .3, .6)]
r = np.random.default_rng(4); R['random'] = []
for n in (2, 3, 10, 30, 100, 300, 785, 3000, 10000):
    c = []
    for _ in range(20): x = r.standard_normal((200, n)); c += (np.abs(x[:, 0]) / np.linalg.norm(x, axis=1)).tolist()
    R['random'].append([n, float(np.mean(c)), math.sqrt(2 / (math.pi * n)), math.exp(math.lgamma(n / 2) - math.lgamma((n + 1) / 2)) / math.sqrt(math.pi)])
json.dump(R, open(sys.argv[1], 'w')); print(R['quotient'], R['best_one'], R['best_two'], R['chain'], R['around_error'], R['step'], R['random'], sep='\n')
