"""back.py: a network with any number of layers and all its slopes from one walk back.
sizes = [d_0, d_1, .., d_K]; W[l] has shape (d_l+1, d_l), b[l] has length d_l+1; pictures are the columns of X (d_0, P).
Hidden neurons bend with BEND, the last layer only adds; the loss is the mean surprise of Lecture 9 (softmax) or half the square."""
import numpy as np
BEND = dict(relu=(lambda s: np.maximum(s, 0), lambda s, h: (s > 0).astype(s.dtype)), sigmoid=(lambda s: 1 / (1 + np.exp(-s)), lambda s, h: h * (1 - h)))


def start(sizes, seed=0, dtype=np.float32, scale=None):
    q = np.random.default_rng(seed); return ([(q.normal(size=(m, n)) * (scale if scale else np.sqrt(2 / n))).astype(dtype) for n, m in zip(sizes, sizes[1:])], [np.zeros(m, dtype) for m in sizes[1:]])


def walk(W, b, X, bend='relu'):
    """forward: remembers the sums s and the answers h of every layer"""
    S, H = [], [X]
    for l, (A, a) in enumerate(zip(W, b)): S.append(A @ H[-1] + a[:, None]); H.append(BEND[bend][0](S[-1]) if l < len(W) - 1 else S[-1])
    return S, H


def loss(W, b, X, y, bend='relu', kind='surprise'):
    s = walk(W, b, X, bend)[1][-1]
    if kind == 'square': return float(((s - y) ** 2).sum() / 2 / X.shape[1])
    s = s - s.max(0); return float((np.log(np.exp(s).sum(0)) - s[y, np.arange(len(y))]).mean())


def slopes(W, b, X, y, bend='relu', kind='surprise', full=False):
    """backward: delta of the last layer, then layer by layer; the slope of a weight = delta where it ends times h where it begins"""
    S, H = walk(W, b, X, bend); P = X.shape[1]; s = H[-1]
    if kind == 'square': D = (s - y) / P
    else: D = np.exp(s - s.max(0)); D /= D.sum(0); D[y, np.arange(P)] -= 1; D /= P
    gW, gb, All = [None] * len(W), [None] * len(W), [D]
    for l in range(len(W) - 1, -1, -1):
        gW[l] = D @ H[l].T; gb[l] = D.sum(1)
        if l: D = (W[l].T @ D) * BEND[bend][1](S[l - 1], H[l]); All.insert(0, D)
    return (gW, gb, All) if full else (gW, gb)
