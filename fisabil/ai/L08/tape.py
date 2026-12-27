"""tape.py: a small machine that finds derivatives by itself (Lecture 6). Tables of any shape, five operations, one pass back.
Every result remembers its parents and, for each parent, a rule that turns the impact of the result into a share of the impact of the parent.
backward() visits the results from the last to the first. T(v) is a parameter; T(v, need=False) is data, and no work is spent on its derivative."""
import numpy as np


def fit(g, shape):                                   # what was copied forward (broadcasting) is summed on the way back
    while g.ndim > len(shape): g = g.sum(0)
    for k, n in enumerate(shape):
        if n == 1 and g.shape[k] != 1: g = g.sum(k, keepdims=True)
    return g


class T:
    def __init__(self, v, parents=(), rules=(), need=True):
        self.v = np.asarray(v, float); self.parents = parents; self.rules = rules
        self.need = any(p.need for p in parents) if parents else need

    def __add__(a, b):
        b = data(b); return T(a.v + b.v, (a, b), (lambda g: g, lambda g: g))

    def __mul__(a, b):
        b = data(b); return T(a.v * b.v, (a, b), (lambda g: g * b.v, lambda g: g * a.v))

    def __matmul__(a, b):
        return T(a.v @ b.v, (a, b), (lambda g: g @ b.v.T, lambda g: a.v.T @ g))

    def __pow__(a, n):
        return T(a.v ** n, (a,), (lambda g: g * n * a.v ** (n - 1),))

    def sum(a):
        return T(a.v.sum(), (a,), (lambda g: g * np.ones_like(a.v),))

    __radd__, __rmul__ = __add__, __mul__
    def __neg__(a): return a * -1.
    def __sub__(a, b): return a + data(b) * -1.
    def __rsub__(a, b): return data(b) + a * -1.
    def __truediv__(a, b): return a * data(b) ** -1.

    def order(self):                                 # every parent stands before its children
        L, seen, todo = [], set(), [(self, False)]
        while todo:
            n, done = todo.pop()
            if done: L.append(n)
            elif id(n) not in seen: seen.add(id(n)); todo.append((n, True)); todo += [(p, False) for p in n.parents if p.need]
        return L

    def backward(self):
        L = self.order()
        for n in L: n.g = np.zeros_like(n.v)
        self.g = np.ones_like(self.v)                # the result moves with itself: 1
        for n in reversed(L):
            for p, rule in zip(n.parents, n.rules):
                if p.need: p.g = p.g + fit(rule(n.g), p.v.shape)


def data(b): return b if isinstance(b, T) else T(b, need=False)
