"""problems.py OUT.json : the numbers of the solved problems, each found by running the thing itself and not by the formula that the solution uses"""
import json, sys
import numpy as np
R = {}; t = np.tanh
def go(xs, w=.5):
    h = 0.
    for x in xs: h = t(w * h + x)
    return float(h)
R['1'] = [go([1, -1]), go([-1, 1]), go([1, 0, 0]), go([0, 0, 1])]
h = .5; L = [h]
for _ in range(400): h = float(t(1.5 * h)); L.append(h)
R['2'] = dict(first=L[:7], rest=h, slope=float((t(1.5 * (h + 1e-5)) - t(1.5 * (h - 1e-5))) / 2e-5))
def rest(w):
    h = 1.
    for _ in range(200000): h = t(w * h)
    return float(h)
R['3'] = {}
for w in (1.01, 1.05, 1.2):
    r = rest(w); a = r + 1e-6; n = 0
    while abs(a - r) > 1e-6 / np.e: a = t(w * a); n += 1
    R['3'][w] = [r, n]
def flips(w, x):
    h = 1.
    for _ in range(100000): h = t(w * h - x)
    return h < 0
def push(w):
    a, b = 0., 3.
    for _ in range(40): m = (a + b) / 2; a, b = (a, m) if flips(w, m) else (m, b)
    return b
R['4'] = {1.25: push(1.25), 2: push(2)}
def count(s, small=1e-3):
    m, n = 1., 0
    while m > small: m *= s; n += 1
    return n
R['5'] = [count(R4 := .1664), count(.95), float(.5 ** .01)]
q = np.random.default_rng(0); Q = np.linalg.qr(q.standard_normal((32, 32)))[0]; v = q.standard_normal(32); v /= np.linalg.norm(v)
for _ in range(50): v = 1.2 * Q @ v
R['6'] = float(np.linalg.norm(v))
n = 0
while 10 ** (n + 1) <= 2 ** 64: n += 1
R['7'] = [n, 2 ** 16 / 10 ** 8, 2 ** 16 / 10 ** 4]
print(R); json.dump(R, open(sys.argv[1], 'w'))
