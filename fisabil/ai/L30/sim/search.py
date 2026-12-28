"""search.py LIB.npz WORDS.json ARROWS.npz VOCAB17.json OUT.json : Lecture 30, parts 2 and 3. Real questions in Arabic, the right page among N pages: found by words, by vectors, by both.
words : the score of a page is the sum, over the words that it shares with the question, of the surprise ln((N - n + 1/2)/(n + 1/2) + 1) of the word, times a factor that grows slowly with repeats and is smaller on long pages (BM25, k1 = 0.9, b = 0.4)
vectors: every word has a vector of 100 numbers (those of Lecture 17); the vector of a text is the direction of the sum of its words' vectors, each with a weight; score = dot product.
        The word vectors, their weights and one table for questions and one for pages are then trained on the 14 805 training questions: 256 questions and their 256 pages at a time, and the loss is the
        surprise of the right page among the 256 (the loss of DPR, Karpukhin et al. 2020; the softmax of Lecture 13).
Test: 921 questions that were not used."""
import json, sys, time
import numpy as np, torch, torch.nn.functional as F, scipy.sparse as sp
torch.manual_seed(0); G = np.random.default_rng(0); t0 = time.time(); D = np.load(sys.argv[1]); W, S, QW, QS, gold, ntr, own = (D[k] for k in ('words', 'start', 'qwords', 'qstart', 'gold', 'n_train', 'own')); ntr, own = int(ntr), int(own)
first = json.load(open(sys.argv[2])); M, V = len(S) - 1, len(first); test = np.arange(ntr, len(gold)); NS = [2 ** k for k in range(8, 19)]
sys.path.insert(0, __file__.rsplit('/', 1)[0]); from library import stem
# the order in which pages enter the library: the pages that answer the test questions first, then the others at random. The library of N pages = the first N of this order
tg = np.unique(gold[test]); rest = np.setdiff1d(np.arange(M), tg); G.shuffle(rest); order = np.concatenate([tg, rest]); rank = np.empty(M, int); rank[order] = np.arange(M)
# for a small library (N < number of right pages) every question brings its own page: wrong pages are taken from the pages at random, so N counts the right page and N - 1 others
others = rest


def bow(words, start): r = np.repeat(np.arange(len(start) - 1), np.diff(start)); return sp.csr_matrix((np.ones(len(words), np.float32), (r, words)), (len(start) - 1, V))
X = bow(W, S); Qb = bow(QW, QS); Qb.data[:] = 1; n = np.asarray((X > 0).sum(0)).ravel(); ln = np.asarray(X.sum(1)).ravel()
idf = np.log((M - n + .5) / (n + .5) + 1).astype(np.float32); k1, b = .9, .4; Y = X.copy(); r = np.repeat(np.arange(M), np.diff(X.indptr)); Y.data = X.data * (k1 + 1) / (X.data + k1 * (1 - b + b * ln[r] / ln.mean())) * idf[X.indices]; Y = Y.tocsr()
U = X.copy(); U.data = idf[X.indices]                                                    # the plain sum of surprises, no factor
def by_words(A, q): return np.asarray((Qb[q] @ A.T).todense())


def find(score, name):
    """score(q) -> (len(q), M); for every N: is the right page above N - 1 other pages?"""
    hit = {k: np.zeros(len(NS)) for k in (1, 20)}; z = []
    for a in range(0, len(test), 64):
        q = test[a:a + 64]; s = score(q); g = s[np.arange(len(q)), gold[q]][:, None]; o = s[:, others]; above = np.cumsum(o >= g, 1)
        for i, N in enumerate(NS): c = above[:, min(N - 1, len(others)) - 1]; hit[1][i] += (c == 0).sum(); hit[20][i] += (c < 20).sum()
        z.append((g[:, 0] - o.mean(1)) / o.std(1))
    r = {k: (v / len(test)).tolist() for k, v in hit.items()}; print(f'{time.time() - t0:4.0f} s {name:8s} first of N:', ' '.join('%.3f' % x for x in r[1]), '| among 20:', '%.3f' % r[20][-1], '| z median %.2f' % np.median(np.concatenate(z)), flush=True)
    return dict(first=r[1], twenty=r[20], z=np.concatenate(z).tolist())


out = dict(N=NS, questions=len(test)); out['sum'] = find(lambda q: by_words(U, q), 'sum'); out['words'] = find(lambda q: by_words(Y, q), 'words')
# ---- vectors
Z = np.load(sys.argv[3])['W']; v17 = json.load(open(sys.argv[4])); d = Z.shape[1]; E0 = np.zeros((V, d), np.float32); c0 = np.zeros(V); ix = {w: i for i, w in enumerate(first)}
sid = {}
for i, w in enumerate(first): sid[stem(w)] = i
Zu = Z / np.linalg.norm(Z, axis=1, keepdims=True)
for i, w in enumerate(v17['words']):
    s = sid.get(stem(w.translate(str.maketrans('أإآٱ', 'اااا'))))
    if s is not None: c = v17['count'][i]; E0[s] += c * Zu[i]; c0[s] += c
has = c0 > 0; E0[has] /= c0[has, None]; E0[~has] = G.normal(0, .3 / d ** .5, ((~has).sum(), d)); print('word stems with a vector from Lecture 17:', int(has.sum()), flush=True)


class Two(torch.nn.Module):
    def __init__(s): super().__init__(); s.E = torch.nn.Parameter(torch.tensor(E0)); s.g = torch.nn.Parameter(torch.tensor(idf)); s.Q, s.P = (torch.nn.Linear(d, d) for _ in range(2)); [torch.nn.init.eye_(l.weight) for l in (s.Q, s.P)]; [torch.nn.init.zeros_(l.bias) for l in (s.Q, s.P)]; s.t = torch.nn.Parameter(torch.tensor(3.))
    def text(s, w, o, T): return F.normalize(T(F.embedding_bag(w, s.E, o, mode='sum', per_sample_weights=s.g[w])), dim=1)
def bag(words, start, ids): p = [words[start[i]:start[i + 1]] for i in ids]; return torch.tensor(np.concatenate(p), dtype=torch.long), torch.tensor(np.cumsum([0] + [len(x) for x in p[:-1]]))
def all_pages(f):
    with torch.no_grad(): return torch.cat([f.text(*bag(W, S, range(a, min(a + 4096, M))), f.P) for a in range(0, M, 4096)])


def by_vectors(f):
    P = all_pages(f)
    def score(q):
        with torch.no_grad(): return (f.text(*bag(QW, QS, q), f.Q) @ P.T).numpy()
    return score, P


torch.set_num_threads(1); f = Two(); s0, _ = by_vectors(f); out['raw'] = find(s0, 'raw'); opt = torch.optim.Adam([dict(params=[f.E], lr=3e-3), dict(params=[f.g], lr=3e-2), dict(params=[*f.Q.parameters(), *f.P.parameters(), f.t], lr=1e-3)]); out['loss'] = []; B = 256
for ep in range(12):
    p = G.permutation(ntr); tot = 0
    for a in range(0, ntr - B + 1, B):
        q = p[a:a + B]; pg = gold[q]; s = f.text(*bag(QW, QS, q), f.Q) @ f.text(*bag(W, S, pg), f.P).T * f.t.exp(); same = torch.tensor(pg[:, None] == pg[None]) & ~torch.eye(B, dtype=torch.bool); l = F.cross_entropy(s.masked_fill(same, -1e9), torch.arange(B)); opt.zero_grad(); l.backward(); opt.step(); tot += float(l.detach())
    out['loss'].append(tot / (ntr // B)); print(f'{time.time() - t0:4.0f} s round {ep + 1}: surprise {out["loss"][-1]:.3f}, scale {float(f.t.exp().detach()):.1f}', flush=True)
s1, P = by_vectors(f); out['vectors'] = find(s1, 'vectors')
def z_(s): return (s - s.mean(1, keepdims=True)) / s.std(1, keepdims=True)
out['both'] = find(lambda q: z_(by_words(Y, q)) + z_(s1(q)), 'both'); json.dump(out, open(sys.argv[5], 'w')); torch.save(dict(f=f.state_dict(), P=P), sys.argv[5].replace('.json', '.pt'))
