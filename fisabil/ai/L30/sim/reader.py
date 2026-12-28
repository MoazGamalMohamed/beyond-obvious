"""reader.py OUT.json : Lecture 30, part 1. A machine that knows nobody, and reads.
The page: m = 8 people, each a name and then a month of birth; then the mark «؟» and one of the names. The machine must say the month.
A name is an arrow drawn by lot that is never trained, and the months are drawn again for every page: nothing can be learned by heart, only reading can be learned.
Test: names that were never seen. With one floor and with two. (Two are needed: first every month must take the arrow of the name before it, then the question can look for its own name.)
Then the library is exchanged: a world of 4000 people in two editions, all months drawn again; the machine is asked with pages of one edition or the other."""
import json, math, sys, time, numpy as np, torch, torch.nn.functional as F
from gpt import GPT
torch.set_num_threads(1); M, m = 4000, 8; BORN, ASK, V = 2 * M, 2 * M + 12, 2 * M + 13                          # signs: names 0..M-1 for training, M..2M-1 only for the test, 12 months, the question mark
g = torch.Generator().manual_seed(0)


def pages(B, lo, month=None):
    """B pages of m different people of the block lo..lo+M-1; month = a fixed table (M) or None: drawn again"""
    a = torch.rand(B, M, generator=g).topk(m, 1).indices; b = torch.randint(0, 12, (B, m), generator=g) if month is None else month[a]; j = torch.randint(0, m, (B,), generator=g); r = torch.arange(B)
    return torch.cat([torch.stack([a + lo, b + BORN], 2).flatten(1), torch.full((B, 1), ASK), (a[r, j] + lo)[:, None]], 1), b[r, j], a[r, j]


def train(L, seed, steps=4000, B=256, lr=2e-3):
    torch.manual_seed(seed); f = GPT(V, 2 * m + 2, 64, 4, L); f.read = lambda A: f.last(A) @ f.words.weight[BORN:BORN + 12].T; keep = torch.ones(V, 1); keep[:2 * M] = 0; f.words.weight.register_hook(lambda G: G * keep); opt = torch.optim.AdamW(f.parameters(), lr, weight_decay=0., betas=(.9, .98)); log = []
    for i in range(steps):
        for q in opt.param_groups: q['lr'] = lr * min(1, (i + 1) / 200) * (.02 + .98 * .5 * (1 + math.cos(math.pi * i / steps)))
        x, b, _ = pages(B, 0); l = F.cross_entropy(f(x)[:, -1], b); opt.zero_grad(); l.backward(); torch.nn.utils.clip_grad_norm_(f.parameters(), 1.); opt.step()
        if i % 100 == 0 or i == steps - 1: log.append((i, float(l.detach())))
    f.eval(); return f, log


@torch.no_grad()
def says(f, x): return torch.cat([f(x[a:a + 500])[:, -1].argmax(1) for a in range(0, len(x), 500)])


if __name__ == '__main__':
    out = {}
    for L in (1, 2):
        t = time.time(); f, log = train(L, 0); r = dict(log=log, parameters=sum(p.numel() for n, p in f.named_parameters() if n != 'words.weight') + 13 * 64)
        for k, lo in (('known', 0), ('new', M)): x, b, _ = pages(10000, lo); r[k] = float((says(f, x) == b).float().mean())
        one, two = torch.randint(0, 12, (M,), generator=g), torch.randint(0, 12, (M,), generator=g); r['swap'] = {}
        for k, w in (('one', one), ('two', two)): x, b, a = pages(10000, M, w); s = says(f, x); r['swap'][k] = [float((s == one[a]).float().mean()), float((s == two[a]).float().mean())]
        if L == 2:                                                                                      # where do the floors look? floor 1: does a month look at the name before it? floor 2: does the question look at the month of its name?
            x, b, a = pages(2000, M)
            with torch.no_grad(): f(x)
            A1, A2 = f.blocks[0].look.A, f.blocks[1].look.A; k = torch.arange(1, 2 * m, 2); r['before'] = A1[:, :, k, k - 1].mean((0, 2)).tolist(); pos = (x[:, 0:2 * m:2] == x[:, -1:]).float().argmax(1) * 2 + 1; r['find'] = A2[torch.arange(len(x)), :, -1, pos].mean(0).tolist()
        r['seconds'] = time.time() - t; out[L] = r; print(L, {k: v for k, v in r.items() if k != 'log'}, [round(a, 2) for _, a in log[::5]], flush=True)
    json.dump(out, open(sys.argv[1], 'w'))
