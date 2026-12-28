"""small.py DIR OUT.json : the theorem of the lecture tested where nothing is compressed: 60 words, vectors of 60 numbers, training continued to the minimum of the loss. The learned W[w] . C[c] against ln of (probability in the text / probability by chance) counted directly in the text.
Then the same words with 2, 5, 10, 20 numbers: what is lost by compression."""
import json, sys
import numpy as np
from vectors import train
N = np.load(sys.argv[1] + '/pairs.npy', mmap_mode='r'); w = json.load(open(sys.argv[1] + '/vocab.json'))['words']; S = np.arange(200, 260); A = np.array(N[np.ix_(S, S)]) + 0.; n = A.sum(1); q = A.sum(0) / A.sum(); k = 5; ok = A > 0
want = np.log(np.where(ok, A, 1) / (n[:, None] * q)); R = dict(n=int(ok.sum()), of=int(ok.size))
for d in (2, 5, 10, 20, 60):
    W, C, L = train(A.astype(np.float32), d=d, k=k, power=1, steps=6000, eta=.03); X = W @ C.T + np.log(k); e = (X - want)[ok & (A >= 5)]; R[d] = dict(rms=float(np.sqrt((e ** 2).mean())), loss=L[-1]); print(d, R[d])
    if d in (5, 60): R[f'cloud{d}'] = [[round(float(a), 3), round(float(b), 3)] for a, b in zip(want[ok & (A >= 5)][::3], X[ok & (A >= 5)][::3])]
R['spread'] = float(want[ok & (A >= 5)].std()); json.dump(R, open(sys.argv[2], 'w')); print(R['spread'], R['n'], R['of'])
