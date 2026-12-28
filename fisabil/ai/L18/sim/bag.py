"""bag.py OUT.json : one hidden state of d numbers for a whole text. n random digits are read, then the network says them again in the same order. How many can it carry? Share of right digits on 1000 new texts; guessing gives 1/10."""
import json, sys, time
import torch
from cells import Net
R = {}; t0 = time.time(); STEPS = int(sys.argv[2]) if len(sys.argv) > 2 else 4000


def run(N, n, m, g):
    D = torch.randint(0, 10, (m, n), generator=g); h = N.read(D); O = []; q = torch.full((m,), 10)
    for _ in range(n): h = N.step(h, q); O.append(N.answer(h))
    return torch.stack(O, 1), D


for d in (16, 64):
    for n in (2, 4, 6, 8, 12, 16, 24):
        N = Net('gated', 11, 10, d=d, seed=1); g = torch.Generator().manual_seed(3)
        for t in range(STEPS):
            O, D = run(N, n, 64, g); L = torch.nn.functional.cross_entropy(O.flatten(0, 1), D.flatten()); N.learn(L, eta=.005 * (1 - t / STEPS) + 1e-4)
            if t % 200 == 199 and L.item() < .002: break
        with torch.no_grad(): O, D = run(N, n, 1000, torch.Generator().manual_seed(8)); ok = O.argmax(2) == D
        R.setdefault(d, {})[n] = dict(digit=ok.float().mean().item(), all=ok.all(1).float().mean().item(), place=ok.float().mean(0).tolist(), steps=t + 1); print(d, n, round(R[d][n]['digit'], 3), round(R[d][n]['all'], 3), t + 1, round(time.time() - t0), flush=True)
        json.dump(R, open(sys.argv[1], 'w'))
