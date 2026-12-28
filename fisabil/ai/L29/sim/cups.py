"""cups.py: the game of Lecture 29. A ball lies under one of n = 5 cups. k swaps are read; where is the ball?
The text: 16 different tokens: the 5 cups (0..4), the 10 swaps of two cups (5..14), and '=' (15).
  direct : [p0 s1 s2 ... sK]              the model says at every position t where the ball is after t swaps. What it says is NOT written in the text.
  steps  : [p0 s1 s2 ... sK = p1 ... pK]  the same model reads the same question, then writes the place after every swap. What it wrote is read when it writes the next one.
Both learn from the same K labels per question, so only one thing differs: does the model read its own writing?"""
import itertools, math, numpy as np, torch, torch.nn.functional as F
from gpt import GPT
N = 5; PAIRS = list(itertools.combinations(range(N), 2)); EQ = N + len(PAIRS); V = EQ + 1
MOVE = torch.arange(N).repeat(len(PAIRS), 1)                      # MOVE[s, p] = the cup of the ball after swap s, if it was under cup p
for s, (a, b) in enumerate(PAIRS): MOVE[s, a], MOVE[s, b] = b, a


def questions(B, K, g):
    """B questions with K swaps: the start p0 (B), the swaps (B, K) as numbers 0..9, and the true places p1..pK (B, K)"""
    p0 = torch.randint(0, N, (B,), generator=g); S = torch.randint(0, len(PAIRS), (B, K), generator=g); return p0, S, follow(p0, S)


def follow(p0, S, eps=0., g=None):
    """the places after every swap. With eps > 0: a careless hand, every step goes wrong with probability eps, to one of the 4 other cups, and the next step starts from there"""
    P, p = [], p0
    for t in range(S.shape[1]):
        p = MOVE[S[:, t], p]
        if eps: bad = torch.rand(len(p), generator=g) < eps; p = torch.where(bad, (p + torch.randint(1, N, p.shape, generator=g)) % N, p)
        P.append(p)
    return torch.stack(P, 1)


def ask(p0, S, eq): x = torch.cat([p0[:, None], S + N], 1); return torch.cat([x, torch.full((len(x), 1), EQ)], 1) if eq else x


def model(K, L, seed, steps, d=128, h=4): torch.manual_seed(seed); return GPT(V, 2 * K + 2 if steps else K + 1, d, h, L)


def loss_direct(f, p0, S, P): return F.cross_entropy(f(ask(p0, S, False))[:, 1:].flatten(0, 1), P.flatten())


def loss_steps(f, p0, S, P, w=None):
    q = ask(p0, S, True); K = P.shape[1]; z = f(torch.cat([q, P[:, :-1]], 1))[:, -K:]; return F.cross_entropy(z.flatten(0, 1), P.flatten())


def train(f, loss, batch, steps, lr=1e-3, warm=200, say=0):
    opt = torch.optim.AdamW(f.parameters(), lr, weight_decay=.01, betas=(.9, .98)); f.train(); log = []
    for i in range(steps):
        for q in opt.param_groups: q['lr'] = lr * min(1, (i + 1) / warm) * (.02 + .98 * .5 * (1 + math.cos(math.pi * i / steps)))
        l = loss(f, *batch(i)); opt.zero_grad(); l.backward(); torch.nn.utils.clip_grad_norm_(f.parameters(), 1.); opt.step()
        if say and (i % say == 0 or i == steps - 1): log.append((i, float(l.detach()))); print('   ', i, round(log[-1][1], 4), flush=True)
    f.eval(); return log


@torch.no_grad()
def answers(f, p0, S):
    """direct: the probabilities (B, K, 5) of the five cups at every place"""
    return torch.softmax(f(ask(p0, S, False))[:, 1:, :N], 2)


@torch.no_grad()
def write(f, p0, S, k=None, tau=1., g=None, start=None):
    """steps: let the model write its places by itself, k of them (all K if None). tau = 0: the most probable token; else sampling at that temperature. start (B, m): places already in the text"""
    K = S.shape[1]; k = k or K; x = ask(p0, S, True); out = []
    if start is not None: x = torch.cat([x, start], 1); out = [start]
    d = f.embedding.weight.shape[1]; old = [(torch.zeros(len(x), b.attention.h, 0, d // b.attention.h),) * 2 for b in f.layers]          # nothing is kept yet
    for i in range(k - (0 if start is None else start.shape[1])):
        z, old = f(x, old=old); z = z[:, -1, :N]; p = z.argmax(1) if tau == 0 else torch.multinomial(torch.softmax(z / tau, 1), 1, generator=g)[:, 0]; x = p[:, None]; out.append(x)
    return torch.cat(out, 1)
