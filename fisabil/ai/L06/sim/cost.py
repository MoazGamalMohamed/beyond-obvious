"""cost.py OUT.json: the price of all derivatives. The error of one neuron on 200 examples, with 10 up to 100000 parameters: time of one run, of one run and its pass back, of the checker (two runs for every parameter)."""
import json, os, sys, time
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); from tape import T
def best(f, k=9): return min((lambda t: (f(), time.perf_counter() - t)[1])(time.perf_counter()) for _ in range(k))
r = np.random.default_rng(1); out = []
for n in (10, 100, 1000, 10000, 100000):
    X, t, w = r.normal(size=(200, n)), r.normal(size=(200, 1)), r.normal(size=(n, 1)) * .01; A = T(X, need=False); f = lambda: ((A @ T(w) - t) ** 2).sum()
    a = best(f); b = best(lambda: f().backward()); c = 2 * n * a; out.append([n, a, b, c]); print('%7d parameters: one run %.2e s, run and pass back %.2e s (ratio %.1f), checker %.2e s (ratio %.0f)' % (n, a, b, b / a, c, c / b))
json.dump(out, open(sys.argv[1], 'w'))
