"""check.py OUT.json : every number of problem video 11 (Lectures 23 and 24), made by programs that do not use the formula of the solution.
Needs NumPy and PyTorch; about a minute on four cores."""
import collections, json, math, sys
import numpy as np, torch
from torch.utils.flop_counter import FlopCounterMode
sys.path.insert(0, '../L24/sim'); from gpt import GPT
q = np.random.default_rng(11); torch.manual_seed(11); R = {}
# 1  the causal mask by hand: weights with minus infinity on the future, and by a second way: softmax of the whole row, erase the future, divide by what is left
S = np.array([[1., 5, 2], [0, 1, 4], [1, 0, 1]]); C = np.triu(np.ones((3, 3)), 1).astype(bool)
Sm = np.where(C, -np.inf, S); W1 = np.exp(Sm - Sm.max(1, keepdims=True)); W1 /= W1.sum(1, keepdims=True)
E_ = np.exp(S) / np.exp(S).sum(1, keepdims=True); E_[C] = 0; W2 = E_ / E_.sum(1, keepdims=True)
R['mask'] = dict(weights=W1.tolist(), second=float(abs(W1 - W2).max()), before=(np.exp(S) / np.exp(S).sum(1, keepdims=True)).tolist())
# 2  the K V cache: a small GPT writes with its kept keys and values; count the numbers it keeps, then the same count for the sizes of GPT-3
f = GPT(38, 64, 32, 4, 3); f.eval(); x = torch.randint(0, 38, (1, 64))
old = [(torch.zeros(1, 4, 0, 8), torch.zeros(1, 4, 0, 8)) for _ in range(3)]                     # writing letter by letter, the past kept
with torch.no_grad():
    for t in range(64): last, old = f(x[:, t:t + 1], old=old)
    full = f(x)[0, -1]
kept = sum(t.numel() for blk in old for t in blk); R['same'] = float(abs(last[0, -1] - full).max())
R['cache'] = dict(small_kept=kept, small_formula=2 * 3 * 64 * 32, gpt3_numbers=2 * 96 * 2048 * 12288, gpt3_bytes=2 * 2 * 96 * 2048 * 12288)
# 3  byte pair encoding by hand: the merge rule run on the little text, pair by pair
words = collections.Counter({'كتاب': 3, 'كتب': 4, 'مكتب': 2, 'كاتب': 1}); W = {tuple(w): n for w, n in words.items()}; steps = []
for _ in range(2):
    P = collections.Counter()
    for w, n in W.items():
        for a, b in zip(w, w[1:]): P[a, b] += n
    (a, b), n = P.most_common(1)[0]; steps.append(dict(pair=a + b, count=n, all={x + y: c for (x, y), c in P.most_common()}))
    def glue(w):
        o, i = [], 0
        while i < len(w):
            if i + 1 < len(w) and (w[i], w[i + 1]) == (a, b): o.append(a + b); i += 2
            else: o.append(w[i]); i += 1
        return tuple(o)
    W = {glue(w): n for w, n in W.items()}
R['glue'] = dict(steps=steps, words={'+'.join(w): n for w, n in W.items()})
# 4  the first loss of a model with GPT-2's vocabulary: small random scores over V = 50 257 tokens, the correct token at random
V = 50257; s = torch.randn(4000, V) * .02; y = torch.randint(0, V, (4000,)); L = torch.nn.functional.cross_entropy(s, y).item()
R['first'] = dict(nats=L, bits=L / math.log(2), lnV=math.log(V), log2V=math.log2(V), var=float(s.var(1, unbiased=False).mean()))
# 5  a two-symbol text: after a always b, after b either one; H0 and H1 counted on a million symbols
z = [0]
for u in q.random(10 ** 6): z.append(1 if z[-1] == 0 else int(u < .5))
z = np.array(z); p = np.bincount(z) / len(z); pr = collections.Counter(zip(z[:-1].tolist(), z[1:].tolist())); n1 = collections.Counter(z[:-1].tolist())
R['chain'] = dict(share=p.tolist(), H0=float(-(p * np.log2(p)).sum()), H1=sum(c / (len(z) - 1) * -math.log2(c / n1[a]) for (a, b), c in pr.items()))
# 6  the training cost: count the multiplications and additions of one step of a network of plain matrices (forward and backward pass), compare with C = 6 N D
net = torch.nn.Sequential(torch.nn.Linear(256, 1024, bias=False), torch.nn.Linear(1024, 256, bias=False)); N = sum(t.numel() for t in net.parameters()); D = 512
X = torch.randn(D, 256, requires_grad=True)
with FlopCounterMode(display=False) as fc: net(X).pow(2).sum().backward(); 
fl = fc.get_total_flops(); fwd = FlopCounterMode(display=False)
with fwd: net(X.detach())
R['cost'] = dict(N=N, D=D, counted=fl, forward=fwd.get_total_flops(), six=6 * N * D, gpt3=6 * 1.75e11 * 3e11, paper=3.14e23)
L24 = json.load(open('../L24/results/checks.json'))['cost']; R['cost']['ours_per_s'] = L24['C'] / L24['seconds']; R['cost']['years'] = R['cost']['gpt3'] / R['cost']['ours_per_s'] / 3.156e7
print(json.dumps(R, ensure_ascii=False, indent=0)[:3000]); json.dump(R, open(sys.argv[1], 'w'), ensure_ascii=False)
