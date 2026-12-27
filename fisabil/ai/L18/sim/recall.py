"""recall.py OUT.json [quick] : the first letter is a key (one of 8), then T letters that mean nothing, then a question mark: which key was it? Guessing gives 1/8. Every network gets the same number of steps."""
import json, sys, time
import torch
from cells import Net
K, NOISE = 8, 4; ASK = K + NOISE


def batch(n, T, g): k = torch.randint(0, K, (n,), generator=g); return torch.cat([k[:, None], torch.randint(K, K + NOISE, (n, T), generator=g), torch.full((n, 1), ASK)], 1), k


def train(kind, T, seed, steps=4000, start='small', n=64):
    N = Net(kind, K + NOISE + 1, K, seed=seed, start=start); g = torch.Generator().manual_seed(100 + seed)
    for t in range(steps):
        X, k = batch(n, T, g); L = torch.nn.functional.cross_entropy(N.answer(N.read(X)), k); N.learn(L)
        if t % 100 == 99 and L.item() < .003: break
    with torch.no_grad(): X, k = batch(1000, T, torch.Generator().manual_seed(9)); return N, float((N.answer(N.read(X)).argmax(1) == k).float().mean()), t + 1


if __name__ == '__main__':
    R = {}; t0 = time.time()
    for T in ([5, 20, 40] if len(sys.argv) > 2 else [5, 10, 15, 20, 30, 40, 60, 100]):
        for name, kind, start in (('plain', 'plain', 'small'), ('turned', 'plain', 'turn'), ('gated', 'gated', 'small')):
            r = [train(kind, T, s, start=start)[1:] for s in range(1 if len(sys.argv) > 2 else 3)]; R.setdefault(name, {})[T] = r; print(T, name, r, round(time.time() - t0), flush=True)
        json.dump(R, open(sys.argv[1], 'w'))
