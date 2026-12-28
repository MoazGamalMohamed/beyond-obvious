import numpy as np
def pick(z):                                                   # 2 and 3; last input 1 for b
    k = (z['y'] == 2) | (z['y'] == 3); X = z['X'][k].reshape(-1, 784) / 255
    return np.hstack([X, np.ones((len(X), 1))]), np.where(z['y'][k] == 3, 1., -1.)
(X, y), (T, t) = pick(np.load('train.npz')), pick(np.load('test.npz'))   # made by get.py
E = lambda w: ((X @ w - y) ** 2).mean()                        # the mean squared error
grad = lambda w: 2 * (X @ w - y) @ X / len(X)                  # (a) one line

w, h = np.random.default_rng(1).normal(0, .02, 785), 1e-5      # (b) the gradient check, for five weights
for i in (100, 300, 400, 500, 784):
    s = np.zeros(785); s[i] = h
    print(i, round((E(w + s) - E(w - s)) / (2 * h), 6), round(grad(w)[i], 6))
for eta in (.01, .04, .05):                                    # (c), (d) fifty steps of gradient descent
    w = np.zeros(785)
    for k in range(50): w -= eta * grad(w)
    print(eta, E(w), 100 * (np.sign(T @ w) == t).mean())
