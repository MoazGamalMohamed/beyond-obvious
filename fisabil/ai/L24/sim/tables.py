"""tables.py LETTERS.npy OUT.json : the counting models of Lecture 19 (Witten-Bell smoothing, context of k = 0 ... 6 letters, counted in the first 100 million letters)
on the test text that train.py uses for its curves: 200 samples of the last 3 million letters (the same draw, seed 7), 128 letters each.
So the curve of the network and the lines of the counting models are measured on the very same letters."""
import json, sys, numpy as np
Z = np.load(sys.argv[1], mmap_mode='r'); T = 128; st = np.random.default_rng(7).integers(len(Z) - 3_000_000, len(Z) - T - 1, 200)
q = (st[:, None] + 1 + np.arange(T)).ravel(); A = np.array(Z[:100_000_000]).astype(np.int64); E = np.array(Z).astype(np.int64)   # q: positions of the letters that are predicted
def roll(a, i, k): r = np.zeros(len(i), np.int64); [np.add(r * 38, a[i - j], out=r) for j in range(k, 0, -1)]; return r
p = np.full(len(q), 1 / 38); key = A.copy(); w = 1; out = []
for k in range(7):
    if k: w *= 38; key = key[1:] + A[:-k] * w
    S = np.sort(key); first = np.empty(len(S), bool); first[0] = True; np.not_equal(S[1:], S[:-1], out=first[1:]); kind = np.concatenate([[0], np.cumsum(first, dtype=np.int32)])
    ok = (q - st.repeat(T)) > k                                            # the context must lie inside the sample, as for the network
    h = roll(E, q, k); c = E[q]; lo = np.searchsorted(S, h * 38); hi = np.searchsorted(S, h * 38 + 38); x = h * 38 + c; n, d, m = hi - lo, kind[hi] - kind[lo], np.searchsorted(S, x + 1) - np.searchsorted(S, x)
    p = np.where(ok & (n > 0), (m + d * p) / np.maximum(n + d, 1), p); out.append(dict(k=k, bits=float(-np.log2(p).mean()))); print(out[-1], flush=True)
    del S, first, kind
json.dump(out, open(sys.argv[2], 'w'))
