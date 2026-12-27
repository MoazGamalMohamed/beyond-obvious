"""sample.py LETTERS.npy MODEL.pt OUT.json : one learned model (Lecture 24), many ways to choose the next letter.
p_i(tau) = exp(s_i / tau) / sum_j exp(s_j / tau): tau = 0 takes the largest score (greedy), tau = 1 the model as it learned, tau large every letter alike.
Also top-k (keep the k most likely letters) and top-p (keep the fewest letters whose probabilities add up to p).
For each way, from 200 beginnings of text it never saw, 300 letters each:
  words  : share of the written words that occur at least 3 times in 60 million letters of real text
  repeat : share of 12-letter strings that already occurred earlier in the same writing
  self   : surprise of the writing measured by the model itself at tau = 1 (bits per letter); real text: 'real'
  kinds  : different words / all words"""
import collections, json, math, sys, numpy as np, torch
from gpt import GPT
torch.set_num_threads(4); torch.manual_seed(0)
ABC = ' .' + 'ءآأؤإئابةتثجحخدذرزسشصضطظعغفقكلمنهوىي'; V = len(ABC); dec = lambda v: ''.join(ABC[i] for i in v)
Z = np.load(sys.argv[1], mmap_mode='r'); S = torch.load(sys.argv[2]); T = S['places.weight'].shape[0]; d = S['words.weight'].shape[1]; L = 1 + max(int(k.split('.')[1]) for k in S if k.startswith('blocks.'))
h = int(sys.argv[4]) if len(sys.argv) > 4 else 8; f = GPT(V, T, d, h, L); f.load_state_dict(S); f.eval(); n, W = int(sys.argv[5]) if len(sys.argv) > 5 else 200, 300
real = ''.join(ABC[i] for i in np.array(Z[:60_000_000])); C = collections.Counter(real.replace('.', ' ').split()); known = {w for w, k in C.items() if k >= 3}
g = np.random.default_rng(3); P = torch.from_numpy(np.stack([Z[i:i + T // 2] for i in g.integers(len(Z) - 3_000_000, len(Z) - T - W, n)]).astype(np.int64))
REAL = torch.from_numpy(np.stack([Z[i:i + T // 2 + W] for i in g.integers(len(Z) - 3_000_000, len(Z) - T - W, n)]).astype(np.int64))
def pick(s, how, k, gen):
    if how == 'tau':
        if k == 0: return s.argmax(1, keepdim=True)
        return torch.multinomial(torch.softmax(s / k, 1), 1, generator=gen)
    p = torch.softmax(s, 1)
    if how == 'top-k': p = p * (p >= p.topk(int(k), 1).values[:, -1:])
    if how == 'top-p': q, i = p.sort(1, descending=True); c = q.cumsum(1); keep = (c - q) < k; p = torch.zeros_like(p).scatter(1, i, q * keep)
    return torch.multinomial(p / p.sum(1, keepdim=True), 1, generator=gen)
@torch.no_grad()
def write(how, k, seed=0):
    gen = torch.Generator().manual_seed(seed); x = P.clone()
    for _ in range(W): x = torch.cat([x, pick(f(x[:, -T:])[:, -1], how, k, gen)], 1)
    return x
@torch.no_grad()
def self_bits(x):
    b = []
    for i in range(T // 2, x.shape[1], T // 2):
        a = x[:, max(0, i - T // 2):i + T // 2]; s = f(a[:, :-1]); y = a[:, 1:]; e = torch.nn.functional.cross_entropy(s.transpose(1, 2), y, reduction='none') / math.log(2); b.append(e[:, -(min(T // 2, x.shape[1] - i) ):][:, -min(T // 2, a.shape[1] - 1):])
    return float(torch.cat(b, 1)[:, :W].mean())
def measure(x):
    t = [dec(v[T // 2:]) for v in x.tolist()]; w = [u for s in t for u in s.replace('.', ' ').split()[1:-1]]
    rep = []
    for s in t: seen = set(); c = 0; m = 0
    for s in t:
        seen, c, m = set(), 0, 0
        for i in range(len(s) - 11): u = s[i:i + 12]; c += u in seen; m += 1; seen.add(u)
        rep.append(c / max(m, 1))
    return dict(words=float(np.mean([u in known for u in w])) if w else 0., kinds=len(set(w)) / max(1, len(w)), repeat=float(np.mean(rep)), self=self_bits(x), text=t[:3])
O = dict(real=measure(REAL), ways={})
for how, ks in (('tau', [0, .3, .5, .7, .85, 1, 1.3, 1.6, 2, 3]), ('top-k', [3, 10]), ('top-p', [.5, .9])):
    for k in ks: O['ways'][f'{how} {k}'] = measure(write(how, k)); print(how, k, {a: (round(b, 3) if isinstance(b, float) else b[0][:50]) for a, b in O['ways'][f'{how} {k}'].items()}, flush=True)
x = P[:1].repeat(5, 1); gen = torch.Generator().manual_seed(9)
with torch.no_grad():
    for _ in range(100): x = torch.cat([x, torch.multinomial(torch.softmax(f(x[:, -T:])[:, -1], 1), 1, generator=gen)], 1)
    O['five'] = dict(start=dec(P[0].tolist()), texts=[dec(v[T // 2:]) for v in x.tolist()])
    s = f(P[:1])[0, -1]; O['one'] = dict(start=dec(P[0].tolist()), scores=s.tolist(), tau=[(t, torch.softmax(s / t, 0).tolist()) for t in (.3, .5, 1, 2, 5)])
print(O['real']); json.dump(O, open(sys.argv[3], 'w'), ensure_ascii=False)
