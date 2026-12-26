"""limits.py OUT.json : the experiments of the written notes and of the problems. One neuron, whole numbers: s = w.x + b, answer +1 if s > 0, else -1; after a wrong answer w <- w + y x, b <- b + y.
  tight    n examples, each lights one lamp of its own, all with the answer yes: the number of mistakes is exactly the ceiling (R/g)^2 = n
  ants     the random walk: distance from home after n steps of length 1, every step in a fresh random direction
  sizes    squares of one size a on the field of leftright.py: mistakes until the end against the ceiling (a^2 + 1) 400/a^4
  noise    the squares again, but the teacher lies in a share q of the answers: the condition of the theorem falls and the mistakes go on for ever; last weights against averaged weights
  rate     every correction multiplied by eta: from zero the answers are the same, from other weights they are not"""
import json, sys, numpy as np
from leftright import N, squares

quick = 'quick' in sys.argv


def go(X, y, w0=None, eta=1.):
    """one pass; X has the constant 1 as its last column. Returns the places of the mistakes, the last weights, the average of the weights over all looks."""
    w = np.zeros(X.shape[1]) if w0 is None else w0.astype(float); A = np.zeros_like(w); M = []; n = len(y)
    for t in range(n):
        if (1 if w @ X[t] > 0 else -1) != y[t]: w = w + eta * y[t] * X[t]; A += eta * (n - t) / n * y[t] * X[t]; M.append(t)
    return M, w, A


lamp = lambda X: np.c_[X, np.ones(len(X))]
if __name__ == '__main__':
    out = {}; r = np.random.default_rng(1)
    T = []
    for n in (2, 4, 8, 16, 32, 64, 128, 256): X = np.eye(n); M, w, _ = go(np.tile(X, (3, 1)), np.ones(3 * n, int)); g = (X @ (np.ones(n) / np.sqrt(n))).min(); T.append([n, len(M), float(1 / g ** 2)])
    out['tight'] = T; print('tight: inputs, mistakes, ceiling', T)
    K = 400 if quick else 4000; P = np.zeros((K, 2)); D = []
    for n in range(1, 401):
        a = r.uniform(0, 2 * np.pi, K); P += np.c_[np.cos(a), np.sin(a)]
        if n in (1, 4, 10, 25, 50, 100, 200, 400): D.append([n, float(np.sqrt((P ** 2).sum(1).mean()))])
    out['ants'] = D; print('ants: steps, root of the mean square distance', [(n, round(d, 2)) for n, d in D])
    S = []
    for a in (1, 2, 3, 4, 5, 7, 10):
        c = []
        for k in range(4 if quick else 20):
            r = np.random.default_rng(100 * a + k); n = 9000; y = r.choice([-1, 1], n); X = np.zeros((n, N, N))
            for i in range(n): p = r.integers(0, N // 2 - a + 1) + (N // 2 if y[i] > 0 else 0); t = r.integers(0, N - a + 1); X[i, t:t + a, p:p + a] = 1
            c.append(len(go(lamp(X.reshape(n, -1)), y)[0]))
        S.append([a, float(np.mean(c)), int(max(c)), (a * a + 1) * N * N / a ** 4])
    out['sizes'] = S; print('sizes: side, mean mistakes, most, ceiling', [[s[0], round(s[1], 1), s[2], round(s[3], 1)] for s in S])
    Q = []; C = {}; n = 4000
    for q in (0, .02, .05, .1):
        H = []
        for k in range(4 if quick else 20):
            r = np.random.default_rng(500 + k); X, y = squares(n, r); E, e = squares(2000, r); z = np.where(r.random(n) < q, -y, y); M, w, A = go(lamp(X), z); E = lamp(E); C.setdefault(str(q), M); H.append([len(M), sum(m >= n // 2 for m in M), np.mean(np.where(E @ w > 0, 1, -1) == e), np.mean(np.where(E @ A > 0, 1, -1) == e)])
        Q.append([q, *np.mean(H, 0).tolist()])
    out['noise'] = Q; out['curves'] = C; print('noise: share of lies, mistakes in', n, ', of them in the second half, right on new squares: last weights, averaged weights', [[round(v, 4) for v in h] for h in Q])
    r = np.random.default_rng(9); X, y = squares(300, r); X = lamp(X); w0 = r.normal(0, 3, X.shape[1]); E = []
    for eta in (.01, 1., 7.): a, wa, _ = go(X, y, None, eta); b, wb, _ = go(X, y, w0, eta); E.append([eta, len(a), a[:9], float(np.abs(wa / eta).sum()), len(b)])
    out['rate'] = E; print('rate: eta, mistakes from zero, their places, size of w/eta, mistakes from other weights', E)
    json.dump(out, open(sys.argv[1], 'w'))
