"""roads.py WHAT DRAW.pt READER.pt FOLDER OUT.json : what the machine of draw.py does on the way back from noise (Lecture 31). WHAT is one of
  new     1000 pictures from new noise, no wish: how sure is the reader, which digits come out, and what happens with fewer steps
  decide  stop on the way at noise s, go on twice with new kicks: is it the same digit? Theory (Bayes): the mean over x of sum_c P(c | x)^2, with P(c | x) of the reader, a network that never drew;
          and the first moment of choice, s^2 = the largest variance of the cloud of pictures (largest eigenvalue of its covariance)
  wish    ask for a digit, with the pull of the wish made (1 + w) times stronger: does it come, and how different are ten sevens?
  bayes   D(x, s | c) - D(x, s) = s^2 grad log P(c | x): the left side from the machine that draws, the right side from the network that reads
  fool    the pull of the reader alone, without the force of the pictures: a sure reader and no digit"""
import json, sys, torch
from net import *
from reader import Reader, says
what, a, b, folder, out = sys.argv[1:6]; A, B = torch.load(a), torch.load(b); N = Eraser().to(memory_format=torch.channels_last); N.load_state_dict(A['net']); N.eval(); R = Reader(); R.load_state_dict(B['net']); R.eval(); g = torch.Generator().manual_seed(11); D = lambda x, s: clean(N, x, s)
snow = lambda n, s=60.: s * torch.randn((n, 1, 28, 28), generator=g); show = lambda x: ((x[:, 0] * A['spread'] + A['mean']).clamp(0, 1) * 255).round().to(torch.uint8).flatten(1).tolist(); read = lambda x: says(R, x, .03).exp()
if what == 'new':
    keep = []; S = strengths(100); x = back(D, snow(1000), S, 1., g, keep); p = read(x); r = dict(sure=float((p.max(1).values > .9).float().mean()), digits=torch.bincount(p.argmax(1), minlength=10).tolist(), pictures=show(x[:64]), way=[(s, show(d[:12]), show(v[:12] / (1 + s * s) ** .5)) for s, d, v in keep[::5]], steps=[])
    T, t = pictures(folder, 'test'); q = read((T - B['mean']) / B['spread']); r['test'] = float((q.max(1).values > .9).float().mean()); print('sure of the new pictures %.3f, of real ones %.3f; digits' % (r['sure'], r['test']), r['digits'])
    for n in (1, 2, 3, 5, 8, 12, 20, 30, 50, 100): x = back(D, snow(500), strengths(n)); p = read(x); r['steps'].append((n, float((p.max(1).values > .9).float().mean()), show(x[:6]))); print('steps %3d  sure %.3f' % r['steps'][-1][:2], flush=True)
if what == 'decide':
    X, y = pictures(folder); X = ((X - A['mean']) / A['spread']).flatten(1); C = torch.cov(X.T); e = torch.linalg.eigvalsh(C); r = dict(largest=float(e[-1]), top=e[-6:].flip(0).tolist(), start=float(e[-1]) ** .5, same=[], theory=[]); S = strengths(100); keep = []; n = 400
    # the largest spread of the ten mean pictures alone: the part of the cloud that separates the digits
    M = torch.stack([X[y == c].mean(0) for c in range(10)]); f10 = torch.stack([(y == c).float().mean() for c in range(10)]); m = (f10[:, None] * M).sum(0); r['between'] = float(torch.linalg.eigvalsh(((M - m) * f10[:, None]).T @ (M - m))[-1])
    back(D, snow(n), S, 1., g, keep); print('largest variance %.1f: s = %.2f; between the ten means %.1f: s = %.2f' % (r['largest'], r['start'], r['between'], r['between'] ** .5))
    for i in range(0, 100, 4):
        s, x = float(S[i + 1]), keep[i][2]
        if s > 40 or s < .4: continue
        u, v = (read(back(D, x, S[i + 1:], 1., g)).argmax(1) for _ in range(2)); q = says(R, x, s).exp(); r['same'].append((s, float((u == v).float().mean()))); r['theory'].append((s, float((q ** 2).sum(1).mean()))); print('noise %5.2f  the same digit twice %.3f, expected from the reader %.3f' % (s, r['same'][-1][1], r['theory'][-1][1]), flush=True)
if what == 'wish':
    r = dict(rows=[]); X, y = pictures(folder); X = (X - A['mean']) / A['spread']; v0 = float(torch.stack([X[y == c].var(0).sum() for c in range(10)]).mean())
    for w in (0, .5, 1, 2, 4, 8):
        c = torch.arange(10).repeat(50); x = back(lambda x, s: clean(N, x, s, c, w), snow(500), strengths(50), 1., g); p = read(x); hit = float((p.argmax(1) == c).float().mean()); v = float(torch.stack([x[c == k].var(0).sum() for k in range(10)]).mean()) / v0
        r['rows'].append((w, hit, float(p[torch.arange(500), c].mean()), v)); r[f'pictures{w}'] = show(x[c == 7][:12]) + show(x[c == 4][:12]); print('w %.1f  the wished digit %.3f, variance among pictures of one digit, against real ones %.3f' % (w, hit, v), flush=True)
if what == 'bayes':
    r = dict(rows=[]); T, t = pictures(folder, 'test'); T = ((T - A['mean']) / A['spread'])[:500]; t = t[:500]
    for s in (.5, 1, 2, 3, 4, 6, 8, 12):
        x = T + s * torch.randn(T.shape, generator=g); c = torch.randint(10, (500,), generator=g); u = (clean(N, x, s, c) - clean(N, x, s)).flatten(1); z = x.clone().requires_grad_(); (h,) = torch.autograd.grad(says(R, z, s)[torch.arange(500), c].sum(), z); h = s * s * h.flatten(1)
        r['rows'].append((s, float(torch.cosine_similarity(u, h).median()), float((u * h).sum() / (h * h).sum()), float((u * h).sum() / (u.norm() * h.norm())))); print('noise %5.2f  angle: cosine %.3f (middle of the pictures), %.3f (all together), slope %.3f' % (s, r['rows'][-1][1], r['rows'][-1][3], r['rows'][-1][2]), flush=True)
if what == 'fool':
    x = .3 * torch.randn((20, 1, 28, 28), generator=g); c = torch.full((20,), 7); rows = []
    for i in range(201):
        z = x.clone().requires_grad_(); l = says(R, z, .03)[torch.arange(20), c]; (h,) = torch.autograd.grad(l.sum(), z); rows.append((i, float(l.exp().mean().detach()))); x = x + .4 * h / h.flatten(1).norm(dim=1)[:, None, None, None].clamp_min(1e-9)
    r = dict(rows=rows[::10], pictures=show(x[:8])); print('after %d steps the reader says seven with chance %.4f' % rows[-1])
json.dump(r, open(out, 'w')); print('written', out)
