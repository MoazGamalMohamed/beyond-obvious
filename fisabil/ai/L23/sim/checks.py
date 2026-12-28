"""checks.py LETTERS.npy OUT.json : the theorems of Lecture 23 against numbers that do not use them, and the numbers of the solved problems."""
import collections, json, math, sys, numpy as np, torch, torch.nn.functional as F
from gpt import GPT, Attention
D = torch.float64; torch.manual_seed(0); O = {}
# the mask: weights of a row add up to 1 and are 0 on the future; a mask after the softmax leaks
S = torch.randn(6, 6, dtype=D, requires_grad=True); cov = torch.ones(6, 6, dtype=torch.bool).triu(1); a = torch.softmax(S.masked_fill(cov, -math.inf), 1); b = torch.softmax(S, 1).masked_fill(cov, 0.)
leak = lambda w: float(torch.autograd.grad(w.sum(1)[2], S, retain_graph=True)[0][2, 3:].abs().sum()) if w is b else float(torch.autograd.grad(w[2, 0], S, retain_graph=True)[0][2, 3:].abs().sum())
O['mask'] = dict(rows=a.detach().sum(1).tolist(), late_rows=[round(v, 3) for v in b.detach().sum(1).tolist()], leak=leak(a), late_leak=leak(b), renormalised=float((b.detach() / b.detach().sum(1, keepdim=True) - a.detach()).abs().max()))
# all layers together are causal: exact derivative of output i with respect to the vector of word j
f = GPT(11, 9, 16, 2, 3).double(); E0 = f.embedding.weight.detach().clone(); x = torch.randint(11, (1, 9)); X = (f.embedding(x) + f.positions(torch.arange(9))).detach().requires_grad_(True); H = X
for k in f.layers: H, _ = k(H)
J = torch.stack([torch.autograd.grad(f.last(H)[0, i].sum() + (f.last(H)[0, i] ** 3).sum(), X, retain_graph=True)[0][0].norm(dim=1) for i in range(9)]); O['causal'] = dict(future=float(J.triu(1).abs().max()), past=float(J.tril()[J.tril() > 0].min()))
# one text = T training examples: the loss of the text is the mean of T separate losses, each computed on its own shorter text
y = torch.randint(11, (1, 10)); one = [float(F.cross_entropy(f(y[:, :i])[:, -1], y[:, i])) for i in range(1, 10)]; O['examples'] = dict(text=float(f.loss(y)), apart=float(np.mean(one)))
# stored keys and values give the same scores
old = [(torch.zeros(1, 2, 0, 8, dtype=D),) * 2] * 3; Y = []
for i in range(9): z, old = f(x[:, i:i + 1], old=old); Y.append(z)
O['stored'] = float((torch.cat(Y, 1) - f(x)).abs().max())
# the surprise before learning
Z = np.load(sys.argv[1], mmap_mode='r'); r = np.random.default_rng(5); page = torch.from_numpy(np.stack([Z[i:i + 65] for i in r.integers(0, len(Z) - 65, 200)]).astype(np.int64)); R = []
for s in range(5):
    torch.manual_seed(s); g = GPT(38, 64, 128, 4, 4)
    with torch.no_grad(): q = g(page[:, :-1]); own = q.gather(2, page[:, :-1, None]); R.append([float(F.cross_entropy(q.transpose(1, 2), page[:, 1:])) / math.log(2), float(own.mean()), float((q.sum(2, keepdim=True) - own).mean() / 37)])
O['start'] = dict(log2V=math.log2(38), bits=[v[0] for v in R], own=float(np.mean([v[1] for v in R])), others=float(np.mean([v[2] for v in R])), gpt2=[math.log(50257), math.log2(50257)]); u = O['start']['own'] - O['start']['others']; O['start']['by_hand'] = math.log2((37 + math.exp(u)) / 38)
# problem 1: three words by hand
s = torch.tensor([[1., 5, 2], [0, 1, 4], [1, 0, 1]], dtype=D); O['p1'] = torch.softmax(s.masked_fill(torch.ones(3, 3, dtype=torch.bool).triu(1), -math.inf), 1).tolist(); O['p1_open'] = torch.softmax(s, 1).tolist()
O['p5'] = dict(numbers=2 * 96 * 2048 * 12288, bytes=2 * 2 * 96 * 2048 * 12288, gpt2=2 * 12 * 1024 * 768); O['p3'] = [1024, 12 * 1024]
# problem 6: merging by hand
W = {'كتاب': 3, 'كتب': 4, 'مكتب': 2, 'كاتب': 1}; S6 = {w: list(w) for w in W}; O['p6'] = []
for t in range(3):
    C = collections.Counter(p for w, k in W.items() for p in zip(S6[w], S6[w][1:]) for _ in range(k)); p, c = max(C.items(), key=lambda v: v[1]); O['p6'].append([p[0] + '+' + p[1], c, C.most_common(4)])
    for w in W:
        q, j = [], 0
        while j < len(S6[w]):
            if tuple(S6[w][j:j + 2]) == p: q.append(p[0] + p[1]); j += 2
            else: q.append(S6[w][j]); j += 1
        S6[w] = q
O['p6'].append({w: ' '.join(v) for w, v in S6.items()})
json.dump(O, open(sys.argv[2], 'w'), indent=1, ensure_ascii=False); print(json.dumps(O, ensure_ascii=False, indent=0))
