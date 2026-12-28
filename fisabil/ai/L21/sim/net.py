"""net.py: the pieces of Lecture 21, written from the formulas. One layer of self-attention with any number of heads, and the positional encoding."""
import math, torch
from torch import nn

def positions(n, d, base=10000.):
    """row t = the position t: d/2 angles, angle i grows by w_i = base^(-2i/d) at every step; sin on the even columns, cos on the odd ones"""
    t = torch.arange(n, dtype=torch.float64)[:, None]; w = base ** (-torch.arange(0, d, 2, dtype=torch.float64) / d); P = torch.zeros(n, d, dtype=torch.float64); P[:, 0::2] = torch.sin(t * w); P[:, 1::2] = torch.cos(t * w); return P

class Attend(nn.Module):
    """X: (B, n, d) -> (B, n, d). Every word writes a query, a key and a value; h heads of d/h numbers each; the last matrix mixes them"""
    def __init__(s, d, h):
        super().__init__(); assert d % h == 0; s.h, s.c = h, d // h; s.q, s.k, s.v, s.o = (nn.Linear(d, d, bias=False) for _ in range(4))
    def forward(s, X, keep=False):
        B, n, d = X.shape; cut = lambda Y: Y.view(B, n, s.h, s.c).transpose(1, 2); Q, K, V = cut(s.q(X)), cut(s.k(X)), cut(s.v(X))
        A = torch.softmax(Q @ K.transpose(2, 3) / math.sqrt(s.c), dim=3); Y = s.o((A @ V).transpose(1, 2).reshape(B, n, d)); return (Y, A) if keep else Y

class Net(nn.Module):
    """names -> vectors (+ positional encoding) -> L layers, each adding its output to the vector -> one matrix that reads the answers"""
    def __init__(s, N, d, h, layers, out, place=True, longest=512):
        super().__init__(); s.e = nn.Embedding(N, d); s.L = nn.ModuleList(Attend(d, h) for _ in range(layers)); s.u = nn.Linear(d, out); s.place = place; s.register_buffer('P', positions(longest, d).float())
    def forward(s, x, keep=False):
        X = s.e(x); M = []
        if s.place: X = X + s.P[:x.shape[1]]
        for f in s.L:
            Y, A = f(X, True); X = X + Y; M.append(A)
        return (s.u(X), M) if keep else s.u(X)
