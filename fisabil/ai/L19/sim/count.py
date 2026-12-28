"""count.py OUT.json LETTERS.npy : the counting model. For every length k of the context (0 to 10 signs) it counts in the first N signs of the text what followed
every context, and is then asked for the next sign of 1 000 000 signs at the end of the text, which it never saw.
bits  = mean of -log2 p, with p_k = (n(context, sign) + d(context) p_{k-1}(sign)) / (n(context) + d(context)): n counts, d(context) = how many different signs followed it
        (Witten and Bell); p_{-1} = 1/38. A context never met gives back p_{k-1}.
own   = the same mean on 1 000 000 signs of the counted text itself, by pure counting n(context, sign)/n(context)
new   = part of the 1 000 000 questions whose context was never met; zero = part whose answer the pure count calls impossible (or cannot judge)
pasts = different contexts met; possible = 38^k
old6  = bits of the counting model with k = 6 at the places whose last 8 signs were never met (compare probe.py, unseen)"""
import json, sys, time
import numpy as np
L = np.load(sys.argv[2]).astype(np.int64); M = 1_000_000; test = L[-M - 20:]; q = np.arange(20, 20 + M); K = 10; out = dict(signs=len(L), test=M, sizes={})


def roll(a, i, k): r = np.zeros(len(i), np.int64); [np.add(r * 38, a[i - j], out=r) for j in range(k, 0, -1)]; return r


for N in (1_000_000, 10_000_000, 100_000_000):
    A = L[:N]; p = np.full(M, 1 / 38); rows = []; mine = np.random.default_rng(0).integers(20, N, M) if N > M else np.arange(20, N)
    key = A.copy(); w = 1
    for k in range(K + 1):
        if k: w *= 38; key = key[1:] + A[:-k] * w
        S = np.sort(key); first = np.empty(len(S), bool); first[0] = True; np.not_equal(S[1:], S[:-1], out=first[1:]); kind = np.concatenate([[0], np.cumsum(first, dtype=np.int32)])
        def ask(a, i):
            h = roll(a, i, k); c = a[i]; lo = np.searchsorted(S, h * 38); hi = np.searchsorted(S, h * 38 + 38); x = h * 38 + c; return hi - lo, kind[hi] - kind[lo], np.searchsorted(S, x + 1) - np.searchsorted(S, x)
        n, d, m = ask(test, q); p = np.where(n > 0, (m + d * p) / np.maximum(n + d, 1), p); n1, _, m1 = ask(A, mine)
        best = p.copy() if k == 6 else best if k > 6 else None
        U = S[first] // 38; pasts = int(1 + (U[1:] != U[:-1]).sum())
        rows.append(dict(k=k, bits=float(-np.log2(p).mean()), own=float(-np.log2(m1 / n1).mean()), new=float((n == 0).mean()), zero=float((m == 0).mean()), pasts=pasts, entries=int(first.sum()), possible=38. ** k, **({} if k != 8 else dict(old6=float(-np.log2(best[n == 0]).mean()))))); print(N, {a: round(b, 4) for a, b in rows[-1].items()}, flush=True)
        del S, first, kind, U
    out['sizes'][str(N)] = rows
json.dump(out, open(sys.argv[1], 'w'))
