"""net.py: a network with one hidden layer of n neurons, many copies at once, and its slope by the definition of the derivative only.
theta has one row per copy: hidden weights (d n numbers), hidden biases (n), output weights (n), output bias (1): n (d + 2) + 1 parameters."""
import numpy as np
BEND = dict(relu=lambda s: np.maximum(s, 0), sigmoid=lambda s: 1 / (1 + np.exp(-np.clip(s, -500, 500))), none=lambda s: s)


def total(th, X, n, bend='relu'):
    """th (.., K), X (P, d): the sum of the last neuron for every copy and every example, (.., P)"""
    d = X.shape[1]; W = th[..., :d * n].reshape(*th.shape[:-1], n, d); b = th[..., d * n:d * n + n]; v = th[..., d * n + n:d * n + 2 * n]; c = th[..., -1:]
    return np.einsum('...n,...np->...p', v, BEND[bend](W @ X.T + b[..., None])) + c


def loss(th, X, y, n, bend='relu'): s = total(th, X, n, bend); return (np.logaddexp(0, s) - y * s).mean(-1)            # the surprise of Lecture 9: -ln of what was given to the right answer


def slope(th, X, y, n, bend='relu', e=1e-5):
    """one parameter after another: a little up, a little down, measure the loss twice"""
    g = np.empty_like(th)
    for k in range(th.shape[-1]):
        t = th[..., k].copy(); th[..., k] = t + e; up = loss(th, X, y, n, bend); th[..., k] = t - e; g[..., k] = (up - loss(th, X, y, n, bend)) / (2 * e); th[..., k] = t
    return g


def learn(X, y, n, copies, steps, eta, seed, bend='relu', size=1., keep=()):
    th = np.random.default_rng(seed).normal(0, size, (copies, n * (X.shape[1] + 2) + 1)); path = {}
    for t in range(steps + 1):
        if t in keep: path[t] = th.copy()
        if t < steps: th -= eta * slope(th, X, y, n, bend)
    return th, path
