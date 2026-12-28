"""latch.py OUT.json : the smallest example: one neuron whose output returns to it, h -> tanh(w h + x). For w > 1 it holds one bit: h = +h* or -h*. Two numbers for every w:
   slope = d h(t+1) / d h(t) at the stable fixed point: the factor of the gradient for each step back;   push = the largest constant input x that does not turn the bit over (found by trying, no formula).
And with random inputs: how long does a bit live?"""
import json, sys
import numpy as np
R = dict(w=[], rest=[], slope=[], push=[]); f = lambda h, w, x=0.: np.tanh(w * h + x)
for w in (1.05, 1.1, 1.25, 1.5, 2, 2.5, 3, 4):
    h = 1.
    for _ in range(4000): h = f(h, w)
    lo, hi = 0., 5.
    for _ in range(40):
        x = (lo + hi) / 2; u = h
        for _ in range(20000 if hi - lo < .01 else 2000): u = f(u, w, -x)
        lo, hi = (x, hi) if u > 0 else (lo, x)
    s = (f(h + 1e-5, w) - f(h - 1e-5, w)) / 2e-5; [R[k].append(float(v)) for k, v in zip(('w', 'rest', 'slope', 'push'), (w, h, s, lo))]; hc = np.sqrt(1 - 1 / w); print(w, round(h, 4), round(s, 4), round(lo, 4), '| formula', round(w * (1 - h * h), 4), round(w * hc - np.arctanh(hc), 4))
g = np.random.default_rng(0); R['life'] = {}
for w in (.9, 1.05, 1.25, 1.5, 2.):
    h = np.full(4000, 1. if w <= 1 else R['rest'][R['w'].index(w)]); a = []
    for t in range(200): a.append(float((h > 0).mean())); h = f(h, w, .3 * g.standard_normal(4000))
    R['life'][w] = a; print(w, a[10], a[50], a[199])
h = -1.; up = []; X = np.r_[np.linspace(-1, 1, 81), np.linspace(1, -1, 81)]
for x in X:
    for _ in range(300): h = f(h, 2., x)
    up.append(float(h))
R['loop'] = dict(x=X.tolist(), h=up); json.dump(R, open(sys.argv[1], 'w'))
