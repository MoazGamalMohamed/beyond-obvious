"""gpt.py: the whole machine of Lecture 23, the architecture of GPT-2 (2019), written from the formulas. Every piece comes from an earlier lecture.
   signs -> table of vectors + table of places -> L blocks (level, look BACK, add; level, think, add) -> level -> one score for every sign of the vocabulary
The only new line is the cover: a word gives the score minus infinity to every word that comes after it."""
import math, torch
from torch import nn
import torch.nn.functional as F


class Attend(nn.Module):
    """heads that look; cover=True: only at the past and at oneself"""
    def __init__(s, d, h, cover=True): super().__init__(); s.h, s.cover = h, cover; s.q, s.k, s.v, s.o = (nn.Linear(d, d) for _ in range(4))
    def forward(s, X, old=None):
        B, n, d = X.shape; cut = lambda Y: Y.view(B, n, s.h, d // s.h).transpose(1, 2); q, k, v = cut(s.q(X)), cut(s.k(X)), cut(s.v(X))
        if old is not None: k, v = torch.cat([old[0], k], 2), torch.cat([old[1], v], 2)          # keys and values of the past are kept: the cover says that they never change
        S = q @ k.transpose(2, 3) / math.sqrt(d // s.h); m = k.shape[2]
        if s.cover: S = S.masked_fill(torch.ones(n, m, dtype=torch.bool, device=X.device).triu(m - n + 1), -math.inf)    # the cover
        s.A = torch.softmax(S, 3); return s.o((s.A @ v).transpose(1, 2).reshape(B, n, d)), (k, v)


class Block(nn.Module):
    def __init__(s, d, h, cover=True): super().__init__(); s.n1, s.n2 = nn.LayerNorm(d), nn.LayerNorm(d); s.look = Attend(d, h, cover); s.think = nn.Sequential(nn.Linear(d, 4 * d), nn.GELU(), nn.Linear(4 * d, d))
    def forward(s, X, old=None): Y, new = s.look(s.n1(X), old); X = X + Y; return X + s.think(s.n2(X)), new


class GPT(nn.Module):
    """V = signs in the vocabulary, T = context window, d = length of a vector, h = heads, L = floors"""
    def __init__(s, V, T, d, h, L, cover=True):
        super().__init__(); s.T = T; s.words, s.places = nn.Embedding(V, d), nn.Embedding(T, d); s.blocks = nn.ModuleList(Block(d, h, cover) for _ in range(L)); s.last = nn.LayerNorm(d)
        for n, p in s.named_parameters():
            if p.dim() == 2: nn.init.normal_(p, 0, .02 / math.sqrt(2 * L) if n.endswith(('look.o.weight', 'think.2.weight')) else .02)
            elif n.endswith('bias'): nn.init.zeros_(p)
    def read(s, X): return s.last(X) @ s.words.weight.T            # the exit uses the table of the entrance: score = dot product with the vector of every sign
    def forward(s, x, floors=False, old=None):
        a = 0 if old is None else old[0][0].shape[2]; X = s.words(x) + s.places(torch.arange(a, a + x.shape[1], device=x.device)); H, new = [X], []
        for i, b in enumerate(s.blocks): X, c = b(X, None if old is None else old[i]); H.append(X); new.append(c)
        return [s.read(X) for X in H] if floors else s.read(X) if old is None else (s.read(X), new)
    def loss(s, x): return F.cross_entropy(s(x[:, :-1]).flatten(0, 1), x[:, 1:].flatten())       # every place of the page is a lesson
    @torch.no_grad()
    def write(s, x, n, g=None):
        for _ in range(n): p = torch.softmax(s(x[:, -s.T:])[:, -1], 1); x = torch.cat([x, torch.multinomial(p, 1, generator=g)], 1)
        return x
