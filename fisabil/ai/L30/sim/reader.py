"""reader.py OUT.json [FLOORS, for example 12] : Lecture 30, part 1. A machine that knows nobody, and reads.
The page: m = 8 people, each a name and then a month of birth; then the mark «؟» and one of the names. The machine must say the month.
A name is an arrow of length 1, drawn by lot, that is never trained, and the months are drawn again for every page: nothing can be learned by heart, only reading can be learned.
Lecture 29 taught us to begin with the short road: the training pages have 1 to 8 people, drawn by lot, and after the page every name is asked once. The test page always has 8 people and one question.
Test: names that were never seen. With one floor and with two. (Two are needed: first every month must take the arrow of the name before it, then the question can look for its own name.)
Then the library is exchanged: a world of 4000 people in two editions, all months drawn again; the machine is asked with pages of one edition or the other."""
import json, math, os, sys, time, numpy as np, torch, torch.nn.functional as F
from gpt import GPT
torch.set_num_threads(1); M, m = 4000, 8; BORN, ASK, V = 2 * M, 2 * M + 12, 2 * M + 13                          # signs: names 0..M-1 for training, M..2M-1 only for the test, 12 months, the question mark
g = torch.Generator().manual_seed(0)


def pages(B, lo, month=None):
    """B pages of m different people of the block lo..lo+M-1; month = a fixed table (M) or None: drawn again"""
    a = torch.rand(B, M, generator=g).topk(m, 1).indices; b = torch.randint(0, 12, (B, m), generator=g) if month is None else month[a]; j = torch.randint(0, m, (B,), generator=g); r = torch.arange(B)
    return torch.cat([torch.stack([a + lo, b + BORN], 2).flatten(1), torch.full((B, 1), ASK), (a[r, j] + lo)[:, None]], 1), b[r, j], a[r, j]


def lesson(B, n):
    """B training pages of n people: the page, the question mark, then all n names in a new order, each followed by its month; the machine is judged at every one of these names"""
    a = torch.rand(B, M, generator=g).topk(n, 1).indices; b = torch.randint(0, 12, (B, n), generator=g); o = torch.rand(B, n, generator=g).argsort(1); q = torch.stack([a.gather(1, o), b.gather(1, o) + BORN], 2).flatten(1)
    return torch.cat([torch.stack([a, b + BORN], 2).flatten(1), torch.full((B, 1), ASK), q[:, :-1]], 1), b.gather(1, o)


def train(L, seed, steps=int(os.environ.get('STEPS', 4000)), B=128, lr=float(os.environ.get('LR', 2e-3)), h=int(os.environ.get('H', 4))):
    torch.manual_seed(seed); f = GPT(V, 4 * m + 1, 64, h, L); f.read = lambda A: f.last(A) @ f.words.weight[BORN:BORN + 12].T; keep = torch.ones(V, 1); keep[:2 * M] = 0; f.words.weight.data[:2 * M] = F.normalize(torch.randn(2 * M, 64), dim=1); f.words.weight.register_hook(lambda G: G * keep); opt = torch.optim.AdamW(f.parameters(), lr, weight_decay=0., betas=(.9, .98)); log = []
    for i in range(steps):
        for q in opt.param_groups: q['lr'] = lr * min(1, (i + 1) / 200) * (.02 + .98 * .5 * (1 + math.cos(math.pi * i / steps)))
        n = int(torch.randint(1, m + 1, (1,), generator=g)); x, b = lesson(B, n); z = f(x)[:, 2 * n + 1::2]; l = F.cross_entropy(z.reshape(-1, 12), b.reshape(-1)); opt.zero_grad(); l.backward(); torch.nn.utils.clip_grad_norm_(f.parameters(), 1.); opt.step()
        if i % 200 == 0 or i == steps - 1: x, b, _ = pages(1000, 0); log.append((i + 1, float((says(f, x) == b).float().mean()))); print(L, *log[-1], flush=True)
    f.eval(); return f, log


@torch.no_grad()
def says(f, x): return torch.cat([f(x[a:a + 500])[:, -1].argmax(1) for a in range(0, len(x), 500)])


if __name__ == '__main__':
    out = {}
    for L in (int(a) for a in (sys.argv[2] if len(sys.argv) > 2 else "12")):
        t = time.time(); f, log = train(L, 0); r = dict(log=log, parameters=sum(p.numel() for n, p in f.named_parameters() if n != 'words.weight') + 13 * 64)
        for k, lo in (('known', 0), ('new', M)): x, b, _ = pages(10000, lo); r[k] = float((says(f, x) == b).float().mean())
        one, two = torch.randint(0, 12, (M,), generator=g), torch.randint(0, 12, (M,), generator=g); r['swap'] = {}
        for k, w in (('one', one), ('two', two)): x, b, a = pages(10000, M, w); s = says(f, x); r['swap'][k] = [float((s == one[a]).float().mean()), float((s == two[a]).float().mean())]
        if L == 2:                                                                                      # where do the floors look? floor 1: does a month look at the name before it? floor 2: does the question look at the month of its name?
            x, b, a = pages(2000, M)
            with torch.no_grad(): f(x)
            A1, A2 = f.blocks[0].look.A, f.blocks[1].look.A; k = torch.arange(1, 2 * m, 2); r['before'] = A1[:, :, k, k - 1].mean((0, 2)).tolist(); pos = (x[:, 0:2 * m:2] == x[:, -1:]).float().argmax(1) * 2 + 1; r['find'] = A2[torch.arange(len(x)), :, -1, pos].mean(0).tolist()
        r['seconds'] = time.time() - t; out[L] = r; print(L, {k: v for k, v in r.items() if k != 'log'}, flush=True)
    json.dump(out, open(sys.argv[1], 'w'))
