"""pairs.py DIR : N[w, c] = how many times word c stands at most four places from word w, over the whole text. Writes pairs.npy (20000 x 20000, float32)"""
import sys
import numpy as np


def pairs(T, V, reach=4):
    N = np.zeros(V * V, np.int64); wall = np.cumsum(T == -1)                            # wall changes at the end of an article: no neighbours across it
    for o in range(1, reach + 1):
        a, b = T[:-o], T[o:]; ok = (a >= 0) & (b >= 0) & (wall[:-o] == wall[o:]); N += np.bincount(a[ok].astype(np.int64) * V + b[ok], minlength=V * V)
    N = N.reshape(V, V); return (N + N.T).astype(np.float32)


if __name__ == '__main__': N = pairs(np.load(sys.argv[1] + '/tokens.npy'), 20000); np.save(sys.argv[1] + '/pairs.npy', N); print(N.sum(), (N > 0).mean())
