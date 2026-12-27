"""dist.py LETTERS.npy MODEL.pt OUT.json [n] : the next-letter distribution of the model of Lecture 24, place by place, on text it never saw.
n windows of T letters from the last 3 million letters of the text (the region sample.py takes its beginnings from); every place t >= 16 of a window counts.
p_tau(i) = exp(s_i / tau) / Z, s = the model's scores (the logits), Z = sum_j exp(s_j / tau).
  cross[tau] : surprise of the letter that really came, -log2 p_tau(x_t | x_<t), averaged (bits per letter)
  acc        : share of places where the most likely letter is the one that came (the same for every tau > 0: dividing by tau keeps the order)
  H[tau]     : entropy of p_tau (bits), averaged; check: dH/dtau = Var_p(s) / (tau^3 ln 2) >= 0, by central differences
  tail       : mass of the letters with p < 0.01 at tau = 1, averaged; and the chance that 300 drawn letters pass with no such letter, prod_t (1 - tail_t)
  nucleus    : number of letters top-p keeps (p = 0.9, tau = 1), after «ال» at the start of a word, and inside a word (three letters before it)"""
import json, math, sys, numpy as np, torch
from gpt import GPT
torch.set_num_threads(4); torch.manual_seed(0)
ABC = ' .' + 'ءآأؤإئابةتثجحخدذرزسشصضطظعغفقكلمنهوىي'; V = len(ABC)
Z = np.load(sys.argv[1], mmap_mode='r'); S = torch.load(sys.argv[2]); T = S['places.weight'].shape[0]; d = S['words.weight'].shape[1]; L = 1 + max(int(k.split('.')[1]) for k in S if k.startswith('blocks.'))
f = GPT(V, T, d, 8, L); f.load_state_dict(S); f.eval(); n = int(sys.argv[4]) if len(sys.argv) > 4 else 400
g = np.random.default_rng(5); X = torch.from_numpy(np.stack([Z[i:i + T + 1] for i in g.integers(len(Z) - 3_000_000, len(Z) - T - 1, n)]).astype(np.int64))
with torch.no_grad(): s = torch.cat([f(X[i:i + 50, :-1]) for i in range(0, n, 50)])[:, 16:].reshape(-1, V).double(); y = X[:, 17:].reshape(-1); prev = X[:, 14:-1]
TAUS = [.3, .4, .5, .6, .7, .8, .9, 1., 1.1, 1.25, 1.5, 1.75, 2., 2.5, 3.]
def at(tau): lp = torch.log_softmax(s / tau, 1); return lp
O = dict(n=n, places=int(y.numel()), taus=TAUS, cross={}, H={})
for tau in TAUS: lp = at(tau); O['cross'][tau] = float(-lp.gather(1, y[:, None]).mean() / math.log(2)); O['H'][tau] = float(-(lp.exp() * lp).sum(1).mean() / math.log(2))
O['acc'] = float((s.argmax(1) == y).double().mean()); O['best_tau'] = min(TAUS, key=lambda t: O['cross'][t])
chk = []
for tau in (.5, 1., 2.):
    e = 1e-4; Hp = -(at(tau + e).exp() * at(tau + e)).sum(1); Hm = -(at(tau - e).exp() * at(tau - e)).sum(1); p = at(tau).exp(); var = (p * s * s).sum(1) - (p * s).sum(1) ** 2
    chk.append(dict(tau=tau, numeric=float(((Hp - Hm) / (2 * e)).mean() / math.log(2)), formula=float((var / tau ** 3).mean() / math.log(2)), min_var=float(var.min())))
O['dHdtau'] = chk
p = at(1.).exp(); tail = (p * (p < .01)).sum(1); O['tail'] = float(tail.mean()); O['tail_letters'] = float((p < .01).double().sum(1).mean()); O['pass300'] = float(math.exp(300 * torch.log1p(-tail).mean()))
q, _ = p.sort(1, descending=True); keep = ((q.cumsum(1) - q) < .9).sum(1).double()
A, Lm = ABC.index('ا'), ABC.index('ل'); sp = [ABC.index(' '), ABC.index('.')]
pv = prev.reshape(-1, 3) if False else torch.stack([X[:, 14:-3].reshape(-1), X[:, 15:-2].reshape(-1), X[:, 16:-1].reshape(-1)], 1)
after_al = (pv[:, 1] == A) & (pv[:, 2] == Lm) & ((pv[:, 0] == sp[0]) | (pv[:, 0] == sp[1])); inside = (pv >= 2).all(1) & ~after_al
O['nucleus'] = dict(all=float(keep.mean()), after_al=float(keep[after_al].mean()), n_after_al=int(after_al.sum()), inside=float(keep[inside].mean()), inside_one=float((keep[inside] == 1).double().mean()), after_al_min=int(keep[after_al].min()))
print(json.dumps({k: v for k, v in O.items()}, ensure_ascii=False)); json.dump(O, open(sys.argv[3], 'w'), ensure_ascii=False)
