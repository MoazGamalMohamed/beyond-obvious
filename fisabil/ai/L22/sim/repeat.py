"""repeat.py OUT.json : a new name read once. A text of n = 16 different words, then 8 of them come again, in any order: which word came after each of them?
Every text is new, and in every text about 0.4 of the words are new: their vector is random, made for that text and never used again. So no weight can hold what follows a new word.
Networks of 1 and 2 layers (one head, no feed-forward network). The answer that is asked for is always one of the N = 40 known words.
right : accuracy, for known words and for new words ("stranger"), on 4000 new texts. guess = a random choice among the known words of the text.
cut   : the same after one attention weight of the FIRST layer is set to zero: the weight of the word k positions before (k = 1), or 6 before it (a control).
after : the attention weight that the last layer gives to the word that is the answer (equal weights give 1/24)."""
import json, sys, torch, torch.nn.functional as F
from concurrent.futures import ProcessPoolExecutor
from net import Net
N, n, K, d, S = 40, 16, 8, 128, .4
def batch(f, B, g, p=S):
    x = torch.rand(B, N, generator=g).argsort(1)[:, :n]; t = torch.rand(B, n - 1, generator=g).argsort(1)[:, :K]; new = torch.rand(B, n, generator=g) < p; X = torch.where(new[..., None], torch.randn(B, n, d, generator=g), f.e(x))
    return torch.cat([X, X.gather(1, t[..., None].expand(-1, -1, d))], 1), x.gather(1, t + 1).masked_fill(new.gather(1, t + 1), -100), t, new.gather(1, t), new
def go(f, X, cut=0):
    X = X + f.P[:n + K]
    for i, b in enumerate(f.B):
        if i == 0 and cut:
            Z = b.n[0](X); a = b.f; s = a.q(Z) @ a.k(Z).transpose(1, 2) / a.c ** .5; j = torch.arange(cut, n); s[:, j, j - cut] = -1e9; X = X + a.o(torch.softmax(s, 2) @ a.v(Z))
        else: X = b(X)
    return f.u(f.n(X))[:, n:]
def run(a):
    L, STEPS, seed = a; torch.set_num_threads(1); torch.manual_seed(seed); g = torch.Generator().manual_seed(seed); f = Net(N, d, 1, 0, L, N); opt = torch.optim.Adam(f.parameters(), 2e-3); sch = torch.optim.lr_scheduler.OneCycleLR(opt, 3e-3, STEPS); C = []
    def test(B, cut=0):
        with torch.no_grad(): X, y, t, s, _ = batch(f, B, g); r = go(f, X, cut).argmax(2) == y; k = y >= 0; return float(r[k & ~s].float().mean()), float(r[k & s].float().mean())
    for i in range(STEPS):
        X, y, *_ = batch(f, 64, g); loss = F.cross_entropy(go(f, X).reshape(-1, N), y.reshape(-1)); opt.zero_grad(); loss.backward(); opt.step(); sch.step()
        if i % 250 == 249: C.append(test(400))
    k, s = test(4000); c1, c6 = test(4000, 1), test(4000, 6)
    with torch.no_grad(): X, y, t, _, new = batch(f, 4000, g); go(f, X); af = float(f.B[-1].f.A[:, 0, n:].gather(2, (t + 1)[..., None]).mean()); A = f.B[0].f.A[:, 0, :n, :n].mean(0); guess = float((1 / (~new).sum(1).clamp(min=1)).mean())
    return dict(blocks=L, steps=STEPS, seed=seed, known=k, stranger=s, cut1=c1, cut6=c6, after=af, guess=guess, curve=C, first=[float(A.diagonal(o).mean()) for o in range(-8, 9)])
if __name__ == '__main__':
    with ProcessPoolExecutor(4) as p:
        R = []
        for r in p.map(run, [(2, 10000, 0), (2, 10000, 1), (1, 3000, 0), (1, 3000, 1)]): R.append(r); print({k: v for k, v in r.items() if k != 'curve'}, r['curve'][::4], flush=True)
    json.dump(R, open(sys.argv[1], 'w'))
