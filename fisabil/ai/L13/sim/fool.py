"""fool.py DATADIR NET.npz OUT.json : the walk back that goes on to the picture itself; small changes on purpose and by lot, moved pictures, pictures that are no digits, and a reader that may say "I do not know" """
import json, sys
import numpy as np
from back import walk, loss
from data import load
_, _, _, _, Z, t = load(sys.argv[1]); N = np.load(sys.argv[2]); W, b = [N['W0'], N['W1']], [N['b0'], N['b1']]; R = {}; q = np.random.default_rng(3); err = lambda X: float((walk(W, b, X.astype(np.float32))[1][-1].argmax(0) != t).mean())
def soft(X): s = walk(W, b, X.astype(np.float32))[1][-1]; p = np.exp(s - s.max(0)); return p / p.sum(0)
def pull(X, y):
    """the slope of the loss with every dot of every picture"""
    p = soft(X); s = W[0] @ X + b[0][:, None]; d = p.copy(); d[y, np.arange(len(y))] -= 1; return W[0].T @ ((W[1].T @ d) * (s > 0))
G = pull(Z, t)
def exact(x, y):
    """the same walk back for one picture, in 64 bits, to be compared with the definition"""
    A, a = [w.astype(np.float64) for w in W], [w.astype(np.float64) for w in b]; s = A[0] @ x + a[0]; o = A[1] @ np.maximum(s, 0) + a[1]; d = np.exp(o - o.max()); d /= d.sum(); d[y] -= 1; f = lambda u: loss(A, a, u[:, None], np.array([y])); e = 1e-6
    return A[0].T @ ((A[1].T @ d) * (s > 0)), np.array([(f(x + e * u) - f(x - e * u)) / 2 / e for u in np.eye(784)])
i = int(np.where(walk(W, b, Z)[1][-1].argmax(0) != t)[0][0]); g, D = exact(Z[:, i].astype(np.float64), t[i]); R['check'] = [float(np.abs(D - g).max()), float(np.abs(D).max())]
R['ratio'] = [float(np.nanmean(np.abs(G).sum(0) / np.linalg.norm(G, axis=0))), float(np.sqrt(2 * 784 / np.pi))]; print('slope of the picture against the definition', R['check'], 'sum / length', R['ratio'])
S = lambda A, e: np.clip(Z + e * A, 0, 1); lot = np.sign(q.normal(size=Z.shape)); R['small'] = [[e, err(S(np.sign(G), e)), err(S(lot, e))] for e in (0, .01, .02, .03, .05, .07, .1, .15, .2, .25, .3)]; print(R['small'])
A = soft(S(np.sign(G), .1)); p = soft(Z); ok = np.where((p.argmax(0) == t) & (p.max(0) > .99) & (A.argmax(0) != t) & (A.max(0) > .95))[0]; pick = [int(i) for d in (5, 7, 2, 8) for i in ok[t[ok] == d][:1]]
R['shown'] = [dict(i=i, digit=int(t[i]), before=float(p[:, i].max()), says=int(A[:, i].argmax()), after=float(A[:, i].max()), sign=np.sign(G[:, i]).astype(int).tolist()) for i in pick]; print([{k: v for k, v in r.items() if k != 'sign'} for r in R['shown']])
I = Z.reshape(28, 28, -1); R['shift'] = [[d, float(np.mean([err(np.roll(I, k, a).reshape(784, -1)) for k, a in ((d, 0), (-d, 0), (d, 1), (-d, 1))]))] for d in range(7)]; print(R['shift'])
noise = q.uniform(size=(784, 10000)); P = soft(noise); R['noise'] = dict(median=float(np.median(P.max(0))), above9=float((P.max(0) > .9).mean()), says=np.bincount(P.argmax(0), minlength=10).tolist()); print(R['noise'])
c, good = p.max(0), p.argmax(0) == t; R['refuse'] = [[th, float((c > th).mean()), float(1 - good[c > th].mean())] for th in (0, .5, .8, .9, .95, .99, .999)]; R['wrong'] = [float(np.median(c[~good])), float((c[~good] > .9).mean()), int((~good).sum())]; print(R['refuse'], R['wrong']); json.dump(R, open(sys.argv[3], 'w'))
