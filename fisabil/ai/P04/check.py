"""check.py OUT.json : the numbers of problem video 4, computed without the formulas of the board, and what the boards draw from them.
1 a line through three points · 2 three steps by hand · 3 the stability limit, and moving the origin · 4 two lines for the same points · 5 the running mean · 6 gradient descent and chaos (the program is well.py)."""
import json, os, sys
from fractions import Fraction as Q
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import well
O = {}; x, y = np.array([0., 1, 2]), np.array([1., 4, 4]); L = lambda w, b, x=x: np.mean((w * x + b - y) ** 2)

G = np.arange(-1, 5.001, .01); W, B = np.meshgrid(G, G, indexing='ij'); Z = sum((W * a + B - c) ** 2 for a, c in zip(x, y)) / 3; i = np.unravel_index(Z.argmin(), Z.shape)      # 1: every line of a fine net, no formula
print('1. lowest of', Z.size, 'lines: w', round(G[i[0]], 2), 'b', round(G[i[1]], 2), 'L', Z.min().round(6), ' polyfit', np.polyfit(x, y, 1).round(6), ' line with w=1.5, b=1: L', L(1.5, 1), ' prediction at 3:', 1.5 * 3 + 1.5)


def descend(eta, n, x=(0, 1, 2)):                                    # 2: exact fractions; the derivative is measured by moving a parameter (exact for a parabola)
    F = lambda w, b: sum((w * a + b - c) ** 2 for a, c in zip(x, (1, 4, 4))) / Q(3); w = b = Q(0); P = [(w, b, F(w, b))]
    for _ in range(n): g = F(w + 1, b) - F(w - 1, b), F(w, b + 1) - F(w, b - 1); w, b = w - eta * g[0] / 2, b - eta * g[1] / 2; P.append((w, b, F(w, b)))
    return P


for e in (Q(1, 4), Q(1, 2)): print('2. eta', e, ' | '.join('w=%s b=%s L=%s (%.3f)' % (*p, float(p[2])) for p in descend(e, 3)))
print('   eta 1/4, after 20 steps', [round(float(v), 4) for v in descend(Q(1, 4), 20)[-1]], ' eta 1/2, after 10', float(descend(Q(1, 2), 10)[-1][2]))
O['walk'] = {k: [[float('%.6g' % float(v)) for v in p] for p in descend(e, n)] for k, e, n in (('4', Q(1, 4), 12), ('2', Q(1, 2), 6))}


def limit(x):                                                      # 3: the stability limit found by running the steps, by bisection
    lo, hi = .01, 3.
    while hi - lo > 1e-6:
        m = (lo + hi) / 2; d = np.array([.3, .7])                 # distance from the minimum; H from differences of L
        H = np.array([[2 * np.mean(x * x), 2 * np.mean(x)], [2 * np.mean(x), 2.]])
        for _ in range(60000): d = d - m * H @ d
        lo, hi = (m, hi) if np.abs(d).max() < 1 else (lo, m)
    return lo


H = np.array([[10 / 3, 2], [2, 2]]); print('3. eigenvalues', np.linalg.eigvalsh(H), (16 + 160 ** .5) / 6, (16 - 160 ** .5) / 6, 'limit from the steps', round(limit(x), 5), 'from the formula', 12 / (16 + 160 ** .5), 'centred', round(limit(x - 1), 5))
print('   centred, eta 1/2:', ' | '.join('w=%s b=%s L=%.4f' % (*p[:2], float(p[2])) for p in descend(Q(1, 2), 4, (-1, 0, 1)))); O['cen'] = [[float(v) for v in p] for p in descend(Q(1, 2), 6, (-1, 0, 1))]

a, c = np.polyfit(y, x, 1); print('4. x from y: slope', a, 'cut', c, 'drawn over the same axes: slope', 1 / a, ' product', a * 1.5, 'r^2', np.corrcoef(x, y)[0, 1] ** 2)
g = np.random.default_rng(4); r = .5; p = g.normal(size=400000); s = r * p + (1 - r * r) ** .5 * g.normal(size=400000)               # a cloud with r = 1/2: regression toward the mean, in both directions
print('   cloud r = 1/2: second when the first is near 2:', s[np.abs(p - 2) < .05].mean().round(2), ' first when the second is near 2:', p[np.abs(s - 2) < .05].mean().round(2)); O['cloud'] = [[round(float(u), 2), round(float(v), 2)] for u, v in zip(p[:260], s[:260])]

v = [6, 2, 7, 9]; m = 0.; R = []
for k, a in enumerate(v, 1): m += (a - m) / k; R.append((round(m, 6), sum(v[:k]) / k))
m = 6.; h = [m]
for a in v[1:]: m += (a - m) / 2; h.append(m)
print('5. running', R, ' eta 1/2:', h, ' weights', 9 / 2 + 7 / 4 + 2 / 8 + 6 / 8)
g = np.random.default_rng(3); t = np.where(np.arange(200) < 100, 3., 7.); u = t + g.normal(0, 1, 200); A, C = [], []; a = c = u[0]
for k in range(200):
    if k: a += (u[k] - a) / (k + 1); c += (u[k] - c) / 10
    A.append(a); C.append(c)
print('   jump from 3 to 7 at 100: at the end the mean', round(A[-1], 2), 'the exponential moving average', round(C[-1], 2), ' before the jump, scatter', np.std(A[50:100]).round(3), np.std(C[50:100]).round(3)); O['jump'] = dict(u=np.round(u, 2).tolist(), a=np.round(A, 3).tolist(), c=np.round(C, 3).tolist())

print('6.'); V = well
for e in (.3, .5, .9, 1., 1.2, 1.3, 1.6, 2.): print('   eta %.1f' % e, 'visits', len(np.unique(V.orbit(e).round(4))), 'values, from', V.orbit(e).min().round(3), 'to', V.orbit(e).max().round(3))
for e in (1.2,): print('   cycle', np.unique(V.orbit(e).round(6)))
lo, hi = 1.0, 1.4                                                 # where two values become four
while hi - lo > 1e-5: mid = (lo + hi) / 2; k = len(np.unique(V.orbit(mid, 60000, 64).round(5))); lo, hi = (mid, hi) if k <= 2 else (lo, mid)
print('   two become four near', round(lo, 4))
from decimal import Decimal as D, getcontext; getcontext().prec = 60
def exact(x, n):
    P = [x]
    for _ in range(n): x = x - 2 * (x ** 3 - x); P.append(x)
    return P
p, q = exact(D('0.5'), 30), exact(D('0.500001'), 30); d = [abs(float(a - b)) for a, b in zip(p, q)]; print('   eta 2, neighbours 1e-6 apart:', ['%.1e' % z for z in d[:18]], 'above .5 first at step', [z > .5 for z in d].index(True)); O['twin'] = [[round(float(a), 5), round(float(b), 5)] for a, b in zip(p, q)]
th = np.arccos(.5 / 2 ** .5); print('   angle tripled 8 times against the steps:', max(abs(float(p[k]) - 2 ** .5 * (-1) ** k * np.cos(3 ** k * th)) for k in range(9)))
z = np.random.default_rng(1).uniform(-1.4, 1.4, 20000); s = []
for _ in range(400): s.append(np.log(np.abs(1 - 2 * (3 * z * z - 1)) + 1e-300)); z = np.clip(z - 2 * (z ** 3 - z), -2 ** .5, 2 ** .5)
print('   growth of a small gap per step', np.exp(np.mean(s[50:])).round(3), '; above the edge: eta 2.05, escaped after 2000 steps:', end=' '); z = np.random.default_rng(1).uniform(-1.4, 1.4, 20000)
for _ in range(2000): z = np.where(np.abs(z) < 10, z - 2.05 * (z ** 3 - z), z)
print((np.abs(z) >= 10).mean())
O['fork'] = [[round(float(e), 4), round(float(p), 3)] for e in np.linspace(.7, 2, 326) for p in np.unique(np.concatenate([V.orbit(e, 1500, 40, .5), V.orbit(e, 1500, 40, -.5)]).round(3))]; print('   dots of the picture', len(O['fork']))
json.dump(O, open(sys.argv[1], 'w'), separators=(',', ':')); print(os.path.getsize(sys.argv[1]))
