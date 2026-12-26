import numpy as np
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'L06'))
from tape import T                                             # the machine of Lecture 6 (L06/tape.py)
T.exp = lambda a: T(np.exp(a.v), (a,), (lambda g: g * np.exp(a.v),))
T.sin = lambda a: T(np.sin(a.v), (a,), (lambda g: g * np.cos(a.v),))

t = np.linspace(0, 6, 25)                                      # seconds; the "measurements" are made here, with noise
x = np.exp(-.3 * t) * np.sin(2 * t) + np.random.default_rng(1).normal(0, .03, 25)
def E(c, w): return ((((c * -t).exp() * (w * t).sin()) - x) ** 2).sum() * (1 / 25)

c, w, h = .1, 1.5, 1e-5                                        # the checker first
C, W = T(c), T(w); E(C, W).backward(); F = lambda c, w: float(E(T(c), T(w)).v)
print(C.g, (F(c + h, w) - F(c - h, w)) / 2 / h, W.g, (F(c, w + h) - F(c, w - h)) / 2 / h)
def learn(c, w, eta=.5, n=200):
    for k in range(n): C, W = T(c), T(w); E(C, W).backward(); c, w = c - eta * float(C.g), w - eta * float(W.g)
    return c, w, F(c, w)
if __name__ == '__main__':
    for start in (1.5, 5.): print('start', start, 'c %.3f  w %.3f  error %.4f' % learn(.1, start))
