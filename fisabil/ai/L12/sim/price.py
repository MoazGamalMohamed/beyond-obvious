"""price.py OUT.json : the price of all slopes against the price of the loss, for networks 784-n-n-10 with 8 thousand to 1.8 million parameters, 2000 pictures (made of noise: only the time matters). Median of 15."""
import json, sys, time
import numpy as np
from back import start, slopes, loss
q = np.random.default_rng(0); X = q.normal(size=(784, 2000)).astype(np.float32); y = q.integers(0, 10, 2000); R = []
def med(f): L = []; [(lambda t: (f(), L.append(time.perf_counter() - t)))(time.perf_counter()) for _ in range(15)]; return sorted(L)[7]
for n in (10, 30, 100, 300, 1000):
    W, b = start([784, n, n, 10], 1); a, c = med(lambda: loss(W, b, X, y)), med(lambda: slopes(W, b, X, y)); R.append(dict(n=n, parameters=sum(w.size for w in W + b), loss=a, all=c, ratio=c / a)); print(R[-1], flush=True)
json.dump(R, open(sys.argv[1], 'w'))
