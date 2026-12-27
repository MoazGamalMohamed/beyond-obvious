"""look.py OUT.json [quick] : the key of Lecture 18 again (one of 8 letters, then T empty letters, then a question mark), read by the same PLAIN network without gates,
the same learning (Adam, 4000 steps at most, 64 texts a step), and one thing added: at the end it may look back at all its memories.
   question q = h(end) Q, key k(t) = h(t) K, value v(t) = h(t) V', score s(t) = q.k(t)/sqrt(d), weight a = softmax(s), answer from c = sum a(t) v(t)
right: part of 1000 new texts answered rightly.  first: mean weight a on the first letter.
back : length of dL/dh(t) for the answer read from the look-back, against theorem 3: the message to a memory is its weight times the message that reached c,
       plus what goes through the score. Before learning, and compared with the plain network without the look-back."""
import json, sys, time
import torch
from cells import Net
KEYS, NOISE = 8, 4; ASK = KEYS + NOISE


def batch(n, T, g): k = torch.randint(0, KEYS, (n,), generator=g); return torch.cat([k[:, None], torch.randint(KEYS, KEYS + NOISE, (n, T), generator=g), torch.full((n, 1), ASK)], 1), k


class Look(Net):
    def __init__(s, letters, answers, d=32, seed=0):
        super().__init__('plain', letters, answers, d, seed); g = torch.Generator().manual_seed(1000 + seed); r = lambda: torch.randn(d, d, generator=g) / d ** .5
        s.Q, s.K, s.R = r(), r(), r(); new = [s.Q, s.K, s.R]; [p.requires_grad_(True) for p in new]; s.P += new; s.m += [torch.zeros_like(p) for p in new]; s.v += [torch.zeros_like(p) for p in new]

    def look(s, X, keep=False):
        h, H = s.read(X, True) if keep else (None, None)
        if not keep:
            h = torch.zeros(len(X), s.d); H = []
            for t in range(X.shape[1]): h = s.step(h, X[:, t]); H.append(h)
        else: H = H[1:]
        M = torch.stack(H, 1); q = H[-1] @ s.Q; a = torch.softmax((M @ s.K * q[:, None]).sum(2) / s.d ** .5, 1); c = (a[:, :, None] * (M @ s.R)).sum(1); return s.answer(c), a, H


def train(T, seed, steps=4000, n=64):
    N = Look(KEYS + NOISE + 1, KEYS, seed=seed); g = torch.Generator().manual_seed(100 + seed); ce = torch.nn.functional.cross_entropy
    for t in range(steps):
        X, k = batch(n, T, g); L = ce(N.look(X)[0], k); N.learn(L)
        if t % 100 == 99 and L.item() < .003: break
    with torch.no_grad(): X, k = batch(1000, T, torch.Generator().manual_seed(9)); o, a, _ = N.look(X); return N, float((o.argmax(1) == k).float().mean()), float(a[:, 0].mean()), t + 1


if __name__ == '__main__':
    R = dict(look={}); t0 = time.time()
    for T in ([5, 20] if len(sys.argv) > 2 else [5, 10, 20, 40, 60, 100]):
        r = []
        for seed in range(1 if len(sys.argv) > 2 else 3):
            N, right, first, st = train(T, seed); r.append([right, st, first])
            if T == 20:                                                          # longer texts than it learned from
                with torch.no_grad(): R.setdefault('longer', []).append({U: float((N.look(X)[0].argmax(1) == k).float().mean()) for U in (20, 100, 500) for X, k in [batch(1000, U, torch.Generator().manual_seed(9))]})
        R['look'][T] = r; print(T, r, round(time.time() - t0), flush=True)
        if T == 20: print('learned with 20, asked with', R['longer'], flush=True)
    ce = torch.nn.functional.cross_entropy; X, k = batch(200, 60, torch.Generator().manual_seed(5)); N = Look(KEYS + NOISE + 1, KEYS, seed=0); o, a, H = N.look(X, True); ce(o, k, reduction='sum').backward(); R['back'] = [float(x.grad.norm(dim=1).log().mean().exp()) for x in H]
    M = Net('plain', KEYS + NOISE + 1, KEYS, seed=0); h, H = M.read(X, True); ce(M.answer(h), k, reduction='sum').backward(); R['chain'] = [float(x.grad.norm(dim=1).log().mean().exp()) for x in H[1:]]
    print(['%.1e' % v for v in R['back'][::6]], ['%.1e' % v for v in R['chain'][::6]]); json.dump(R, open(sys.argv[1], 'w'))
