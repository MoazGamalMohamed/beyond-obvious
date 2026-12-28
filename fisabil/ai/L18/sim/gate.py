"""gate.py OUT.json : the gate z watched at work. T = 40 numbers by lot between -1 and 1; one of them, at a place by lot in the first ten, carries a mark. At the end: what was the marked number? A number between -1 and 1 cannot be held by two valleys: somebody has to keep it as it is.
Error = root mean square distance on 1000 new texts; saying always 0 gives .577. Then the values of z are read: at the mark, and at all other letters after it."""
import json, sys, time
import torch
from cells import Net
T, EARLY = 40, 10


def batch(n, g): v = 2 * torch.rand(n, T, generator=g) - 1; p = torch.randint(0, EARLY, (n,), generator=g); m = torch.zeros(n, T); m[torch.arange(n), p] = 1; return torch.stack([v, m], 2), p, v[torch.arange(n), p]


def read(N, X):
    h = torch.zeros(len(X), N.d); Z = []; H = []
    for t in range(T): h = N.step(h, X[:, t]); H.append(h); Z.append(getattr(N, 'z', None))
    return N.answer(h)[:, 0], Z, H


class Numbers(Net):
    """the same cells; the letter is now two numbers, value and mark, so U x is a real product"""
    def step(s, h, x):
        g = torch.tanh(h @ s.W + x @ s.U + s.b)
        if s.kind == 'plain': return g
        s.z = torch.sigmoid(h @ s.Wz + x @ s.Uz + s.bz); return (1 - s.z) * h + s.z * g


R = {}
for kind in ('plain', 'gated'):
    for seed in range(int(sys.argv[2]) if len(sys.argv) > 2 else 3):
        t0 = time.time(); N = Numbers(kind, 2, 1, d=8, seed=seed); g = torch.Generator().manual_seed(seed + 50); S = 4000
        for t in range(S): X, p, y = batch(64, g); a = read(N, X)[0]; N.learn(((a - y) ** 2).mean(), eta=.01 * (1 - t / S) + 1e-4)
        with torch.no_grad(): X, p, y = batch(1000, torch.Generator().manual_seed(9)); a, Z, H = read(N, X); e = ((a - y) ** 2).mean().sqrt().item()
        r = dict(error=e); 
        if kind == 'gated':
            Z, H = torch.stack(Z, 1), torch.stack(H, 1); at = Z[torch.arange(1000), p]; after = torch.arange(T)[None] > p[:, None]; no = torch.stack([Z[:, :, u][after].mean() for u in range(N.d)]); u = no.argmin().item(); i = 0
            r.update(door_mark=at.mean(0).tolist(), door_after=no.tolist(), best=u, place=p[i].item(), text=X[i, :, 0].tolist(), door=Z[i, :, u].tolist(), memory=H[i, :, u].tolist(), said=a[i].item(), true=y[i].item())
        R.setdefault(kind, []).append(r); print(kind, seed, round(e, 3), [round(v, 2) for v in r.get('door_mark', [])], [round(v, 3) for v in r.get('door_after', [])], round(time.time() - t0), flush=True)
json.dump(R, open(sys.argv[1], 'w'))
