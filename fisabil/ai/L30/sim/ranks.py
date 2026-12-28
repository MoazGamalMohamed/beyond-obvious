"""ranks.py LIB.npz VOCAB.json SEARCH.pt TYDI_DIR OUT.json : Lecture 30. For every test question: the place of its page in the whole library, by words, by vectors, by both; and the counts and surprises of the words of the example question."""
import json, sys, numpy as np, torch, scipy.sparse as sp, torch.nn.functional as F, pyarrow.parquet as pq
from library import stem, words
D = np.load(sys.argv[1]); W, S, QW, QS, gold, ntr = (D[k] for k in ('words', 'start', 'qwords', 'qstart', 'gold', 'n_train')); ntr = int(ntr); first = json.load(open(sys.argv[2])); M, V = len(S) - 1, len(first); ix = {stem(w): i for i, w in enumerate(first)}
z = torch.load(sys.argv[3]); P = z['P'].numpy(); f = z['f']; test = np.arange(ntr, len(gold)); X = sp.csr_matrix((np.ones(len(W), np.float32), (np.repeat(np.arange(M), np.diff(S)), W)), (M, V)); n = np.asarray((X > 0).sum(0)).ravel(); ln = np.asarray(X.sum(1)).ravel(); idf = np.log((M - n + .5) / (n + .5) + 1).astype(np.float32)
Y = X.copy(); Y.data = X.data * 1.9 / (X.data + .9 * (.6 + .4 * ln[np.repeat(np.arange(M), np.diff(X.indptr))] / ln.mean())) * idf[X.indices]; YT = Y.T.tocsr(); d = pq.read_table(f'{sys.argv[4]}/secondary_task_validation-00000-of-00001.parquet').to_pydict(); ask = [i for i, a in enumerate(d['id']) if a.startswith('arabic')]; R = []
nz = lambda a: (a - a.mean()) / a.std()
for k, i in enumerate(test):
    w = np.unique(QW[QS[i]:QS[i + 1]]); b = np.asarray(YT[w].sum(0)).ravel(); q = torch.tensor(QW[QS[i]:QS[i + 1]], dtype=torch.long); v = F.normalize(f['Q.weight'] @ (f['g'][q][:, None] * f['E'][q]).sum(0) + f['Q.bias'], dim=0).numpy(); a = P @ v; c = nz(a) + nz(b); g = gold[i]
    R.append([int((x >= x[g]).sum()) for x in (b, a, c)])
R = np.array(R); one = R == 1; print('first:', one.mean(0), 'words not, vectors yes', float((~one[:, 0] & one[:, 1]).mean()), 'words yes, vectors not', float((one[:, 0] & ~one[:, 1]).mean()), 'either', float((one[:, 0] | one[:, 1]).mean()))
order = np.argsort(R[:, 1] - R[:, 0]); ex = [dict(q=d['question'][ask[k]], answer=d['answers'][ask[k]]['text'][0], title=d['title'][ask[k]], page=d['context'][ask[k]][:300], ranks=R[k].tolist()) for k in range(len(R))]
json.dump(dict(first=one.mean(0).tolist(), only_vectors=float((~one[:, 0] & one[:, 1]).mean()), only_words=float((one[:, 0] & ~one[:, 1]).mean()), pages=M, ranks=R.tolist(), examples=[ex[k] for k in order[:60]] + [ex[k] for k in order[-40:]],
               heidelberg=dict(q=[e for e in ex if 'هايدلبرغ' in e['q']][0], words={w: [int(n[ix[stem(w.replace('أ', 'ا'))]]), float(np.log(M / n[ix[stem(w.replace('أ', 'ا'))]]))] for w in ('في', 'متى', 'تأسست', 'جامعة', 'هايدلبرغ')})), open(sys.argv[5], 'w'), ensure_ascii=False)
