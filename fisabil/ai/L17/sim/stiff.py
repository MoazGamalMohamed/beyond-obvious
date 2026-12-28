"""stiff.py DIR OUT.json : a pair as a spring. In the loss a pair (w, c) met N times costs f(x) = -N ln p - k E ln(1-p), p = sigma(x), E = n q. Its minimum is at x* = ln(N/(k E)); near it f = f(x*) + K (x - x*)^2 / 2 with K = N (1 - p*).
1. K against the second difference of f, for every pair of 60 words of Wikipedia.
2. Vectors compressed to 5 numbers cannot serve every pair: how far is the learned W[w] . C[c] from x*, for pairs of small K and of large K?
3. Vectors found from the springs alone (weighted squares: no sigma, no random pairs): the closer the products can come to x*, the closer the two answers must be."""
import json, sys
import numpy as np, torch
from vectors import train
from pairs import pairs
T = np.load(sys.argv[1] + '/tokens.npy'); S = np.arange(200, 260); m = np.full(20002, -2, np.int32); m[S] = np.arange(60); m[-1] = -1; T = m[T]; N = pairs(T, 60).astype(float); k = 5
n = N.sum(1); E = n[:, None] * N.sum(0) / N.sum(); ok = N > 0; x0 = np.log(np.where(ok, N, 1) / (k * E)); p = 1 / (1 + np.exp(-x0)); K = N * (1 - p); w = K[ok]
f = lambda x: N * np.logaddexp(0, -x) + k * E * np.logaddexp(0, x); h = 1e-3; K2 = (f(x0 + h) - 2 * f(x0) + f(x0 - h)) / h ** 2; R = dict(pairs=int(ok.sum()), of=int(ok.size), worst=float(np.abs(K2[ok] / w - 1).max()), N=[float(N[ok].min()), float(N.max())], K=[float(w.min()), float(w.max())]); print(R)


def springs(d):
    """vectors of d numbers that make the sum of K (W . C - x*)^2 / 2 smallest"""
    torch.manual_seed(1); P = [torch.randn(60, d, dtype=torch.float64, requires_grad=True) for _ in 'wc']; opt = torch.optim.LBFGS(P, max_iter=4000, tolerance_grad=1e-9, tolerance_change=1e-13, history_size=50, line_search_fn='strong_wolfe'); Kt, xt = torch.tensor(np.where(ok, K, 0)), torch.tensor(np.where(ok, x0, 0))
    def cost(): opt.zero_grad(); l = (Kt * (P[0] @ P[1].T - xt) ** 2).sum() / 2; l.backward(); return l
    opt.step(cost); return (P[0] @ P[1].T).detach().numpy()


for d in (5, 10, 20, 40):
    W, C, _ = train(N.astype(np.float32), d=d, k=k, power=1, steps=6000, eta=.03); X = W @ C.T; Y = springs(d); a, b = X[ok], Y[ok]; mean = lambda v: (w * v).sum() / w.sum(); far = np.sqrt(mean((a - x0[ok]) ** 2)); dif = np.sqrt(mean((a - b) ** 2)); r = mean((a - mean(a)) * (b - mean(b))) / np.sqrt(mean((a - mean(a)) ** 2) * mean((b - mean(b)) ** 2))
    R[d] = dict(far=float(far), dif=float(dif), r=float(r)); print(d, {q: round(v, 3) for q, v in R[d].items()})
    if d == 5: R['groups'] = [dict(K=float(np.median(w[g])), N=float(np.median(N[ok][g])), off=float(np.sqrt(((a - x0[ok])[g] ** 2).mean()))) for g in np.array_split(np.argsort(w), 5)]; [print({q: round(v, 2) for q, v in g.items()}) for g in R['groups']]
json.dump(R, open(sys.argv[2], 'w'))
