"""reader.py FOLDER OUT.pt RESULT.json [steps] : a network that reads a digit in noise, at every strength of noise (Lecture 31).
How much of the digit is left after the ink has spread? The share of test pictures that it reads right, against the strength of the noise.
Trained on the first 50 000 pictures (500 people), tested on the test file (100 other people)."""
import json, math, sys, time, numpy as np, torch, torch.nn as nn, torch.nn.functional as f
from net import LOW, HIGH, pictures


class Reader(nn.Module):
    """three layers of walking neurons, each followed by a step of 2, then ten answers; the noise angle a multiplies and shifts every map"""
    def __init__(s, c=24):
        super().__init__(); s.c = nn.ModuleList([nn.Conv2d(1, c, 5, padding=2), nn.Conv2d(c, 2 * c, 3, padding=1), nn.Conv2d(2 * c, 4 * c, 3, padding=1)]); s.n = nn.ModuleList([nn.GroupNorm(8, c), nn.GroupNorm(8, 2 * c), nn.GroupNorm(8, 4 * c)])
        s.w = nn.Parameter(torch.arange(1, 9).float(), requires_grad=False); s.t = nn.ModuleList([nn.Linear(16, 2 * k) for k in (c, 2 * c, 4 * c)]); s.o = nn.Sequential(nn.Linear(4 * c * 9, 128), nn.ReLU(), nn.Linear(128, 10))
    def forward(s, z, a):
        t = a[:, None] * s.w; t = torch.cat([t.cos(), t.sin()], 1)
        for c, n, k in zip(s.c, s.n, s.t): u, v = k(t)[:, :, None, None].chunk(2, 1); z = f.max_pool2d(f.relu(n(c(z)) * (1 + u) + v), 2)
        return s.o(z.flatten(1))


def says(R, x, s, B=1000):
    """logarithms of the ten chances for pictures x with noise of strength s"""
    a = torch.atan(torch.as_tensor(float(s))); return torch.cat([f.log_softmax(R(x[i:i + B] * a.cos(), a.expand(len(x[i:i + B]))), 1) for i in range(0, len(x), B)])


if __name__ == '__main__':
    folder, out, res = sys.argv[1:4]; steps = int(sys.argv[4]) if len(sys.argv) > 4 else 4000; torch.manual_seed(0); g = torch.Generator().manual_seed(0); X, y = pictures(folder); mean, spread = float(X.mean()), float(X.std()); X = (X[:50000] - mean) / spread; y = y[:50000]
    T, t = pictures(folder, 'test'); T = (T - mean) / spread; R = Reader(); o = torch.optim.AdamW(R.parameters(), 2e-3, weight_decay=1e-3); t0 = time.time(); run = []
    for i in range(steps):
        for G in o.param_groups: G['lr'] = 2e-3 * min(1, (i + 1) / 200) * .5 * (1 + math.cos(math.pi * i / steps))
        k = torch.randint(50000, (128,), generator=g); a = LOW + (HIGH - LOW) * torch.rand(128, generator=g); x = X[k]; z = a.cos()[:, None, None, None] * x + a.sin()[:, None, None, None] * torch.randn(x.shape, generator=g)
        with torch.autocast('cpu', dtype=torch.bfloat16): L = f.cross_entropy(R(z, a).float(), y[k])
        o.zero_grad(); L.backward(); o.step(); run.append(L.item())
        if (i + 1) % 500 == 0: print('step %5d  loss %.3f  %.0f s' % (i + 1, np.mean(run[-500:]), time.time() - t0), flush=True)
    torch.save(dict(net=R.state_dict(), mean=mean, spread=spread), out); R.eval(); rows = []
    with torch.no_grad():
        for s in (.03, .25, .5, 1, 1.5, 2, 3, 4, 5, 6, 8, 10, 14, 20, 30, 60): n = T + s * torch.randn(T.shape, generator=g); rows.append((s, float((says(R, n, s).argmax(1) == t).float().mean()))); print('noise %5.2f  read right %.4f' % rows[-1], flush=True)
    json.dump(dict(mean=mean, spread=spread, right=rows, pictures=len(T)), open(res, 'w'))
