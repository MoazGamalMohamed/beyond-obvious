"""gpt.py: the whole model of Lecture 23, the architecture of GPT-2 (2019), written from the formulas. Every part comes from an earlier lecture.
   signs -> embedding matrix + matrix of positions -> L layers (normalize, attention with the causal mask, add; normalize, feed-forward network, add) -> normalize -> one score for every sign of the vocabulary
The only new line is the causal mask: the score of every later word is minus infinity."""
import math, torch
from torch import nn
import torch.nn.functional as F


class Attention(nn.Module):
    """multi-head attention; mask=True: only to the word itself and the earlier words"""
    def __init__(s, d, h, mask=True): super().__init__(); s.h, s.mask = h, mask; s.q, s.k, s.v, s.o = (nn.Linear(d, d) for _ in range(4))
    def forward(s, X, old=None):
        B, n, d = X.shape; cut = lambda Y: Y.view(B, n, s.h, d // s.h).transpose(1, 2); q, k, v = cut(s.q(X)), cut(s.k(X)), cut(s.v(X))
        if old is not None: k, v = torch.cat([old[0], k], 2), torch.cat([old[1], v], 2)          # stored keys and values of the earlier words: because of the mask they never change
        S = q @ k.transpose(2, 3) / math.sqrt(d // s.h); m = k.shape[2]
        if s.mask: S = S.masked_fill(torch.ones(n, m, dtype=torch.bool, device=X.device).triu(m - n + 1), -math.inf)    # the causal mask
        s.A = torch.softmax(S, 3); return s.o((s.A @ v).transpose(1, 2).reshape(B, n, d)), (k, v)


class Layer(nn.Module):
    def __init__(s, d, h, mask=True): super().__init__(); s.n1, s.n2 = nn.LayerNorm(d), nn.LayerNorm(d); s.attention = Attention(d, h, mask); s.feed_forward = nn.Sequential(nn.Linear(d, 4 * d), nn.GELU(), nn.Linear(4 * d, d))
    def forward(s, X, old=None): Y, new = s.attention(s.n1(X), old); X = X + Y; return X + s.feed_forward(s.n2(X)), new


class GPT(nn.Module):
    """V = signs in the vocabulary, T = context window, d = length of a vector, h = heads, L = layers"""
    def __init__(s, V, T, d, h, L, mask=True):
        super().__init__(); s.T = T; s.embedding, s.positions = nn.Embedding(V, d), nn.Embedding(T, d); s.layers = nn.ModuleList(Layer(d, h, mask) for _ in range(L)); s.last = nn.LayerNorm(d)
        for n, p in s.named_parameters():
            if p.dim() == 2: nn.init.normal_(p, 0, .02 / math.sqrt(2 * L) if n.endswith(('attention.o.weight', 'feed_forward.2.weight')) else .02)
            elif n.endswith('bias'): nn.init.zeros_(p)
    def scores(s, X): return s.last(X) @ s.embedding.weight.T            # weight tying: score = dot product with the vector of every sign in the embedding matrix
    def forward(s, x, every=False, old=None):
        a = 0 if old is None else old[0][0].shape[2]; X = s.embedding(x) + s.positions(torch.arange(a, a + x.shape[1], device=x.device)); H, new = [X], []
        for i, b in enumerate(s.layers): X, c = b(X, None if old is None else old[i]); H.append(X); new.append(c)
        return [s.scores(X) for X in H] if every else s.scores(X) if old is None else (s.scores(X), new)
    def loss(s, x): return F.cross_entropy(s(x[:, :-1]).flatten(0, 1), x[:, 1:].flatten())       # every position of the text is a training example
    @torch.no_grad()
    def write(s, x, n, g=None):
        for _ in range(n): p = torch.softmax(s(x[:, -s.T:])[:, -1], 1); x = torch.cat([x, torch.multinomial(p, 1, generator=g)], 1)
        return x
