"""merge.py LIB.npz VOCAB.json SEARCH.pt OUT.json : Lecture 30, part 3. The same library, cut into longer and longer pieces.
B = 4096 pieces, each made of m pages (m = 1, 2, 4 ... 64): the page that answers the question and m - 1 pages at random, or m pages at random. A piece has one vector: the direction of the sum of the vectors of its pages.
How often is the right piece the first of the 4096? By vectors, and by words (BM25 of the joined text)."""
import json, sys, numpy as np, torch, scipy.sparse as sp, torch.nn.functional as F
G = np.random.default_rng(5); D = np.load(sys.argv[1]); W, S, QW, QS, gold, ntr = (D[k] for k in ('words', 'start', 'qwords', 'qstart', 'gold', 'n_train')); ntr = int(ntr); M, V = len(S) - 1, len(json.load(open(sys.argv[2])))
z = torch.load(sys.argv[3]); P = z['P'].numpy(); f = z['f']; test = np.arange(ntr, len(gold)); tg = np.unique(gold[test]); B, MS = 4096, (1, 2, 4, 8, 16, 32, 64)
def qvector(i): w = torch.tensor(QW[QS[i]:QS[i + 1]], dtype=torch.long); v = (f['g'][w][:, None] * f['E'][w]).sum(0); return F.normalize(f['Q.weight'] @ v + f['Q.bias'], dim=0).numpy()
A = np.stack([qvector(i) for i in test]); X = sp.csr_matrix((np.ones(len(W), np.float32), (np.repeat(np.arange(M), np.diff(S)), W)), (M, V)); Qb = sp.csr_matrix((np.ones(QS[-1] - QS[ntr], np.float32), (np.repeat(np.arange(len(test)), np.diff(QS[ntr:])), QW[QS[ntr]:])), (len(test), V)); Qb.data[:] = 1
rest = np.setdiff1d(np.arange(M), tg); out = dict(pieces=B, questions=len(test), m=MS, vectors=[], words=[], both=[])
for m in MS:
    fill = G.choice(rest, B * m - len(tg), replace=False); T = np.empty((B, m), int); T[:len(tg), 0] = tg; left = np.ones((B, m), bool); left[:len(tg), 0] = False; T[left] = fill; home = np.searchsorted(tg, gold[test]); r = np.arange(len(test))
    U = P[T].sum(1); U /= np.linalg.norm(U, axis=1, keepdims=True); s = A @ U.T
    J = sp.csr_matrix((np.ones(B * m, np.float32), (np.repeat(np.arange(B), m), T.ravel())), (B, M)) @ X; n = np.asarray((J > 0).sum(0)).ravel(); ln = np.asarray(J.sum(1)).ravel(); idf = np.log((B - n + .5) / (n + .5) + 1); J.data = J.data * 1.9 / (J.data + .9 * (.6 + .4 * ln[np.repeat(np.arange(B), np.diff(J.indptr))] / ln.mean())) * idf[J.indices]; b = np.asarray((Qb @ J.T).todense())
    nz = lambda a: (a - a.mean(1, keepdims=True)) / a.std(1, keepdims=True); first = lambda a: float(((a >= a[r, home][:, None]).sum(1) == 1).mean())
    for k, a in (('vectors', s), ('words', b), ('both', nz(s) + nz(b))): out[k].append(first(a))
    print(m, ' '.join('%s %.3f' % (k, out[k][-1]) for k in ('vectors', 'words', 'both')), flush=True)
json.dump(out, open(sys.argv[4], 'w'))
