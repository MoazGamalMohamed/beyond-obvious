"""cells.py: the two networks of the lecture, written out. Symbols as on the board: x(t) what is read, h(t) the hidden state, W state to state, U letter to state, b bias, z(t) the gate, g(t) the new value.
   plain:   h(t) = tanh(W h(t-1) + U x(t) + b)
   gated:   z(t) = sigma(Wz h(t-1) + Uz x(t) + bz),  g(t) = tanh(W h(t-1) + U x(t) + b),  h(t) = (1 - z(t)) h(t-1) + z(t) g(t)
A letter enters as a one-hot vector, so U x is one column of the matrix U, stored here as a row."""
import os
import torch
torch.set_num_threads(int(os.environ.get('THREADS', 1)))


class Net:
    def __init__(s, kind, letters, answers, d=32, seed=0, shut=-2., start='small'):
        g = torch.Generator().manual_seed(seed); s.kind, s.d = kind, d; r = lambda *n: torch.randn(*n, generator=g); near = lambda: r(d, d) / d ** .5 * .5 if start == 'small' else torch.linalg.qr(r(d, d))[0]
        s.W, s.U, s.b = near(), r(letters, d) * .5, torch.zeros(d); s.V, s.a = r(d, answers) / d ** .5, torch.zeros(answers); s.P = [s.W, s.U, s.b, s.V, s.a]
        if kind == 'gated': s.Wz, s.Uz, s.bz = r(d, d) / d ** .5 * .5, r(letters, d) * .5, torch.full((d,), shut); s.P += [s.Wz, s.Uz, s.bz]
        for p in s.P: p.requires_grad_(True)
        s.m, s.v, s.t = [torch.zeros_like(p) for p in s.P], [torch.zeros_like(p) for p in s.P], 0

    def step(s, h, x):
        g = torch.tanh(h @ s.W + s.U[x] + s.b)
        if s.kind == 'plain': return g
        z = torch.sigmoid(h @ s.Wz + s.Uz[x] + s.bz); s.z = z; return (1 - z) * h + z * g

    def read(s, X, keep=False):
        """X: letters, one row for each sequence. Returns the last hidden state (and all of them)"""
        h = torch.zeros(len(X), s.d); H = [h]
        for t in range(X.shape[1]):
            h = s.step(h, X[:, t])
            if keep: h.retain_grad() if h.requires_grad else None; H.append(h)
        return (h, H) if keep else h

    def answer(s, h): return h @ s.V + s.a

    def learn(s, loss, eta=.003, clip=1.):
        """one step of Adam (Lecture 14), the gradient clipped to length 1 when it is longer (Lecture 14)"""
        G = torch.autograd.grad(loss, s.P); n = torch.sqrt(sum((g * g).sum() for g in G)); c = min(1., clip / (float(n) + 1e-12)); s.t += 1
        with torch.no_grad():
            for p, g, m, v in zip(s.P, G, s.m, s.v): m.mul_(.9).add_(.1 * c * g); v.mul_(.999).add_(.001 * (c * g) ** 2); p -= eta * (m / (1 - .9 ** s.t)) / (torch.sqrt(v / (1 - .999 ** s.t)) + 1e-8)
        return float(n)


