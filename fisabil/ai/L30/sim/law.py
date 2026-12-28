"""law.py LIB.npz OUT.json : Lecture 30, part 2. How many words does a question need, to point at one page of the library?
A page is drawn, and m of its different words, at random. A word w that is found in n_w OTHER pages of the N carries the surprise s_w = ln(N / n_w) (a word of every page: 0).
If the words fall into the pages independently of each other, the number of other pages that hold all m words is a Poisson number with the mean N exp(-sum of s_w) = exp(-x),
    x = sum of s_w - ln N,        chance that the page is the only one:  P = exp(-exp(-x)).
Every N and every m must fall on this one curve. Checked twice: with the words of the library thrown into the pages at random (independent words), and with the real pages."""
import json, sys, time
import numpy as np
D = np.load(sys.argv[1]); W, S = D['words'], D['start']; G = np.random.default_rng(1); own = int(D['own']); t0 = time.time()
L100 = np.arange(own, len(S) - 1); L100 = L100[np.diff(S)[L100] == 100]; A = np.stack([W[S[i]:S[i + 1]] for i in L100]); print(A.shape, flush=True)                 # pages of exactly 100 words


def index(A):
    """word -> sorted list of the pages that hold it"""
    p = np.repeat(np.arange(len(A)), A.shape[1]); key = np.unique(A.ravel().astype(np.int64) * len(A) + p); w = key // len(A); pg = key % len(A); first = np.searchsorted(w, np.arange(w[-1] + 2)); return first, pg


def ask(A, m, Q):
    N = len(A); first, pg = index(A); X, only = [], []
    for j in G.integers(0, N, Q):
        ws = np.unique(A[j]); ws = G.choice(ws, min(m, len(ws)), replace=False); lists = sorted((pg[first[w]:first[w + 1]] for w in ws), key=len); n = np.array([len(l) - 1 for l in lists]); x = np.inf if (n == 0).any() else float(np.sum(np.log(N / n)) - np.log(N))
        here = lists[0]
        for l in lists[1:]:
            if len(here) == 1: break
            k = np.searchsorted(l, here); k[k == len(l)] = 0; here = here[l[k] == here]
        X.append(x); only.append(len(here) == 1)
    return np.array(X), np.array(only)


bins = np.arange(-6, 12.1, .75); out = dict(centers=(bins[:-1] / 2 + bins[1:] / 2).tolist(), real={}, lot={}, rows=[])
flat = A.ravel().copy(); G.shuffle(flat); B = flat.reshape(A.shape)
for N in (1000, 10000, 100000):
    pick = G.choice(len(A), N, replace=False)
    for name, M in (('real', A[pick]), ('lot', B[pick])):
        X, O = [], []
        for m in (2, 3, 4, 6, 8):
            x, o = ask(M, m, 4000); X.append(x); O.append(o); out['rows'].append(dict(N=N, kind=name, m=m, only=float(o.mean()), surprise=float(np.mean(np.minimum(x, 60)))))
        X, O = np.concatenate(X), np.concatenate(O); k = np.digitize(X, bins) - 1; out[name][str(N)] = [[float(X[k == i].mean()), float(O[k == i].mean()), int((k == i).sum())] if (k == i).sum() > 60 else None for i in range(len(bins) - 1)]
        print(N, name, ' '.join('%5.1f:%.2f/%.2f' % (a[0], a[1], np.exp(-np.exp(-a[0]))) for a in out[name][str(N)] if a), round(time.time() - t0), flush=True)
json.dump(out, open(sys.argv[2], 'w'))
