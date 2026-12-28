"""cut.py OUT.json LETTERS.npy : who told the machine that there are words? All spaces and full stops are removed from the text. The same counting as in count.py
(context of K = 5 letters, 80 000 000 letters) then gives every letter of an unseen text its surprise -log2 p. Rule: cut before a letter whose surprise is
larger than that of the letter before it and at least that of the letter after it, and larger than H bits. H is chosen on another piece of text (tune).
Compared with the true places of the spaces: hit = part of our cuts that are true, found = part of the true places that we cut; lot = the same number of cuts by lot."""
import json, sys
import numpy as np
from text import ABC
T = np.load(sys.argv[2])[-90_000_000:]; gap = T < 2; keep = ~gap; X = (T[keep] - 2).astype(np.int64); edge = np.zeros(len(X), bool); g = np.concatenate([[False], gap[:-1]]); edge = g[keep]
B = 36; M = 400_000; N = min(len(X) - M, 80_000_000); A = X[:N]; Q = X[-M:]; E = edge[-M:]; q = np.arange(10, M); p = np.full(M - 10, 1 / B); key = A.copy(); w = 1
for k in range(6):
    if k: w *= B; key = key[1:] + A[:-k] * w
    S = np.sort(key); first = np.concatenate([[True], S[1:] != S[:-1]]); kind = np.concatenate([[0], np.cumsum(first, dtype=np.int32)]); h = np.zeros(len(q), np.int64)
    for j in range(k, 0, -1): h = h * B + Q[q - j]
    lo, hi = np.searchsorted(S, h * B), np.searchsorted(S, h * B + B); x = h * B + Q[q]; m = np.searchsorted(S, x + 1) - np.searchsorted(S, x); n, d = hi - lo, kind[hi] - kind[lo]; p = (m + d * p) / np.maximum(n + d, 1) if k == 0 else np.where(n > 0, (m + d * p) / np.maximum(n + d, 1), p)
s = -np.log2(p); e = E[10:]; up = np.zeros(len(s), bool); up[1:-1] = (s[1:-1] > s[:-2]) & (s[1:-1] >= s[2:]); half = len(s) // 2


def score(c, e): hit = (c & e).sum() / max(c.sum(), 1); found = (c & e).sum() / e.sum(); return dict(hit=float(hit), found=float(found), f=float(2 * hit * found / max(hit + found, 1e-9)))


best = max(np.arange(0, 6, .25), key=lambda H: score((up & (s > H))[:half], e[:half])['f']); c = up & (s > best); r = np.random.default_rng(0).random(len(s)) < c.mean()
out = dict(letters=int(N), H=float(best), bits=float(s.mean()), first=float(s[e].mean()), rest=float(s[~e].mean()), cut=score(c[half:], e[half:]), lot=score(r[half:], e[half:]), part=float(e.mean()))
place = np.zeros(len(s), int); z = 0
for i in range(len(s)): z = 0 if e[i] else z + 1; place[i] = z
out['place'] = [float(s[place == i].mean()) for i in range(8)]
line = lambda a, n: dict(text=''.join(ABC[i] for i in Q[10:][a:a + n]), s=[round(float(v), 2) for v in s[a:a + n]], cut=c[a:a + n].tolist(), true=e[a:a + n].tolist())
starts = [i for i in range(half, half + 60000) if e[i]][::400][:40]; out['lines'] = [line(i, 45) for i in starts]
json.dump(out, open(sys.argv[1], 'w'), ensure_ascii=False)
if __name__ == '__main__':
    print({k: v for k, v in out.items() if k != 'lines'})
    for l in out['lines'][:14]: print(''.join((' | ' if b else '') + a for a, b in zip(l['text'], l['cut'])))
