"""check.py DATADIR OUT.json : the numbers of problem video 3, computed without the formulas of the board, and what the boards draw from them. Needs ../L06/tape.py.
1 one tenth in the binary system · 2 the lost digits · 3 an error of shapes without a message · 4 one parameter in two operations · 5 the quotient rule and Euler's theorem on homogeneous functions · 6 a damped pendulum (the program is swing.py)."""
import base64, decimal, json, math, os, sys
from fractions import Fraction
import numpy as np
sys.path[:0] = [os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'L06')]; from tape import T; import swing
O = {}

x, d = Fraction(1, 10), ''
for _ in range(24): x *= 2; d += str(int(x >= 1)); x -= int(x >= 1)
print('1. 5/8 =', (0.625).hex(), ' 1/10 = 0.' + d, ' kept:', decimal.Decimal(.1), ' relative error / 2^-53 =', float(abs(Fraction(.1) * 10 - 1) * 2 ** 53))

decimal.getcontext().prec = 60; D = decimal.Decimal
def cos(h): return sum(D(-1) ** k * h ** (2 * k) / math.factorial(2 * k) for k in range(12))
for k in (1, 3, 6, 7, 8): h = 10. ** -k; print('2. h = 1e-%d' % k, (1 - math.cos(h)) / h ** 2, 'half angle', 2 * math.sin(h / 2) ** 2 / h ** 2, 'true', float((1 - cos(D(10) ** -k)) / D(10) ** (-2 * k)))
print('   cos(1e-8) =', str(cos(D(10) ** -8))[:30], ' step below 1:', 1 - np.nextafter(1, 0)); hs = np.logspace(-9, -1, 321); O['lost'] = [[round(math.log10(h), 4), float('%.4g' % ((1 - math.cos(h)) / h ** 2))] for h in hs]


def pick(z): k = (z['y'] == 2) | (z['y'] == 3); X = z['X'][k].reshape(-1, 784) / 255; return np.hstack([X, np.ones((len(X), 1))]), np.where(z['y'][k] == 3, 1., -1.)


(X, y), (V, u) = pick(np.load(sys.argv[1] + '/train.npz')), pick(np.load(sys.argv[1] + '/test.npz')); N = len(X); print('3. pictures', N, 'mean of y', y.mean(), 'numbers in the table', N * N, 'GB', N * N * 8 / 1e9)
b64 = lambda v: base64.b64encode(np.round(255 * v[:784]).astype(np.uint8).tobytes()).decode(); O['two'] = [b64(v) for v in X[y < 0][[40, 700, 1500, 2600]]]; O['three'] = [b64(v) for v in X[y > 0][[40, 700, 1500, 2600]]]
n = 1000; Xs, ys = T(X[:n], need=False), y[:n]                    # the program of Lecture 6 itself, on 1000 pictures, with y as a column and as a list
for name, target in (('column', ys[:, None]), ('list', ys)):
    w = np.random.default_rng(1).normal(0, .02, 785); E = []
    for k in range(200): W = T(w); r = (Xs @ W - target) ** 2; L = r.sum() * (1 / r.v.size); L.backward(); E.append(float(L.v)); w = w - .02 * W.g
    p = X[:n] @ w; print('   y a %s: table %s, error %.3f -> %.3f, answers between %.3f and %.3f, right in the exam %.1f %%' % (name, r.v.shape, E[0], E[-1], p.min(), p.max(), 100 * (np.sign(V @ w) == u).mean()), ' two squares:', round(float(((p - ys.mean()) ** 2).mean() + ys.var()), 6), round(float((((p - ys[:, None]) if name == 'column' else p - ys) ** 2).mean()), 6)); O['E_' + name] = [round(v, 4) for v in E]

x, w, b = T(2.), T(3.), T(1.); L = (x * w + b) * w; L.backward(); f = lambda w: (2 * w + 1) * w; print('4.', L.v, 'x', x.g, 'w', w.g, 'b', b.g, 'checker by hand', f(3.1), f(2.9), (f(3.1) - f(2.9)) / .2)
a, b = T(6.), T(3.); c = a / b; c.backward(); print('5.', c.v, a.g, b.g, a.g * 6 + b.g * 3)

print('6. true .3 and 2'); F = swing.F; O['t'] = swing.t.round(3).tolist(); O['x'] = swing.x.round(4).tolist()
for s, K in ((1.5, 40), (5., 420)):
    p, q = .1, s; R = [[p, q, F(p, q)]]
    for k in range(K): p, q, e = swing.learn(p, q, n=1); R.append([p, q, e])
    O['walk%g' % s] = [[float('%.4g' % v) for v in r] for r in R]; print('   from', s, 'error below .001 after', [r[2] < .001 for r in R].index(True), 'steps, at the end', [round(v, 4) for v in R[-1]])
def slope(c, w): e = np.exp(-c * swing.t); r = e * np.sin(w * swing.t) - swing.x; return 2 * np.mean(-r * swing.t * e * np.sin(w * swing.t)), 2 * np.mean(r * e * np.cos(w * swing.t) * swing.t)      # by hand, for the long walk and as a second opinion on the machine
for s in (5., 10., 2.1):
    p, q, k = .1, s, 0
    while np.mean((np.exp(-p * swing.t) * np.sin(q * swing.t) - swing.x) ** 2) > .001:
        if s == 5 and k in (0, 200): print('   from 5, step', k, 'length of the gradient', np.hypot(*slope(p, q)).round(4), 'error', round(F(p, q), 4))
        g = slope(p, q); p, q, k = p - .5 * g[0], q - .5 * g[1], k + 1
    print('   by hand, from', s, 'arrives after', k)
print('   error of silence', np.mean(swing.x ** 2))
ws = np.arange(.0, 8.01, .05); cs = np.arange(0, 3.01, .02); G = np.array([[F(c, w) for w in ws] for c in cs]); O['valley'] = [[round(float(w), 2), round(float(g), 4)] for w, g in zip(ws, G[15])]
i = [(round(cs[a], 2), round(ws[b], 2), round(G[a, b], 4)) for a in range(1, len(cs) - 1) for b in range(1, len(ws) - 1) if G[a, b] == G[a - 1:a + 2, b - 1:b + 2].min()]; print('   lowest places of the whole map:', i)
O['map'] = dict(c=[0, 3, 61], w=[0, 8, 81], E=(np.round(np.clip(G[::5, ::2] / .3, 0, 1) * 99)).astype(int).ravel().tolist())
json.dump(O, open(sys.argv[2], 'w'), separators=(',', ':'))
