"""step.py OUT.json : one step back, equal kicks, and a data set of only two pictures (Lecture 31).
1. Ink on a line with three heaps. A kick of variance b takes every particle from x' to x. We follow 10^8 particles, keep those that stand now in a narrow window at x, and ask where they were:
   Bayes for small b: a normal distribution of variance b with its mean moved by b * d/dx ln p(x). Nothing of this formula enters the count.
2. Two pictures only, x0 = +1 and x0 = -1. The best estimate is x0_hat(x, s) = tanh(x / s^2), the neuron of Lecture 18 with weight 1/s^2: two valleys of -ln p_s appear when s^2 < 1.
   Stop at s, go on twice with new kicks: the same picture? Exact: the mean over x of [P(+1 | x)^2 + P(-1 | x)^2] = mean of (1 + tanh^2(x / s^2)) / 2."""
import json, sys, numpy as np
g = np.random.default_rng(4); c, w, a = np.array([-2., .4, 2.2]), np.array([.5, .15, .35]), np.array([.45, .3, .5])                       # places, shares and widths of the heaps
logp = lambda x, b=0.: np.log((w / np.sqrt(2 * np.pi * (a ** 2 + b)) * np.exp(-(x[..., None] - c) ** 2 / (2 * (a ** 2 + b)))).sum(-1)); slope = lambda x, b: (logp(x + 1e-4, b) - logp(x - 1e-4, b)) / 2e-4
b = .02; at = np.array([-2.6, -1.5, -.8, .1, .9, 1.6, 2.9]); n = np.zeros(len(at)); m = n.copy(); q = n.copy()
for _ in range(50):
    k = g.choice(3, 2000000, p=w); x0 = c[k] + a[k] * g.normal(size=len(k)); x = x0 + np.sqrt(b) * g.normal(size=len(k))
    for i, u in enumerate(at): d = x0[np.abs(x - u) < .01] - u; n[i] += len(d); m[i] += d.sum(); q[i] += (d * d).sum()
m /= n; v = q / n - m ** 2; rows = [(float(u), float(M), float(b * slope(np.array(u), b)), float(V / b), float(np.sqrt(b / N))) for u, M, V, N in zip(at, m, v, n)]
for r in rows: print('at %5.2f  moved by %.4f, formula %.4f (error of the count %.4f); variance over b %.3f' % (r[0], r[1], r[2], r[4], r[3]))
# ---- 20 000 particles with equal kicks: how far after n of them, in units of one kick? Theory: the square root of n
z = np.zeros((20000, 2)); walk = []
for i in range(1, 151):
    z += g.normal(size=z.shape); walk += [(i, float(np.sqrt((z[:, 0] ** 2).mean())))] if i % 15 == 0 or i in (1, 5, 100) else []
print('kicks, distance, square root:', [(i, round(d, 2), round(i ** .5, 2)) for i, d in walk])
# ---- two pictures
D = lambda x, s: np.tanh(x / s ** 2); S = np.exp(np.linspace(np.log(20), np.log(.05), 400)); x = S[0] * g.normal(size=40000) ; two = []


def back(x, S):
    for s, t in zip(S[:-1], S[1:]): u = t * np.sqrt(1 - t * t / s / s); x = D(x, s) + np.sqrt(t * t - u * u) / s * (x - D(x, s)) + u * g.normal(size=x.shape)
    return x


for i in range(1, len(S)):
    s, t = S[i - 1], S[i]; u = t * np.sqrt(1 - t * t / s / s); x = D(x, s) + np.sqrt(t * t - u * u) / s * (x - D(x, s)) + u * g.normal(size=x.shape)
    if i % 16 == 0 and .15 < t < 6: e1, e2 = back(x, S[i:]), back(x, S[i:]); z = g.choice([-1, 1], 10 ** 6) + t * g.normal(size=10 ** 6); two.append((float(t), float((np.sign(e1) == np.sign(e2)).mean()), float((1 + np.tanh(z / t ** 2) ** 2).mean() / 2)))
print('two pictures: noise, the same twice, exact'); [print('  %.2f  %.3f  %.3f' % r) for r in two]; print('share of +1 at the end %.3f' % (x > 0).mean())
json.dump(dict(b=b, heaps=[c.tolist(), w.tolist(), a.tolist()], rows=rows, walk=walk, two=two), open(sys.argv[1], 'w'))
