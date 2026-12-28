"""roads.py WHAT DRAW.pt READER.pt FOLDER OUT.json : what the diffusion model of draw.py does on the way back from noise (Lecture 31). WHAT is one of
  see     three test digits with noise 0, 1, 2, 5, 8: what the network sees and what it estimates; and six of its training pictures with their names
  new     1000 pictures from new noise, no request: how sure is the reader, which digits come out, and what happens with fewer steps
  decide  stop on the way at noise s, go on twice with new kicks: is it the same digit? Theory (Bayes): the mean over x of sum_c P(c | x)^2, with P(c | x) of the reader, a network that never drew
  wish    ask for a digit (a request), with the request term multiplied by 1 + w: does it come, and how different are ten sevens?
  bayes   D(x, s | c) - D(x, s) = s^2 grad log P(c | x): the left side from the network that draws, the right side from the network that reads
  fool    the request term of the reader alone, without the score function of the pictures: a sure reader, and we see no digit"""
import json, sys, torch
from net import *
from reader import Reader, says
what, a, b, folder, out = sys.argv[1:6]; A, B = torch.load(a), torch.load(b); N = Eraser().to(memory_format=torch.channels_last); N.load_state_dict(A['net']); N.eval(); R = Reader(); R.load_state_dict(B['net']); R.eval(); torch.set_grad_enabled(what in ('bayes', 'fool')); g = torch.Generator().manual_seed(11); D = lambda x, s: clean(N, x, s)
snow = lambda n, s=60.: s * torch.randn((n, 1, 28, 28), generator=g); show = lambda x: ((x[:, 0] * A['spread'] + A['mean']).clamp(0, 1) * 255).round().to(torch.uint8).flatten(1).tolist(); read = lambda x: says(R, x, .03).exp()
if what == 'see':
    T, t = pictures(folder, 'test'); X, y = pictures(folder); T = (T - A['mean']) / A['spread']; r = dict(noise=[0, 1, 2, 5, 8], digits=[], lessons=[[show((X[k:k + 1] - A['mean']) / A['spread'])[0], int(y[k])] for k in (40213, 8120, 51337, 23305, 15002, 60 * 700 + 5)])
    for k in (1306, 2003, 3412): x = [T[k:k + 1] + s * torch.randn((1, 1, 28, 28), generator=g) for s in r['noise']]; r['digits'].append(dict(digit=int(t[k]), x=[show(v / (1 + s * s) ** .5)[0] for v, s in zip(x, r['noise'])], d=[show(D(v, max(s, .03)))[0] for v, s in zip(x, r['noise'])]))
if what == 'new':
    keep = []; S = strengths(100); x = back(D, snow(1000), S, 1., g, keep); p = read(x); r = dict(sure=float((p.max(1).values > .9).float().mean()), digits=torch.bincount(p.argmax(1), minlength=10).tolist(), pictures=show(x[:64]), steps=[])
    k = int(((p.argmax(1) == 7) & (p.max(1).values > .99)).nonzero()[0]); r['way'] = [(s, show(d[k:k + 1])[0], show(v[k:k + 1] / (1 + float(S[i + 1]) ** 2) ** .5)[0]) for i, (s, d, v) in enumerate(keep) if i % 3 == 0] + [(.03, show(x[k:k + 1])[0], show(x[k:k + 1])[0])]
    T, t = pictures(folder, 'test'); q = read((T - B['mean']) / B['spread']); r['test'] = float((q.max(1).values > .9).float().mean()); print('sure of the new pictures %.3f, of real ones %.3f; digits' % (r['sure'], r['test']), r['digits'])
    for n in (1, 2, 3, 5, 8, 12, 20, 30, 50, 100): x = back(D, snow(500), strengths(n)); p = read(x); r['steps'].append((n, float((p.max(1).values > .9).float().mean()), show(x[:6]))); print('steps %3d  sure %.3f' % r['steps'][-1][:2], flush=True)
if what == 'decide':
    r = dict(same=[], theory=[], pairs={}); S = strengths(100); keep = []; n = 400
    back(D, snow(n), S, 1., g, keep)
    for i in [int(k) for k in sys.argv[6].split(',')] if len(sys.argv) > 6 else (0, 1, 2, 4, 6, *range(8, 100, 4)):          # where to stop
        s, x = float(S[i + 1]), keep[i][2]
        if s > 40 or s < .4: continue
        e1, e2 = (back(D, x, S[i + 1:], 1., g) for _ in range(2)); u, v = read(e1).argmax(1), read(e2).argmax(1); q = says(R, x, s).exp(); k = (u != v).nonzero()[:3, 0] if s > 4 else torch.arange(3); r['pairs'][round(s, 2)] = [show(x[k] / (1 + s * s) ** .5), show(e1[k]), show(e2[k])]; r['same'].append((s, float((u == v).float().mean()))); r['theory'].append((s, float((q ** 2).sum(1).mean()))); print('noise %5.2f  the same digit twice %.3f, expected from the reader %.3f' % (s, r['same'][-1][1], r['theory'][-1][1]), flush=True)
if what == 'wish':
    r = dict(rows=[]); X, y = pictures(folder); X = (X - A['mean']) / A['spread']; v0 = float(torch.stack([X[y == c].var(0).sum() for c in range(10)]).mean())
    for w in (0, .5, 1, 2, 4, 8):
        c = torch.arange(10).repeat(50); x = back(lambda x, s: clean(N, x, s, c, w), snow(500), strengths(50), 1., g); p = read(x); hit = float((p.argmax(1) == c).float().mean()); v = float(torch.stack([x[c == k].var(0).sum() for k in range(10)]).mean()) / v0
        r['rows'].append((w, hit, float(p[torch.arange(500), c].mean()), v)); r[f'pictures{w}'] = show(x[c == 7][:12]) + show(x[c == 4][:12]); print('w %.1f  the requested digit %.3f, variance among pictures of one digit, against real ones %.3f' % (w, hit, v), flush=True)
if what == 'bayes':
    r = dict(rows=[]); T, t = pictures(folder, 'test'); T = ((T - A['mean']) / A['spread'])[:500]; t = t[:500]
    for s in (.5, 1, 2, 3, 4, 6, 8, 12):
        x = T + s * torch.randn(T.shape, generator=g); c = torch.randint(10, (500,), generator=g); u = (clean(N, x, s, c) - clean(N, x, s)).flatten(1); z = x.clone().requires_grad_(); (h,) = torch.autograd.grad(says(R, z, s)[torch.arange(500), c].sum(), z); h = s * s * h.flatten(1)
        r['rows'].append((s, float(torch.cosine_similarity(u, h).median()), float((u * h).sum() / (h * h).sum()), float((u * h).sum() / (u.norm() * h.norm())))); print('noise %5.2f  angle: cosine %.3f (middle of the pictures), %.3f (all together), slope %.3f' % (s, r['rows'][-1][1], r['rows'][-1][3], r['rows'][-1][2]), flush=True)
if what == 'fool':                                                              # noise as strong as a picture; eight steps of length .4 along the slope: together 3.2, against a length of 28 for the noise
    x = torch.randn((20, 1, 28, 28), generator=g); c = torch.full((20,), 7); rows = []; first = show(x[:8])
    for i in range(9):
        z = x.clone().requires_grad_(); l = says(R, z, .03)[torch.arange(20), c]; (h,) = torch.autograd.grad(l.sum(), z); p = l.exp().detach(); rows.append((i, float(p.mean()), float(p.min()))); x = x + .4 * h / h.flatten(1).norm(dim=1)[:, None, None, None].clamp_min(1e-9) if i < 8 else x
    r = dict(rows=rows, first=first, pictures=show(x[:8])); print('after %d steps the reader says seven with chance %.4f; the smallest of twenty %.4f' % rows[-1])
json.dump(r, open(out, 'w')); print('written', out)
