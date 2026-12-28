"""deep.py: a rectifier network of any depth with the four methods of Lecture 14: weight initialization, batch normalization, momentum and Adam, learning rate schedule.
W[l] has shape (n_l+1, n_l); pictures are the columns of X. With level=True the sums of every hidden layer are normalized over the batch (mean 0, standard deviation 1) and then get a factor a and a shift b, two parameters of every neuron."""
import numpy as np
LVL = 1e-5


class Net:
    def __init__(self, sizes, seed=0, gain=1., level=False, dtype=np.float32):
        """gain = 1: the spread of the weights that come in is sqrt(2 / n), the start of He et al. (2015)"""
        q = np.random.default_rng(seed); self.K = len(sizes) - 1; self.level = level
        self.W = [(q.normal(size=(m, n)) * gain * np.sqrt(2 / n)).astype(dtype) for n, m in zip(sizes, sizes[1:])]; self.b = [np.zeros(m, dtype) for m in sizes[1:]]
        self.a = [np.ones(m, dtype) for m in sizes[1:-1]] if level else []; self.run = [[np.zeros(m, dtype), np.ones(m, dtype)] for m in sizes[1:-1]] if level else []

    def parameters(self): return self.W + self.b + self.a

    def forward(self, X, learn=False):
        H, self.memo = [X], []
        for l in range(self.K):
            s = self.W[l] @ H[-1]; last = l == self.K - 1
            if self.level and not last:
                m, v = (s.mean(1), s.var(1)) if learn else self.run[l]
                if learn: self.run[l] = [.9 * self.run[l][0] + .1 * m, .9 * self.run[l][1] + .1 * v]
                r = 1 / np.sqrt(v + LVL); z = (s - m[:, None]) * r[:, None]; s = self.a[l][:, None] * z + self.b[l][:, None]; self.memo.append((s, z, r))
            else: s = s + self.b[l][:, None]; self.memo.append((s, None, None))
            H.append(s if last else np.maximum(s, 0))
        self.H = H; return s

    def slopes(self, X, y):
        """loss (mean surprise) and its derivatives with respect to every parameter, in the order of parameters()"""
        s = self.forward(X, True); P = X.shape[1]; t = s - s.max(0); p = np.exp(t); L = float((np.log(p.sum(0)) - t[y, np.arange(P)]).mean()); p /= p.sum(0); D = p; D[y, np.arange(P)] -= 1; D /= P; gW, gb, ga, self.D = [0] * self.K, [0] * self.K, [0] * (self.K - 1), [0] * self.K
        for l in range(self.K - 1, -1, -1):
            s, z, r = self.memo[l]
            if l < self.K - 1: D = D * (s > 0)
            self.D[l] = D; gb[l] = D.sum(1)
            if z is not None:  # back through batch normalization: every picture of the batch changes the mean and the standard deviation
                ga[l] = (D * z).sum(1); D = D * self.a[l][:, None]; D = r[:, None] * (D - D.mean(1, keepdims=True) - z * (D * z).mean(1, keepdims=True))
            gW[l] = D @ self.H[l].T
            if l: D = self.W[l].T @ D
        return L, gW + gb + (ga if self.level else [])

    def error(self, X, y): return float((self.forward(X).argmax(0) != y).mean())


class Step:
    """how = 'sgd', 'momentum' or 'adam'; eta may be a number or a function of the step"""
    def __init__(self, parameters, how='sgd', eta=.1, beta=.9, beta2=.999, eps=1e-8): self.__dict__.update(how=how, eta=eta, beta=beta, beta2=beta2, eps=eps, t=0, m=[np.zeros_like(k) for k in parameters], v=[np.zeros_like(k) for k in parameters])

    def __call__(self, parameters, G):
        self.t += 1; e = np.float32(self.eta(self.t) if callable(self.eta) else self.eta)
        for k, g, m, v in zip(parameters, G, self.m, self.v):
            if self.how == 'sgd': k -= e * g
            elif self.how == 'momentum': m *= self.beta; m += g; k -= e * m
            else: m *= self.beta; m += (1 - self.beta) * g; v *= self.beta2; v += (1 - self.beta2) * g * g; k -= e * (m / (1 - self.beta ** self.t)) / (np.sqrt(v / (1 - self.beta2 ** self.t)) + np.float32(self.eps))


def train(net, step, X, y, steps, B=100, seed=1, see=None):
    q = np.random.default_rng(seed); T = []; n = X.shape[1]; o = q.permutation(n); i = 0
    with np.errstate(all='ignore'):
        for t in range(steps):
            if i + B > n: o = q.permutation(n); i = 0
            j = o[i:i + B]; i += B; L, G = net.slopes(X[:, j], y[j]); T.append(L)
            if not np.isfinite(L): break
            step(net.parameters(), G)
            if see: see(t + 1, net)
    return T


if __name__ == '__main__':  # every derivative against its definition, with and without batch normalization
    q = np.random.default_rng(3); X, y = q.normal(size=(7, 12)), q.integers(0, 4, 12)
    for level in (False, True):
        N = Net([7, 6, 5, 4], 1, level=level, dtype=np.float64); N.b = [q.normal(size=c.shape) * .3 for c in N.b]; L, G = N.slopes(X, y); G = [g.copy() for g in G]; worst = 0
        for k, g in zip(N.parameters(), G):
            for i in np.ndindex(k.shape):
                o = k[i]; k[i] = o + 1e-6; a = N.slopes(X, y)[0]; k[i] = o - 1e-6; b = N.slopes(X, y)[0]; k[i] = o; worst = max(worst, abs((a - b) / 2e-6 - g[i]))
        print('batch normalization' if level else 'plain', 'largest difference', worst, 'largest derivative', max(abs(g).max() for g in G))
