"""net.py: the network that removes noise (Lecture 31), and the way back from noise to a picture.

A picture is a vector x0 of 784 numbers (mean 0 and standard deviation 1 over the whole training set). Noise of standard deviation s (sigma) makes x = x0 + s z, z drawn from the normal distribution.
The best estimate x0_hat of x0 from x, when the error is squared, is the conditional expectation, the mean of all the clean pictures that could have given x: x0_hat(x, s), here D(x, s). Tweedie: x0_hat = x + s^2 grad ln p_s(x).
So one network that removes noise knows the score function grad ln p_s = (x0_hat - x) / s^2 at every sigma.

What the network sees and says: with s = tan(a), it reads z = x cos(a) (size 1 at every angle) and the angle a, and answers F; D = cos(a) z + sin(a) F.
Its target is F = (x0 - cos(a) z) / sin(a) = sin(a) x0 - cos(a) n: size 1 at every angle. (Salimans & Ho 2022 call -F "v".)"""
import math, numpy as np, torch, torch.nn as nn, torch.nn.functional as f
LOW, HIGH = math.atan(.03), math.atan(60.)                                   # the smallest and the largest noise


class Level(nn.Module):
    """layer normalization (Lecture 14): at every place the numbers of all channels get mean 0 and standard deviation 1"""
    def __init__(s, c): super().__init__(); s.n = nn.LayerNorm(c)
    def forward(s, x): return s.n(x.permute(0, 2, 3, 1)).permute(0, 3, 1, 2)


class Block(nn.Module):
    """two convolutional layers beside a skip connection (Lectures 15 and 14); sigma and the requested digit are added to every channel"""
    def __init__(s, a, b, e):
        super().__init__(); s.n1, s.c1, s.e, s.n2, s.c2 = Level(a), nn.Conv2d(a, b, 3, padding=1), nn.Linear(e, b), Level(b), nn.Conv2d(b, b, 3, padding=1); s.k = nn.Conv2d(a, b, 1) if a != b else nn.Identity(); nn.init.zeros_(s.c2.weight); nn.init.zeros_(s.c2.bias)
    def forward(s, x, e): return s.k(x) + s.c2(f.silu(s.n2(s.c1(f.silu(s.n1(x))) + s.e(e)[:, :, None, None])))


class Eraser(nn.Module):
    """an hourglass: 28 x 28, then 14 x 14, then 7 x 7 and back, with skip connections between equal sizes (U-Net, Ronneberger et al. 2015)"""
    def __init__(s, c=32, e=96):
        super().__init__(); s.w = nn.Parameter(torch.arange(1, 17).float(), requires_grad=False); s.t = nn.Sequential(nn.Linear(32, e), nn.SiLU(), nn.Linear(e, e)); s.y = nn.Embedding(11, e)   # 10 = no request
        s.i, s.a, s.d1, s.b, s.d2 = nn.Conv2d(1, c, 3, padding=1), Block(c, c, e), nn.Conv2d(c, 2 * c, 3, 2, 1), Block(2 * c, 2 * c, e), nn.Conv2d(2 * c, 3 * c, 3, 2, 1); s.m1, s.m2 = Block(3 * c, 3 * c, e), Block(3 * c, 3 * c, e)
        s.u1, s.g, s.u2, s.h = nn.Conv2d(3 * c, 2 * c, 1), Block(4 * c, 2 * c, e), nn.Conv2d(2 * c, c, 1), Block(2 * c, c, e); s.n, s.o = Level(c), nn.Conv2d(c, 1, 3, padding=1); nn.init.zeros_(s.o.weight); nn.init.zeros_(s.o.bias)
    def forward(s, z, a, y):
        t = a[:, None] * s.w; e = f.silu(s.t(torch.cat([t.cos(), t.sin()], 1)) + s.y(y)); up = lambda v: f.interpolate(v, scale_factor=2)
        p = s.a(s.i(z), e); q = s.b(s.d1(p), e); r = s.m2(s.m1(s.d2(q), e), e); q = s.g(torch.cat([up(s.u1(r)), q], 1), e); p = s.h(torch.cat([up(s.u2(q)), p], 1), e); return s.o(f.silu(s.n(p)))


def pictures(folder, part='train'):
    d = np.load(f'{folder}/{part}.npz'); return torch.tensor(d['X'].reshape(-1, 1, 28, 28), dtype=torch.float32) / 255, torch.tensor(d['y'].astype(int))


def train(X, y, steps, seed=0, c=32, B=128, lr=2e-3, drop=.15, say=500, log=None):
    """X: pictures already of mean 0 and standard deviation 1. Squared error on F; the request (the name of the digit) is hidden with probability drop, so the same network also learns the pictures without a request. Returns the running mean of the weights."""
    torch.manual_seed(seed); g = torch.Generator().manual_seed(seed); N = Eraser(c).to(memory_format=torch.channels_last); M = Eraser(c).to(memory_format=torch.channels_last); M.load_state_dict(N.state_dict())
    o = torch.optim.AdamW(N.parameters(), lr, betas=(.9, .99), weight_decay=1e-4); run = []; n = len(X)
    for i in range(steps):
        for G in o.param_groups: G['lr'] = lr * min(1, (i + 1) / 200) * .5 * (1 + math.cos(math.pi * i / steps))
        k = torch.randint(n, (B,), generator=g); x0 = X[k]; w = y[k].clone(); w[torch.rand(B, generator=g) < drop] = 10; a = LOW + (HIGH - LOW) * (torch.arange(B) + torch.rand(1, generator=g)) / B; C, S = a.cos()[:, None, None, None], a.sin()[:, None, None, None]
        e = torch.randn(x0.shape, generator=g); z = (C * x0 + S * e).to(memory_format=torch.channels_last)
        with torch.autocast('cpu', dtype=torch.bfloat16): F = N(z, a, w)
        L = ((F.float() - (S * x0 - C * e)) ** 2).mean(); o.zero_grad(); L.backward(); nn.utils.clip_grad_norm_(N.parameters(), 1.); o.step(); run.append(L.item()); m = min(.999, (i + 1) / (i + 10))
        with torch.no_grad():
            for p, q in zip(M.parameters(), N.parameters()): p.lerp_(q, 1 - m) if p.requires_grad else None
        if say and (i + 1) % say == 0: print('   step %5d  loss %.4f' % (i + 1, np.mean(run[-say:])), flush=True); log is not None and log.append((i + 1, float(np.mean(run[-say:]))))
    return M.eval()


@torch.no_grad()
def clean(N, x, s, y=None, w=0., B=500):
    """D(x, s) = x0_hat: the estimate of the picture without its noise. With a request y and w > 0 the request term is multiplied by 1 + w (classifier-free guidance)."""
    out = []; s = torch.as_tensor(float(s)); a = torch.atan(s); y = torch.full((len(x),), 10) if y is None else y
    for i in range(0, len(x), B):
        z = (x[i:i + B] * a.cos()).to(memory_format=torch.channels_last); A = a.expand(len(z)); D = lambda q: a.cos() * z + a.sin() * N(z, A, q).float(); v = D(y[i:i + B])
        out.append(v + w * (v - D(torch.full((len(z),), 10))) if w else v)
    return torch.cat(out).contiguous()


def strengths(n, low=.03, high=60.): return torch.tan(torch.linspace(math.atan(high), math.atan(low), n + 1))


@torch.no_grad()
def back(D, x, S, kicks=0., g=None, keep=None):
    """the way back: x has noise of standard deviation S[0]; at every step estimate the clean picture and go only a part of the way to it. D(x, s) gives the estimate x0_hat.
    kicks = 0: no random kicks on the way. kicks = 1: the full reversed diffusion (Anderson 1982). In between: a part of the noise is drawn anew (Song et al. 2021)."""
    for i in range(len(S) - 1):
        s, t = S[i], S[i + 1]; d = D(x, s); u = kicks * t * (1 - t ** 2 / s ** 2).sqrt(); x = d + (t ** 2 - u ** 2).sqrt() / s * (x - d); x = x + u * torch.randn(x.shape, generator=g) if kicks else x
        if keep is not None: keep.append((float(s), d.clone(), x.clone()))
    return D(x, S[-1])
