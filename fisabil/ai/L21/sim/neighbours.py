"""neighbours.py OUT.json : for every name the network must give the previous and the next one (one matrix reads both answers from its vector).
Texts of 12 different names out of 30. Without positional encoding, one head, two heads (same d, so the same number of weights). Share of right answers on 1000 new texts."""
import json, sys, torch, torch.nn.functional as F
from concurrent.futures import ProcessPoolExecutor
from net import Net
N, n, d, STEPS = 30, 12, 64, 4000
def batch(B, g, n=n): return torch.rand(B, N, generator=g).argsort(1)[:, :n]
def split(o, x): return (o[:, 1:, :N], x[:, :-1]), (o[:, :-1, N:], x[:, 1:])
def run(a):
    name, h, place, seed = a; torch.set_num_threads(1); torch.manual_seed(seed); g = torch.Generator().manual_seed(seed); f = Net(N, d, h, 1, 2 * N, place); opt = torch.optim.Adam(f.parameters(), 3e-3); sch = torch.optim.lr_scheduler.OneCycleLR(opt, 6e-3, STEPS)
    for i in range(STEPS):
        x = batch(64, g); L = sum(F.cross_entropy(o.reshape(-1, N), y.reshape(-1)) for o, y in split(f(x), x)); opt.zero_grad(); L.backward(); opt.step(); sch.step()
    with torch.no_grad():
        x = batch(1000, g); o, M = f(x, True); r = [float((u.argmax(2) == y).float().mean()) for u, y in split(o, x)]
        both = float(((o[:, 1:-1, :N].argmax(2) == x[:, :-2]) & (o[:, 1:-1, N:].argmax(2) == x[:, 2:])).float().mean())
        return dict(name=name, seed=seed, heads=h, before=r[0], after=r[1], both=both, loss=float(L), weights=sum(p.numel() for p in f.parameters()), map=M[0].mean(0).tolist())
if __name__ == '__main__':
    J = [('no place', 2, False, 0), ('one', 1, True, 0), ('two', 2, True, 0), ('one', 1, True, 1), ('two', 2, True, 1), ('one', 1, True, 2), ('two', 2, True, 2)]
    with ProcessPoolExecutor(2) as p: R = list(p.map(run, J))
    for r in R: print({k: (round(v, 3) if isinstance(v, float) else v) for k, v in r.items() if k != 'map'}, flush=True)
    json.dump(R, open(sys.argv[1], 'w'))
