"""experts.py LETTERS.npy OUT.json [steps] : a mixture of experts against a dense model with the same cost per letter.
   dense   : the small model of Lecture 24 (2 layers, vectors of length 64, 4 heads): one feed-forward network per layer (64 -> 256 -> 64)
   experts : the same, but every layer has E = 8 feed-forward networks (experts) and a router (a softmax over 8 scores); each letter goes to ONE expert,
             the one with the largest router probability, whose output is multiplied by that probability (Switch Transformer, Fedus et al. 2022).
             Balance term added to the loss: lambda E sum_i f_i P_i, lambda = 0.01, f_i = share of letters sent to expert i, P_i = mean router probability of expert i
   greedy  : the same experts without the balance term
Measured: test loss along the way; weights; operations per letter counted by torch for dense and experts; the share of letters of every expert,
the effective number of experts 1 / sum f_i^2 and the balance term E sum f_i^2 = E / (effective number); which signs each expert of the first layer takes."""
import json, math, sys, time, numpy as np, torch, torch.nn.functional as F
from torch import nn
from common import *

E, SHAPE, B, LR, EVERY, LAM = 8, (2, 64, 4), 32, 1e-3, 500, .01


class Experts(nn.Module):
    def __init__(s, d, E, L):
        super().__init__(); s.E = E; s.gate = nn.Linear(d, E, bias=False); s.ex = nn.ModuleList(nn.Sequential(nn.Linear(d, 4 * d), nn.GELU(), nn.Linear(4 * d, d)) for _ in range(E))
        for n, p in s.named_parameters():
            if p.dim() == 2: nn.init.normal_(p, 0, .02 / math.sqrt(2 * L) if n.endswith('2.weight') else .02)
            else: nn.init.zeros_(p)
    def forward(s, X):
        x = X.reshape(-1, X.shape[-1]); P = torch.softmax(s.gate(x), -1); w, i = P.max(-1); out = torch.zeros_like(x)
        for e in range(s.E):
            m = (i == e).nonzero()[:, 0]
            if len(m): out = out.index_add(0, m, w[m, None] * s.ex[e](x[m]))
        s.f = torch.bincount(i, minlength=s.E).float() / len(i); s.P = P.mean(0); s.i = i; return out.reshape(X.shape)
    def balance(s): return s.E * (s.f * s.P).sum()


def model(kind, seed=0):
    torch.manual_seed(seed); L, d, h = SHAPE; f = GPT(V, T, d, h, L)
    if kind != 'dense':
        for b in f.layers: b.feed_forward = Experts(d, E, L)
    return f


def train(kind, Z, X, steps, log):
    f = model(kind); opt = torch.optim.AdamW(f.parameters(), LR, betas=(.9, .95), weight_decay=.1); warm = 300; r = np.random.default_rng(0); t0 = time.time()
    sch = torch.optim.lr_scheduler.LambdaLR(opt, lambda i: min(1, (i + 1) / warm) * (.1 + .9 * .5 * (1 + math.cos(math.pi * min(i, steps) / steps))))
    for i in range(steps + 1):
        if i % EVERY == 0: f.eval(); s = test_loss(f, X); f.train(); log.append((i, s)); print('  %-7s step %5d  test %.4f  %.0f s' % (kind, i, s, time.time() - t0), flush=True)
        if i == steps: break
        x = windows(Z, B, 0, len(Z) - 3_000_000, int(r.integers(1 << 62))); loss = f.loss(x)
        if kind == 'experts': loss = loss + LAM * sum(b.feed_forward.balance() for b in f.layers)
        opt.zero_grad(); loss.backward(); torch.nn.utils.clip_grad_norm_(f.parameters(), 1.); opt.step(); sch.step()
    return f


if __name__ == '__main__':
    torch.set_num_threads(int(__import__('os').environ.get('OMP_NUM_THREADS', '4'))); Z = letters(sys.argv[1]); X = test_text(Z); steps = int(sys.argv[3]) if len(sys.argv) > 3 else 6000; t0 = time.time(); out = dict(E=E, shape=SHAPE, steps=steps, lam=LAM)
    from torch.utils.flop_counter import FlopCounterMode
    for kind in ('dense', 'experts', 'greedy'):
        log = []; f = train(kind, Z, X, steps, log); f.eval(); row = dict(log=log, weights=size(f))
        with FlopCounterMode(display=False) as fc, torch.no_grad(): f(X[:10, :-1])
        row['flops_per_letter'] = fc.get_total_flops() / X[:10, :-1].numel()
        if kind != 'dense':
            with torch.no_grad(): f(X[:, :-1])
            row['layers'] = []
            for b in f.layers:
                fr = b.feed_forward.f.numpy(); row['layers'].append(dict(share=fr.tolist(), effective=float(1 / (fr ** 2).sum()), balance=float(E * (fr ** 2).sum())))
            sign = X[:, :-1].flatten(); i = f.layers[0].feed_forward.i; row['signs'] = [[(ABC[c], round(float(((sign == c) & (i == e)).sum()) / max(1, int((i == e).sum())), 3)) for c in torch.bincount(sign[i == e], minlength=V).argsort(descending=True)[:4].tolist()] for e in range(E)]
        out[kind] = row; print(kind, {k: v for k, v in row.items() if k not in ('log', 'signs')}, flush=True)
    out['seconds'] = time.time() - t0; json.dump(out, open(sys.argv[2], 'w'), indent=1); print('%.0f s' % out['seconds'])
