"""net.py OUT.pt LETTERS.npy KIND MINUTES THREADS : a network that guesses the next sign. Text and test of count.py (first 100 000 000 signs; last 1 000 000).
window: the last 16 signs, a vector of 24 numbers for each, two layers of 768 and 512 rectifiers, 38 numbers (Bengio et al. 2003, with letters for words).
door:   the gated network of Lecture 18 (GRU), a hidden state of 512 numbers, reading pieces of 128 signs.
Adam, cosine schedule over the time given. Prints and keeps bits per sign on the test text as it learns."""
import json, sys, time
import numpy as np, torch
from torch import nn
F = nn.functional; W = 16


class Window(nn.Module):
    def __init__(s): super().__init__(); s.e = nn.Embedding(38, 24); s.f = nn.Sequential(nn.Linear(24 * W, 768), nn.ReLU(), nn.Linear(768, 512), nn.ReLU(), nn.Linear(512, 38))
    def forward(s, x): return s.f(s.e(x).flatten(1))


class Door(nn.Module):
    def __init__(s): super().__init__(); s.e = nn.Embedding(38, 32); s.r = nn.GRU(32, 512, batch_first=True); s.o = nn.Linear(512, 38)
    def forward(s, x, h=None): y, h = s.r(s.e(x), h); return s.o(y), h


def bits(net, a):
    """bits per sign of the text a (the first 20 signs are only read)"""
    with torch.no_grad():
        if isinstance(net, Window): i = torch.arange(20, len(a)); return torch.cat([F.cross_entropy(net(a[j[:, None] + torch.arange(-W, 0)]), a[j], reduction='none') for j in i.split(8192)]).numpy() / np.log(2)
        n = 64; m = (len(a) - 1) // n; x = a[:n * m].view(n, m); y = a[1:n * m + 1].view(n, m); h = None; out = []
        for j in range(0, m, 256): o, h = net(x[:, j:j + 256], h); out.append(F.cross_entropy(o.flatten(0, 1), y[:, j:j + 256].flatten(), reduction='none').view(n, -1))
        return torch.cat(out, 1).flatten().numpy() / np.log(2)


if __name__ == '__main__':
    kind, minutes = sys.argv[3], float(sys.argv[4]); torch.set_num_threads(int(sys.argv[5])); torch.manual_seed(0); g = np.random.default_rng(0); L = torch.from_numpy(np.load(sys.argv[2])).long(); A, T = L[:100_000_000], L[-1_000_020:]
    net = dict(window=Window, door=Door)[kind](); lr = dict(window=2e-3, door=3e-3)[kind]; opt = torch.optim.Adam(net.parameters(), lr); t0 = time.time(); seen = 0; log = []; nxt = 0; step = 0
    print(kind, sum(p.numel() for p in net.parameters()), 'weights', flush=True)
    while True:
        part = (time.time() - t0) / 60 / minutes
        if part >= nxt or part >= 1: b = float(bits(net, T if part >= 1 else T[:100_020]).mean()); log.append([seen, b]); print('%.1f min, %d signs read, step %d: %.4f bits' % (part * minutes, seen, step, b), flush=True); nxt += .1
        if part >= 1: break
        for q in opt.param_groups: q['lr'] = lr * min(1, (step + 1) / 200) * (.02 + .98 * .5 * (1 + np.cos(np.pi * part)))
        if kind == 'window': i = torch.from_numpy(g.integers(W, len(A), 2048)); loss = F.cross_entropy(net(A[i[:, None] + torch.arange(-W, 0)]), A[i]); seen += 2048
        else: i = torch.from_numpy(g.integers(0, len(A) - 130, 48)); x = A[i[:, None] + torch.arange(129)]; o, _ = net(x[:, :-1]); loss = F.cross_entropy(o.flatten(0, 1), x[:, 1:].flatten()); seen += 48 * 128
        opt.zero_grad(); loss.backward(); nn.utils.clip_grad_norm_(net.parameters(), 1.); opt.step(); step += 1
    torch.save(dict(kind=kind, net=net.state_dict(), log=log, weights=sum(p.numel() for p in net.parameters())), sys.argv[1])
