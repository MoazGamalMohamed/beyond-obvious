"""pronoun.py OUT.json : 'the A did not fit in the B because it is too big / too small'. Who is 'it'?  Big: the thing outside (A). Small: the thing inside (B).
60 things; the answer is read at the word 'it'. One layer or two; pairs of things in the test were never seen together.
The last run, eight heads and one layer, finds the way round that the notes describe (theorem 5)."""
import json, sys, torch, torch.nn.functional as F
from net import Net
torch.set_num_threads(1); N, d, STEPS = 60, 64, 1500; NOT, IN, IT, BIG, SMALL = range(N, N + 5)
def batch(B, g, test):
    a = torch.randint(N, (4 * B,), generator=g); b = torch.randint(N, (4 * B,), generator=g); ok = (a != b) & (((a * 7 + b * 13) % 5 == 0) == test); a, b = a[ok][:B], b[ok][:B]; s = torch.randint(2, a.shape, generator=g); c = torch.ones_like(a); return torch.stack([NOT * c, a, IN * c, b, IT * c, BIG + s], 1), torch.where(s == 0, a, b)
def run(layers, h, seed, place=True, STEPS=STEPS):
    torch.manual_seed(seed); g = torch.Generator().manual_seed(seed); f = Net(N + 5, d, h, layers, N, place); opt = torch.optim.Adam(f.parameters(), 3e-3); C = []
    for i in range(STEPS):
        x, y = batch(128, g, False); L = F.cross_entropy(f(x)[:, 4], y); opt.zero_grad(); L.backward(); opt.step()
        if i % 50 == 49:
            with torch.no_grad(): x, y = batch(1000, g, True); C.append(float((f(x)[:, 4].argmax(1) == y).float().mean()))
    with torch.no_grad(): x, y = batch(2000, g, True); o, M = f(x, True); k = x[:, 5] == BIG; W = {n: [m[z][:, 0].mean(0).tolist() for m in M] for n, z in (('big', k), ('small', ~k))}
    print(layers, h, seed, place, round(C[-1], 3), flush=True); return dict(layers=layers, heads=h, seed=seed, place=place, right=C[-1], curve=C, look=W, steps=STEPS)
if __name__ == '__main__': json.dump([run(*a) for a in [(1, 1, 0), (1, 4, 0), (2, 1, 0), (2, 1, 1), (2, 1, 2), (2, 1, 0, False), (1, 8, 2, True, 5000)]], open(sys.argv[1], 'w'))
