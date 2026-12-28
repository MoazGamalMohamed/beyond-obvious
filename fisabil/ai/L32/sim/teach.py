"""teach.py LETTERS.npy OUT.json [steps] : a student (3 layers, vectors of length 96: 0.35 million weights) that may read ONE million letters only, three ways:
   hard   : from the letters that came (cross entropy with the true next letter): the usual training
   soft   : from the probabilities of a teacher, the big model of Lecture 24 (4.8 million weights): cross entropy with its whole distribution p
   plenty : from the letters, with fresh text at every step (no shortage): what this student reaches when letters are not scarce
The same windows, steps, learning rate and order for hard and soft; the test text is the 200 unseen windows of Lectures 24 and 27.
Symbols of the notes: p = the teacher's distribution of the next letter, q = the student's, z = the student's scores (q = softmax z), y = the letter that came (as a one-hot vector).
Also checked, on the teacher's own numbers: the gradient of the soft loss with respect to the scores is q - p, the mean of the hard gradients q - y
over letters y drawn from p, whose spread (sum of the variances of its 38 numbers) is 1 - sum p^2 at every position."""
import json, math, sys, time, numpy as np, torch, torch.nn.functional as F
from common import *

D, SHAPE, B, LR, EVERY = int(__import__('os').environ.get('LETTERS', 1_000_000)), (3, 96, 3), 32, 1e-3, 200      # LETTERS: a smaller number for a quick try


def student(seed=0): torch.manual_seed(seed); return GPT(V, T, SHAPE[1], SHAPE[2], SHAPE[0])


def train(how, Z, Y, Lp, X, steps, log):
    """how = hard, soft or plenty; Y = the fixed windows of the D letters, Lp = the teacher's log-probabilities ln p on them (float16)"""
    f = student(); opt = torch.optim.AdamW(f.parameters(), LR, betas=(.9, .95), weight_decay=.1); warm = 300
    sch = torch.optim.lr_scheduler.LambdaLR(opt, lambda i: min(1, (i + 1) / warm) * (.1 + .9 * .5 * (1 + math.cos(math.pi * min(i, steps) / steps)))); r = np.random.default_rng(0); t0 = time.time()
    for i in range(steps + 1):
        if i % EVERY == 0: f.eval(); s = test_loss(f, X); f.train(); log.append((i, s)); print('  %-6s step %5d  test %.4f  %.0f s' % (how, i, s, time.time() - t0), flush=True)
        if i == steps: break
        if how == 'plenty': x = windows(Z, B, 0, len(Z) - 3_000_000, int(r.integers(1 << 62))); loss = F.cross_entropy(f(x[:, :-1]).flatten(0, 1), x[:, 1:].flatten())
        else:
            k = torch.from_numpy(r.integers(0, len(Y), B)); x = Y[k]; S = f(x[:, :-1]).flatten(0, 1)
            loss = F.cross_entropy(S, x[:, 1:].flatten()) if how == 'hard' else -(torch.softmax(Lp[k].float(), -1).flatten(0, 1) * torch.log_softmax(S, -1)).sum(-1).mean()
        opt.zero_grad(); loss.backward(); torch.nn.utils.clip_grad_norm_(f.parameters(), 1.); opt.step(); sch.step()
    return f


if __name__ == '__main__':
    torch.set_num_threads(int(__import__('os').environ.get('OMP_NUM_THREADS', '4'))); Z = letters(sys.argv[1]); X = test_text(Z); steps = int(sys.argv[3]) if len(sys.argv) > 3 else 4000; t0 = time.time()
    Y = torch.from_numpy(np.stack([Z[i:i + T + 1] for i in range(0, D - T, T)]).astype(np.int64)); P, _ = load('big')         # the D letters cut into windows of 129 letters (one letter shared)
    with torch.no_grad(): Lp = torch.cat([torch.log_softmax(P(y[:, :-1]).float(), -1).half() for y in Y.split(50)])
    p = torch.softmax(Lp.float(), -1); H = float(-(p * Lp.float()).sum(-1).mean() / math.log(2)); coll = float((p ** 2).sum(-1).mean()); hard = float(-Lp.float().gather(2, Y[:, 1:, None]).mean() / math.log(2))
    out = dict(D=D, shape=SHAPE, steps=steps, windows=len(Y), student=size(student()), teacher=dict(weights=size(P), test=test_loss(P, X), entropy=H, collision=coll, on_letters=hard)); print('teacher on the %d windows: entropy %.3f bits, loss on the letters %.3f, sum p^2 %.3f' % (len(Y), H, hard, coll), flush=True)
    z = torch.randn(4000, V, dtype=torch.float64, requires_grad=True); pp = p.flatten(0, 1)[:4000].double(); pp = pp / pp.sum(-1, keepdim=True); L = -(pp * torch.log_softmax(z, -1)).sum(-1).sum(); L.backward(); q = torch.softmax(z.detach(), -1)
    g = torch.Generator().manual_seed(0); y = torch.multinomial(pp, 1000, replacement=True, generator=g); e = F.one_hot(y, V).double(); G = q[:, None, :] - e     # hard gradients q - y, 1000 letters per position
    out['check'] = dict(soft_minus_formula=float((z.grad - (q - pp)).abs().max()), mean_hard_minus_soft=float((G.mean(1) - (q - pp)).abs().mean()), spread=float(G.var(1, unbiased=False).sum(-1).mean()), spread_formula=float((1 - (pp ** 2).sum(-1)).mean()))
    print('check', out['check'], flush=True); out['runs'] = {}
    for how in ('hard', 'soft', 'plenty'): log = []; train(how, Z, Y, Lp, X, steps, log); out['runs'][how] = log
    out['seconds'] = time.time() - t0; json.dump(out, open(sys.argv[2], 'w'), indent=1); print('%.0f s' % out['seconds'])
