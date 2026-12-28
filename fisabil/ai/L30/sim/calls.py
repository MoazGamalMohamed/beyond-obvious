"""calls.py OUT.json [SEED] [STEPS] : Lecture 30, part 4. A model that learns by itself when to ask the library.
The birthday data of Lecture 28: 4000 people, 12 months of birth, people are mentioned with rates 1/i^1.1. The first text has 12 000 sentences; the model learns them by heart as far as it can.
It also learns to use an answer that comes from outside: lines «name, SEARCH, month, ANSWER, month» about other people whose month is drawn again every time.
Then the rule of Toolformer (Schick et al. 2023). Read 12 000 new sentences. For each one ask: how surprised is the model by the month without the library (s0), and with the library's answer in front of it (s1)?
The call is written into the text only if s0 - s1 >= 1. The model learns this text, and with it the decision: SEARCH or ANSWER.
Test: 6000 new questions. How often does it search, for people it met 0, 1, 2 ... times? How many answers are right?"""
import json, math, sys, time, numpy as np, torch, torch.nn.functional as F
from gpt import GPT
SEED, STEPS = (int(sys.argv[i]) if len(sys.argv) > i else d for i, d in ((2, 0), (3, 1500)))
torch.set_num_threads(1); torch.manual_seed(SEED); g = np.random.default_rng(SEED); M, X, N, S = 4000, 1000, 12000, 1.1; BORN = M + X; ASK, SEARCH, ANSWER, V = BORN + 12, BORN + 13, BORN + 14, BORN + 15
month = g.integers(0, 12, M); lam = 1 / np.arange(1, M + 1) ** S; lam /= lam.sum(); who = g.choice(M, N, p=lam); cnt = np.bincount(who, minlength=M); fresh = g.choice(M, N, p=lam); seen2 = cnt + np.bincount(fresh, minlength=M); test = g.choice(M, 6000, p=lam)
plain = lambda a, b: np.stack([np.full(len(a), ASK), a, np.full(len(a), ANSWER), b + BORN, np.full(len(a), -1), np.full(len(a), -1)], 1); call = lambda a, b: np.stack([np.full(len(a), ASK), a, np.full(len(a), SEARCH), b + BORN, np.full(len(a), ANSWER), b + BORN], 1)
f = GPT(V, 6, 64, 4, 2); f.scores = lambda A: f.last(A) @ f.embedding.weight[BORN:].T; t0 = time.time()      # it never has to say a name: scores only for the 12 months, SEARCH and ANSWER


def loss(x, decide):
    """the month after ANSWER, and (decide) the choice between SEARCH and ANSWER after the name"""
    x = torch.tensor(x); z = F.log_softmax(f(x.clamp(min=0)[:, :-1]), 2); y = x[:, 1:] - BORN; w = (x[:, :-1] == ANSWER).float()
    if decide: w[:, 1] = 1
    return -(z.gather(2, y.clamp(min=0)[..., None])[..., 0] * w).sum() / w.sum()


def learn(batch, steps, lr, decide):
    opt = torch.optim.AdamW(f.parameters(), lr, weight_decay=0., betas=(.9, .98)); f.train(); log = []
    for i in range(steps):
        for q in opt.param_groups: q['lr'] = lr * min(1, (i + 1) / 100) * (.02 + .98 * .5 * (1 + math.cos(math.pi * i / steps)))
        l = loss(batch(), decide); opt.zero_grad(); l.backward(); opt.step()
        if i % 200 == 0 or i == steps - 1: log.append((i, float(l.detach())))
    f.eval(); return log


def first():
    j = g.integers(0, N, 256); a = g.integers(0, X, 128) + M; return np.concatenate([plain(who[j], month[who[j]]), call(a, g.integers(0, 12, 128))])
@torch.no_grad()
def probs(x, at): return torch.softmax(f(torch.tensor(x).clamp(min=0)[:, :at + 1])[:, -1], 1).numpy()
def closed(a): p = probs(plain(a, month[a]), 2)[:, :12]; return p / p.sum(1, keepdims=True)
def opened(a): p = probs(call(a, month[a]), 4)[:, :12]; return p / p.sum(1, keepdims=True)


groups = (('0', 0, 0), ('1', 1, 1), ('2', 2, 2), ('3', 3, 3), ('4-7', 4, 7), ('8+', 8, 10 ** 9)); out = dict(N1=int((cnt == 1).sum()), good_turing=float((cnt == 1).sum() / N), missing=float(lam[cnt == 0].sum()))
out['log1'] = learn(first, 6000, 2e-3, False); p = closed(test); right = p.argmax(1) == month[test]; o = opened(test); ro = o.argmax(1) == month[test]; conf = p.max(1); r = np.arange(len(test))
out['never'] = float(right.mean()); out['always'] = float(ro.mean()); out['by_threshold'] = [(float(t), float((conf < t).mean()), float(np.where(conf < t, ro, right).mean())) for t in np.linspace(0, 1, 21)]
out['closed_by_count'] = {k: (int(s.sum()), float(right[s].mean()), float(conf[s].mean())) for k, a, b in groups if (s := (cnt[test] >= a) & (cnt[test] <= b)).any()}
print(round(time.time() - t0), 's  first text: right without library %.3f, with %.3f' % (out['never'], out['always']), out['closed_by_count'], 'Good-Turing %.3f' % out['good_turing'], flush=True)
b = month[fresh]; q = np.arange(N); s0, s1 = -np.log(closed(fresh)[q, b] + 1e-9), -np.log(opened(fresh)[q, b] + 1e-9); keep = s0 - s1 >= 1; out['kept'] = float(keep.mean()); out['gain'] = dict(kept=float((s0 - s1)[keep].mean()), dropped=float((s0 - s1)[~keep].mean()))
out['kept_by_count'] = {k: float(keep[s].mean()) for k, a, c in groups if (s := (cnt[fresh] >= a) & (cnt[fresh] <= c)).any()}
text = np.where(keep[:, None], call(fresh, b), plain(fresh, b)); out['log2'] = learn(lambda: text[g.integers(0, N, 256)], STEPS, 5e-4, True)
d = probs(plain(test, month[test]), 1); asks = d[:, SEARCH - BORN] > d[:, ANSWER - BORN]; p2, o2 = closed(test), opened(test); fin = np.where(asks, o2.argmax(1), p2.argmax(1)) == month[test]
out['learned'] = dict(asks=float(asks.mean()), right=float(fin.mean()), right_if_asked=float(fin[asks].mean()), right_if_not=float(fin[~asks].mean())); out['asks_by_count'] = {k: (int(s.sum()), float(asks[s].mean()), float(fin[s].mean())) for k, a, c in groups if (s := (cnt[test] >= a) & (cnt[test] <= c)).any()}
s = seen2[test] == 0; out['never_met'] = (int(s.sum()), float(asks[s].mean()), float(fin[s].mean())); out['seconds'] = time.time() - t0
print(round(time.time() - t0), 's ', {k: out[k] for k in ('kept', 'gain', 'kept_by_count', 'learned', 'asks_by_count', 'never_met')}); json.dump(out, open(sys.argv[1], 'w'))
