"""bits.py LETTERS.npy OUT.json : the weights of trained models rounded to a grid of 2^b levels, b = 8 ... 2.
Rounding: a group of G = 64 neighbouring weights (along the input of a layer) shares one grid that runs from its smallest to its largest weight:
2^b levels, step Delta = (max - min) / (2^b - 1). The grid costs two numbers of 16 bits per group, 32 / G = 0.5 bit more for every weight.
Every matrix is rounded (the four of attention, the two of the feed-forward network, the embedding matrix, the matrix of positions); layer norms and biases stay (16 bits counted).
Measured, each against its formula:
  weights : mean square error of a weight                       against  Delta^2 / 12 (the extremes of a group are kept exactly)
  outputs : mean square error of every layer's output on real text against  sum_i (Delta_i^2 / 12) x_i^2   (independent errors: variances add)
  test    : rise of the loss on the 200 test windows             against  the Taylor expansion g.e + (1/2) e.H.e (g, H: gradient and Hessian of the test loss)
            and against the law K / (2 (2^b - 1)^2) expected for random rounding errors, K = sum_i H_ii r_i^2 / 12 (Hutchinson)
  family  : test loss against memory for six model sizes and every b: which number of bits is best for a given memory?
  groups  : the same model at 4 and 3 bits with groups of 16, 64, 256 weights and one grid for a whole matrix"""
import json, math, sys, time, numpy as np, torch, torch.nn.functional as F
from common import *

G, BITS = 64, (8, 6, 5, 4, 3, 2)


def groups(W, g=G):
    """the weights in groups of g along the last axis (g = 0: the whole matrix is one group), the smallest and largest weight of every group"""
    Wg = W.reshape(1, -1) if g == 0 else W.reshape(-1, g); return Wg, Wg.min(1, keepdim=True).values, Wg.max(1, keepdim=True).values


def spread(W, g=G):
    """m_i r_i^2 / 12 for every weight: r = range of its group, m = 0 for the two extremes of a group (they lie on the grid). At b bits, c_i = this / (2^b - 1)^2."""
    Wg, lo, hi = groups(W, g); s = ((hi - lo) ** 2 / 12).expand_as(Wg).clone(); s[(Wg == lo) | (Wg == hi)] = 0.; return s.reshape(W.shape)


def grid(W, b, g=G):
    """W rounded to 2^b levels per group of g weights; returns the rounded matrix and c = Delta^2 / 12 for every weight (0 for the extremes)"""
    Wg, lo, hi = groups(W, g); D = (hi - lo).clamp_min(1e-12) / (2 ** b - 1); Q = lo + torch.round((Wg - lo) / D) * D
    return Q.reshape(W.shape), spread(W, g) / (2 ** b - 1) ** 2


def matrices(f): return [(n, p) for n, p in f.named_parameters() if p.dim() == 2]


def clone(f):
    """a fresh copy of model f (same shape, same weights)"""
    h = GPT(V, f.T, f.embedding.weight.shape[1], f.layers[0].attention.h, len(f.layers)); h.load_state_dict(f.state_dict()); h.eval()
    for p in h.parameters(): p.requires_grad_(False)
    return h


def rounded(f, b, g=G):
    """a copy of model f with every matrix rounded; returns the copy, the variance c of every rounded weight, and the memory in bits"""
    h = clone(f); C = {}; mem = 0
    for (n, p), (_, q) in zip(matrices(f), matrices(h)):
        if b >= 16: q.data = p.data.to(torch.bfloat16).float(); C[n] = None; mem += 16 * p.numel(); continue
        q.data, C[n] = grid(p.data, b, g); mem += p.numel() * (b + (32 / g if g else 32 / p.numel()))
    mem += 16 * sum(p.numel() for p in f.parameters() if p.dim() != 2); return h, C, mem


def layer_outputs(f, h, C, X):
    """measured mean square change of every linear layer's output against sum_i c_i x_i^2 on the real inputs of that layer"""
    rows = []; got = {}
    hooks = [m.register_forward_hook(lambda m, i, o, n=n: got.__setitem__(n, i[0].detach().reshape(-1, i[0].shape[-1]))) for n, m in f.named_modules() if isinstance(m, torch.nn.Linear)]
    with torch.no_grad(): f(X[:, :-1])
    for k in hooks: k.remove()
    P = dict(h.named_parameters())
    for n, x in got.items():
        w = dict(f.named_parameters())[n + '.weight']; dW = P[n + '.weight'] - w; meas = float(((x @ dW.T) ** 2).mean()); pred = float(((x ** 2) @ C[n + '.weight'].T).mean())
        rows.append((n, meas, pred))
    return rows


def taylor(f, X, chunk=10):
    """gradient g of the test loss (bits) with respect to every matrix, and a function v -> v.H.v (H its Hessian), both on the windows X"""
    names = [n for n, _ in matrices(f)]; P = dict(f.named_parameters()); grad = None
    def loss(x): return F.cross_entropy(f(x[:, :-1]).flatten(0, 1), x[:, 1:].flatten()) / math.log(2) * len(x) / len(X)
    for n in names: P[n].requires_grad_(True)
    for x in X.split(chunk):
        gr = torch.autograd.grad(loss(x), [P[n] for n in names]); grad = list(gr) if grad is None else [a + b for a, b in zip(grad, gr)]
    def vHv(v):
        for n in names: P[n].requires_grad_(True)
        tot = 0.
        for x in X.split(chunk):
            gr = torch.autograd.grad(loss(x), [P[n] for n in names], create_graph=True); gv = sum((a * v[n]).sum() for a, n in zip(gr, names))
            tot += float(sum((a * v[n]).sum() for a, n in zip(torch.autograd.grad(gv, [P[n] for n in names]), names)))
        for n in names: P[n].requires_grad_(False)
        return tot
    for n in names: P[n].requires_grad_(False)
    return dict(zip(names, grad)), vHv


def curvature(f, vHv, R=8, seed=0):
    """K = sum_i H_ii s_i, s_i = m_i r_i^2 / 12 (bits.spread), by Hutchinson's rule: the mean of v.H.v over v_i = +-sqrt(s_i) with random signs.
    The rise of the loss expected from rounding at b bits is then K / (2 (2^b - 1)^2): four times smaller for every extra bit."""
    S = {n: spread(p.data) for n, p in matrices(f)}; g = torch.Generator().manual_seed(seed); est = []
    for r in range(R): est.append(vHv({n: s.sqrt() * (torch.randint(0, 2, s.shape, generator=g) * 2 - 1).float() for n, s in S.items()})); print('   Hutchinson %d: %.4g' % (r, est[-1]), flush=True)
    return float(np.mean(est)), float(np.std(est, ddof=1) / math.sqrt(R)), S


if __name__ == '__main__':
    torch.set_num_threads(int(__import__('os').environ.get('OMP_NUM_THREADS', '4'))); Z = letters(sys.argv[1]); X = test_text(Z); out = dict(G=G, bits=BITS); t0 = time.time()
    f, r = load('big'); base = test_loss(f, X); out['big'] = dict(weights=size(f), base=base, recorded=r['log'][-1]['val'], rows=[]); print('big: %d weights, test %.4f bits (its record: %.4f)' % (size(f), base, r['log'][-1]['val']), flush=True)
    W = torch.cat([p.flatten() for _, p in matrices(f)]); out['big']['spread'] = [float(W.std()), float(W.abs().max())]
    out['big']['ratio'] = sorted((float(p.abs().max() / p.std()), n) for n, p in matrices(f))[::-1][:6]                 # largest weight against the typical one, per matrix
    grad, vHv = taylor(f, X); K, dK, S = curvature(f, vHv); first = float(sum((grad[n] ** 2 * S[n]).sum() for n in S)) ** .5
    out['big'].update(K=K, dK=dK, first=first); print('K = %.4g +- %.2g; spread of the first-order term at b bits: %.3g / (2^b - 1)' % (K, dK, first), flush=True)
    for b in (16,) + BITS:
        h, C, mem = rounded(f, b); s = test_loss(h, X); row = dict(b=b, test=s, rise=s - base, memory=mem)
        if b < 16:
            dW = {n: q.data - p.data for (n, p), (_, q) in zip(matrices(f), matrices(h))}; e = torch.cat([d.flatten() for d in dW.values()]); c = torch.cat([C[n].flatten() for n in dW])
            g1 = float(sum((grad[n] * dW[n]).sum() for n in dW)); g2 = .5 * vHv(dW)
            row.update(werr=float((e ** 2).mean()), wpred=float(c.mean()), law=K / (2 * (2 ** b - 1) ** 2), first=g1, second=g2, taylor=g1 + g2)
            L = layer_outputs(f, h, C, X[:20]); row['layers'] = [(n, m, p) for n, m, p in L]; row['out_ratio'] = float(np.mean([m / p for _, m, p in L]))
        out['big']['rows'].append(row); print('  b %2d  test %.4f  rise %.2e  memory %.2f MB' % (b, s, s - base, mem / 8e6), {k: round(v, 6) for k, v in row.items() if k in ('werr', 'wpred', 'law', 'first', 'second', 'taylor', 'out_ratio')}, flush=True)
    out['groups'] = []
    for b in (4, 3):
        for g in (16, 64, 256, 0):
            h, C, mem = rounded(f, b, g); s = test_loss(h, X); out['groups'].append(dict(b=b, g=g, test=s, memory=mem)); print('  groups b %d g %4d  test %.4f  %.2f bits a weight' % (b, g, s, mem / size(f)), flush=True)
    out['family'] = []
    for name in FAMILY:
        f, r = load(name); X0 = test_loss(f, X); rows = []
        for b in (32, 16) + BITS:
            if b == 32: rows.append(dict(b=32, test=X0, memory=32 * size(f))); continue
            h, C, mem = rounded(f, b); rows.append(dict(b=b, test=test_loss(h, X), memory=mem))
        out['family'].append(dict(name=name, weights=size(f), rows=rows)); print(name, size(f), ' '.join('%d:%.3f' % (q['b'], q['test']) for q in rows), flush=True)
    out['seconds'] = time.time() - t0; json.dump(out, open(sys.argv[2], 'w'), indent=1); print('%.0f s' % out['seconds'])
