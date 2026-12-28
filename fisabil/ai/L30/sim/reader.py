"""reader.py OUT.json LAYERS : Lecture 30, part 1. A model that knows nobody, and learns only to read.
The text: m = 8 people, each a name (one of N = 20) and then a month of birth (one of 12); then the mark «؟» and one of the names. The model must say that person's month.
The months are drawn again for every text, so no month belongs to a name: nothing can be learned by heart, only reading can be learned.
Every training text is followed by 8 questions about names drawn from it, each followed by its month, and the model is scored at every one of them.
Test: 10 000 new texts, one question each. With one layer and with two.
Two layers are needed (an induction head, Olsson et al. 2022): in the first, every month must take the vector of the name before it; only then can the question find its own name.
ceiling: the best share for one who sees the months of the text and does not know whose they are (always say the most common month of the text), computed exactly."""
import json, math, sys, time, torch, torch.nn.functional as F
from fractions import Fraction
from gpt import GPT
torch.set_num_threads(1); N, m, Q = 20, 8, 8; BORN, ASK, V = N, N + 12, N + 13                    # tokens: names 0..N-1, the 12 months, the question mark
g = torch.Generator().manual_seed(0)


def texts(B, q=1):
    """B texts of m different people, then «؟» and q questions (name, month); returns the tokens and the months asked"""
    a = torch.rand(B, N, generator=g).topk(m, 1).indices; b = torch.randint(0, 12, (B, m), generator=g); o = torch.randint(0, m, (B, q), generator=g)
    asked = torch.stack([a.gather(1, o), b.gather(1, o) + BORN], 2).flatten(1)
    return torch.cat([torch.stack([a, b + BORN], 2).flatten(1), torch.full((B, 1), ASK), asked[:, :-1]], 1), b.gather(1, o)


def scores(f, x): return f(x)[:, 2 * m + 1::2, BORN:BORN + 12]                          # the scores of the 12 months at every asked name


def train(L, seed=0, steps=2000, B=128, lr=1e-3, d=64, h=2):
    torch.manual_seed(seed); f = GPT(V, 2 * m + 2 * Q, d, h, L); opt = torch.optim.AdamW(f.parameters(), lr=lr, weight_decay=.01); log = []
    for i in range(steps):
        for p in opt.param_groups: p['lr'] = lr * min(1, (i + 1) / 100)                  # warm-up of 100 steps
        x, b = texts(B, Q); l = F.cross_entropy(scores(f, x).reshape(-1, 12), b.reshape(-1)); opt.zero_grad(); l.backward(); torch.nn.utils.clip_grad_norm_(f.parameters(), 1.); opt.step()
        if i % 100 == 0 or i == steps - 1: log.append((i + 1, test(f, 1000))); print(L, *log[-1], round(float(l), 4), flush=True)
    f.eval(); return f, log


@torch.no_grad()
def test(f, n): x, b = texts(n); return float((scores(f, x)[:, 0].argmax(1) == b[:, 0]).float().mean())


def ceiling(n=m, months=12):
    """(mean number of times that the most common month occurs) / n, exactly: P(no month more than j times) = n! / 12^n times the coefficient of z^n in (1 + z + ... + z^j / j!)^12"""
    def upto(j):
        p = [Fraction(1)] + [Fraction(0)] * n
        for _ in range(months): p = [sum(p[t - i] / math.factorial(i) for i in range(min(j, t) + 1)) for t in range(n + 1)]
        return p[n] * math.factorial(n) / Fraction(months) ** n
    return float(sum(j * (upto(j) - upto(j - 1)) for j in range(1, n + 1)) / n)


if __name__ == '__main__':
    L = int(sys.argv[2]); t = time.time(); f, log = train(L); r = dict(log=log, parameters=sum(p.numel() for p in f.parameters()), new=test(f, 10000))
    x, b = texts(2000)
    with torch.no_grad(): f(x)
    if L == 2:                                  # where do the layers look? layer 1: does a month look at the name before it? layer 2: does the question look at the month of its own name?
        A1, A2 = f.layers[0].attention.A, f.layers[1].attention.A; k = torch.arange(1, 2 * m, 2); r['before'] = A1[:, :, k, k - 1].mean((0, 2)).tolist()
        pos = (x[:, 0:2 * m:2] == x[:, 2 * m + 1:2 * m + 2]).float().argmax(1) * 2 + 1; r['find'] = A2[torch.arange(len(x)), :, 2 * m + 1, pos].mean(0).tolist()
    r['seconds'] = time.time() - t; print(L, {k: v for k, v in r.items() if k != 'log'}, flush=True)
    json.dump({'ceiling': ceiling(), str(L): r}, open(sys.argv[1], 'w'))
