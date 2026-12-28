"""net.py: the transformer block of Lecture 22, written from the formulas.
   X <- X + Attend(LayerNorm(X))          self-attention: every word takes from all the words
   X <- X + FeedForward(LayerNorm(X))     every word alone: two matrices with a rectifier between them
Every element can be switched off, to measure what it does."""
import math, torch
from torch import nn

def positions(n, d, base=10000.):
    t = torch.arange(n, dtype=torch.float64)[:, None]; w = base ** (-torch.arange(0, d, 2, dtype=torch.float64) / d); P = torch.zeros(n, d, dtype=torch.float64); P[:, 0::2] = torch.sin(t * w); P[:, 1::2] = torch.cos(t * w); return P

class LayerNorm(nn.Module):
    """each word alone: take away the mean of its d numbers, divide by their standard deviation, then a scale and a shift that are learned"""
    def __init__(s, d): super().__init__(); s.g, s.b = nn.Parameter(torch.ones(d)), nn.Parameter(torch.zeros(d))
    def forward(s, x): m = x.mean(-1, keepdim=True); return s.g * (x - m) / torch.sqrt(((x - m) ** 2).mean(-1, keepdim=True) + 1e-5) + s.b

class Attend(nn.Module):
    def __init__(s, d, h): super().__init__(); s.h, s.c = h, d // h; s.q, s.k, s.v, s.o = (nn.Linear(d, d, bias=False) for _ in range(4))
    def forward(s, X):
        B, n, d = X.shape; cut = lambda Y: Y.view(B, n, s.h, s.c).transpose(1, 2); s.A = torch.softmax(cut(s.q(X)) @ cut(s.k(X)).transpose(2, 3) / math.sqrt(s.c), dim=3); return s.o((s.A @ cut(s.v(X))).transpose(1, 2).reshape(B, n, d))

class FeedForward(nn.Module):
    def __init__(s, d, m): super().__init__(); s.a, s.b = nn.Linear(d, m), nn.Linear(m, d)
    def forward(s, X): return s.b(torch.relu(s.a(X)))

class Block(nn.Module):
    def __init__(s, d, h, m, norm=True, add=True): super().__init__(); s.f = Attend(d, h); s.t = FeedForward(d, m) if m else None; s.n = nn.ModuleList(LayerNorm(d) if norm else nn.Identity() for _ in range(2)); s.add = add
    def forward(s, X):
        for n, f in zip(s.n, (s.f, s.t)):
            if f is not None: Y = f(n(X)); X = X + Y if s.add else Y
        return X

class Net(nn.Module):
    def __init__(s, N, d, h, m, L, out, norm=True, add=True, longest=512):
        super().__init__(); s.e = nn.Embedding(N, d); s.B = nn.ModuleList(Block(d, h, m, norm, add) for _ in range(L)); s.n = LayerNorm(d) if norm else nn.Identity(); s.u = nn.Linear(d, out); s.register_buffer('P', positions(longest, d).float())
    def forward(s, x):
        X = s.e(x) + s.P[:x.shape[1]]
        for b in s.B: X = b(X)
        return s.u(s.n(X))
