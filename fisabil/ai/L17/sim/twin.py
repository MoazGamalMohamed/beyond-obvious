"""twin.py DIR OUT.json : a blind test of the whole idea. A hundred words are chosen at random; for every one, half of its places in the text (chosen at random) are rewritten with a word that does not exist. The program then counts and trains on the new text from the beginning.
Question: whose vector is nearest to the vector of the invented word? The program is not told that the two are one word."""
import json, sys
import numpy as np
from pairs import pairs
from vectors import train
V, K = 20000, 100; q = np.random.default_rng(7); D = json.load(open(sys.argv[1] + '/vocab.json')); w = D['words']; T = np.load(sys.argv[1] + '/tokens.npy'); c = np.array(D['count'])
must = [w.index(k) for k in ('الشاي', 'القمر', 'الفيزياء') if k in w]; rest = np.setdiff1d(np.where((c > 1000) & (c < 20000))[0], must); S = np.concatenate([must, q.choice(rest, K - len(must), replace=False)]); new = np.full(V + 2, -1); new[S] = np.arange(K)
at = np.where(T >= 0)[0]; at = at[new[T[at]] >= 0]; at = at[q.random(len(at)) < .5]; T[at] = V + new[T[at]]; N = pairs(T, V + K)
keep = np.r_[0:10000, V:V + K]; W, C, L = train(N[:, keep], steps=300, say=50); U = W / np.linalg.norm(W, axis=1, keepdims=True); G = U[V:] @ U.T; G[np.arange(K), V + np.arange(K)] = -9; rank = [(int((G[i] > G[i, S[i]]).sum()) + 1) for i in range(K)]
r = np.array(rank); show = {w[S[i]]: [(w[j] if j < V else '*' + w[S[j - V]], round(float(G[i, j]), 2)) for j in np.argsort(-G[i])[:5]] for i in range(K)}
R = dict(first=int((r == 1).sum()), three=int((r <= 3).sum()), ten=int((r <= 10).sum()), worst=int(r.max()), rank=rank, words=[w[i] for i in S], cos=[round(float(G[i, S[i]]), 3) for i in range(K)], show=show, lucky=1 / V); print(R['first'], R['three'], R['ten'], R['worst']); [print(k, v) for k, v in list(show.items())[:12]]; json.dump(R, open(sys.argv[2], 'w'), ensure_ascii=False)
