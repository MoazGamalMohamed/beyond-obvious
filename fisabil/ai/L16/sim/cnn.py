"""cnn.py: the layers of a convolutional network written from scratch: convolution, rectifier, max pooling, and the backward pass through all of them. Run alone it checks every kind of derivative against finite differences.
Pictures are arrays (picture, channel, line, column)."""
import numpy as np


class Conv:
    """convolution: K filters of side F over all C maps below: s[k, p] = sum over c, f of w[k, c, f] h[c, p + f] + b[k]"""
    def __init__(self, C, K, F, q, pad=None): self.C, self.K, self.F, self.pad = C, K, F, F // 2 if pad is None else pad; self.P = [(q.normal(size=(K, C * F * F)) * np.sqrt(2 / (C * F * F))).astype(np.float32), np.zeros(K, np.float32)]

    def forward(self, h):
        F, a = self.F, self.pad; h = np.pad(h, ((0, 0), (0, 0), (a, a), (a, a))); self.shape = h.shape; B, C, H, W = h.shape
        V = np.lib.stride_tricks.sliding_window_view(h, (F, F), (2, 3)).transpose(0, 2, 3, 1, 4, 5); self.out = V.shape[1:3]; self.V = V.reshape(-1, C * F * F); return (self.V @ self.P[0].T + self.P[1]).reshape(B, *self.out, self.K).transpose(0, 3, 1, 2)

    def backward(self, d):
        D = d.transpose(0, 2, 3, 1).reshape(-1, self.K); self.G = [D.T @ self.V, D.sum(0)]; F, a = self.F, self.pad; B, C, H, W = self.shape; n, m = self.out
        R = (D @ self.P[0]).reshape(B, n, m, C, F, F).transpose(0, 3, 4, 5, 1, 2); g = np.zeros(self.shape, d.dtype)   # every neuron sends its delta to every point it looked at
        for u in range(F):
            for v in range(F): g[:, :, u:u + n, v:v + m] += R[:, :, u, v]
        return g[:, :, a:H - a, a:W - a] if a else g


class ReLU:
    P = []
    def forward(self, s): self.on = s > 0; return s * self.on
    def backward(self, d): return d * self.on


class MaxPool:
    """max pooling in squares of 2 x 2 pixels"""
    P = []
    def forward(self, h): B, C, H, W = h.shape; V = h.reshape(B, C, H // 2, 2, W // 2, 2).transpose(0, 1, 2, 4, 3, 5).reshape(B, C, H // 2, W // 2, 4); self.j = V.argmax(-1); self.shape = h.shape; return np.take_along_axis(V, self.j[..., None], -1)[..., 0]
    def backward(self, d): B, C, H, W = self.shape; g = np.zeros((*d.shape, 4), d.dtype); np.put_along_axis(g, self.j[..., None], d[..., None], -1); return g.reshape(B, C, H // 2, W // 2, 2, 2).transpose(0, 1, 2, 4, 3, 5).reshape(self.shape)


class GlobalMax:
    """the maximum of the whole map"""
    P = []
    def forward(self, h): B, C, H, W = h.shape; V = h.reshape(B, C, H * W); self.j = V.argmax(-1); self.shape = h.shape; return np.take_along_axis(V, self.j[..., None], -1)[..., 0]
    def backward(self, d): B, C, H, W = self.shape; g = np.zeros((B, C, H * W), d.dtype); np.put_along_axis(g, self.j[..., None], d[..., None], -1); return g.reshape(self.shape)


class Dense:
    def __init__(self, n, K, q): self.P = [(q.normal(size=(K, n)) / np.sqrt(n)).astype(np.float32), np.zeros(K, np.float32)]
    def forward(self, h): self.shape = h.shape; self.h = h.reshape(len(h), -1); return self.h @ self.P[0].T + self.P[1]
    def backward(self, d): self.G = [d.T @ self.h, d.sum(0)]; return (d @ self.P[0]).reshape(self.shape)


class Net:
    def __init__(self, layers, frozen=()): self.L, self.frozen = layers, frozen
    def forward(self, x, upto=None):
        for l in self.L[:upto]: x = l.forward(x)
        return x
    def gradients(self, x, y):
        s = self.forward(x); p = np.exp(s - s.max(1, keepdims=True)); p /= p.sum(1, keepdims=True); B = len(y); L = float(-np.log(p[np.arange(B), y] + 1e-30).mean()); p[np.arange(B), y] -= 1; d = p / B
        for l in self.L[::-1]: d = l.backward(d)
        return L, d
    def parameters(self): return [(l, i) for n, l in enumerate(self.L) if n not in self.frozen for i in range(len(l.P))]
    def says(self, x, B=500): return np.concatenate([self.forward(x[i:i + B]).argmax(1) for i in range(0, len(x), B)])
    def error(self, x, y): return float((self.says(x) != y).mean())


def train(N, batch, steps, eta=.003):
    """Adam, cooled to zero (Lecture 14); batch(t) gives the pictures and answers of step t"""
    K = N.parameters(); m = [0 * l.P[i] for l, i in K]; v = [0 * l.P[i] for l, i in K]; T = []
    for t in range(1, steps + 1):
        x, y = batch(t); T.append(N.gradients(x, y)[0]); e = eta * min(1, t / 100) * (1 + np.cos(np.pi * t / steps)) / 2
        for n, (l, i) in enumerate(K): g = l.G[i]; m[n] = .9 * m[n] + .1 * g; v[n] = .999 * v[n] + .001 * g * g; l.P[i] = (l.P[i] - e * (m[n] / (1 - .9 ** t)) / (np.sqrt(v[n] / (1 - .999 ** t)) + 1e-8)).astype(l.P[i].dtype)
    return T


def two_layers(q, a=16, b=32, F=5, small=.05):
    """the network of the lecture. The first layer starts close to zero, so that whatever is seen in its weights later was learned and does not come from the random start"""
    N = Net([Conv(1, a, F, q), ReLU(), MaxPool(), Conv(a, b, F, q), ReLU(), MaxPool(), Dense(b * 49, 10, q)]); N.L[0].P = [small * N.L[0].P[0], N.L[0].P[1] + np.float32(.02)]; return N


if __name__ == '__main__':
    q = np.random.default_rng(0); worst = top = 0
    for N in (two_layers(q, 3, 4, 3), Net([Conv(1, 4, 5, q, 0), ReLU(), GlobalMax(), Dense(4, 10, q)])):
        for l in N.L: l.P = [p.astype(float) for p in l.P]
        x, y = q.random((3, 1, 28, 28)), np.array([1, 5, 7]); L, dx = N.gradients(x, y); S = [(l.P[i], l.G[i].copy()) for l, i in N.parameters()] + [(x, dx.copy())]
        for p, g in S:
            for _ in range(60): i = tuple(q.integers(0, n) for n in p.shape); o = p[i]; p[i] = o + 1e-6; a = N.gradients(x, y)[0]; p[i] = o - 1e-6; b = N.gradients(x, y)[0]; p[i] = o; worst = max(worst, abs((a - b) / 2e-6 - g[i])); top = max(top, abs(g[i]))
    print('largest difference', worst, 'of', top)
