"""tune.py LETTERS.npy MODEL.pt OUT.json [steps] : a model that only continues text (Lecture 24) is trained to answer.
Task: «مثنى كتاب هو كتابان.» (the dual) and «معرفة كتاب هو الكتاب.» (the definite article). The nouns come from the text itself:
a word counts as a noun when the word with ال and its dual by the rule (ة -> تان, otherwise + ان) are both found in 120 million letters of real text.
An answer is correct when every letter is; greedy decoding (the letter with the largest probability) until the full stop.
Ways compared, each from the same trained weights:
  ask    : no training, only the prompt (k = 0, 1, 3 solved examples in front of the question: in-context learning)
  full   : every weight is trained; the loss counts only the letters of the answer (loss mask)
  all    : every weight is trained; the loss counts every letter (question too)
  mix    : like full, half of each batch is Wikipedia text (replay)
  lora r : the weights stay; each matrix W of the layers becomes W + B A with A (r x d) and B (d x r), only A and B are trained (B starts at 0)
  few n  : like full with only n training nouns
Each way tries three learning rates; the one with most correct answers on DEV (100 validation nouns, neither training nor test) is kept.
Kept for each: correct answers on the test nouns, correct answers on invented words (they need the rule), loss on the Wikipedia test text (forgetting), number of trained weights."""
import collections, json, math, sys, time, numpy as np, torch, torch.nn.functional as F
from torch import nn
from gpt import GPT
torch.set_num_threads(4); A = sys.argv; STEPS = int(A[4]) if len(A) > 4 else 600
ABC = ' .' + 'ءآأؤإئابةتثجحخدذرزسشصضطظعغفقكلمنهوىي'; V = len(ABC); enc = lambda s: [ABC.index(c) for c in s]; dec = lambda v: ''.join(ABC[i] for i in v)
Z = np.load(A[1], mmap_mode='r'); S0 = torch.load(A[2]); T = S0['positions.weight'].shape[0]; d = S0['embedding.weight'].shape[1]; L = 1 + max(int(k.split('.')[1]) for k in S0 if k.startswith('layers.')); H = 8 if d >= 256 else 4
C = collections.Counter(dec(np.array(Z[:120_000_000])).replace('.', ' ').split())
dual = lambda w: w[:-1] + 'تان' if w.endswith('ة') else w + 'ان'
nouns = sorted(w for w, k in C.items() if 3 <= len(w) <= 6 and not w.startswith(('ال', 'و', 'ب', 'ل', 'ف', 'ك')) and w[-1] not in 'اىءآأإئؤ' and not w.endswith('ان') and k >= 10 and C["ال" + w] >= 10 and C[dual(w)] >= 2)
g = np.random.default_rng(0); g.shuffle(nouns); TEST, DEV, TRAIN = nouns[:200], nouns[200:300], nouns[300:]          # DEV chooses the learning rate; TEST is used once, at the end
MADE = 'زرمبوق قلنفيس شمطور برغلة دنكوش طفرسة نمزيك خربوط سلطفة كمحور جلنبوس فرطوم'.split()
TASK = {'مثنى': dual, 'معرفة': lambda w: 'ال' + w}
ask = lambda t, w: f'{t} {w} هو '; one = lambda t, w: ask(t, w) + TASK[t](w) + '.'
VAL = torch.from_numpy(np.stack([Z[i:i + T + 1] for i in np.random.default_rng(7).integers(len(Z) - 3_000_000, len(Z) - T - 1, 200)]).astype(np.int64))
def model(): f = GPT(V, T, d, H, L); f.load_state_dict(S0); return f
@torch.no_grad()
def bits(f): f.eval(); s = torch.cat([f(x[:, :-1]) for x in VAL.split(100)]); return float(F.cross_entropy(s.transpose(1, 2), VAL[:, 1:]) / math.log(2))
@torch.no_grad()
def answer(f, prompts, n=12):
    f.eval(); x = [torch.tensor(enc(p)) for p in prompts]; m = max(len(v) for v in x); X = torch.stack([F.pad(v, (m - len(v), 0), value=0) for v in x]); out = [[] for _ in x]
    for _ in range(n):
        nx = f(X[:, -T:])[:, -1].argmax(1); X = torch.cat([X, nx[:, None]], 1)
        for i, c in enumerate(nx.tolist()): out[i].append(c)
    return [dec(o).split('.')[0] for o in out]
def correct(f, k=0, sets=None):
    r = {}; sets = sets or (('test', TEST), ('made', MADE))
    for t, rule in TASK.items():
        shots = ''.join(one(t, w) + ' ' for w in TRAIN[:k]); pre = '. ' + shots
        for name, ws in sets:
            got = answer(f, [pre + ask(t, w) for w in ws]); r[f'{t} {name}'] = float(np.mean([a == rule(w) for a, w in zip(got, ws)]))
            if name == 'made': r[f'{t} made text'] = [f'{w}: {a}' for w, a in zip(ws[:6], got[:6])]
    return r
def batch(pairs, B, gen, everything=False):
    rows, keep = [], []
    for _ in range(B):
        s, m = [0, 1], [0, 0]
        while len(s) < T + 1:
            t = list(TASK)[gen.integers(2)]; w = pairs[gen.integers(len(pairs))]; q, a = enc(ask(t, w) + ' ')[:-1], enc(TASK[t](w) + '. '); s += q + a; m += [int(everything)] * len(q) + [1] * len(a)
        rows.append(s[:T + 1]); keep.append(m[:T + 1])
    return torch.tensor(rows), torch.tensor(keep)[:, 1:].float()
class Low(nn.Module):
    """W x + B (A x): the old matrix is fixed, a matrix of rank at most r is added; B = 0 at the start, so the output does not change before training"""
    def __init__(s, lin, r): super().__init__(); s.lin = lin; s.A = nn.Parameter(torch.randn(r, lin.in_features) / math.sqrt(lin.in_features)); s.B = nn.Parameter(torch.zeros(lin.out_features, r))
    def forward(s, x): return s.lin(x) + (x @ s.A.T) @ s.B.T
def lora(f, r):
    for p in f.parameters(): p.requires_grad_(False)
    for b in f.layers:
        for name in 'q k v o'.split(): setattr(b.attention, name, Low(getattr(b.attention, name), r))
        b.feed_forward[0], b.feed_forward[2] = Low(b.feed_forward[0], r), Low(b.feed_forward[2], r)
    return f
def tune(f, pairs, everything=False, mix=False, lr=3e-4, B=32):
    P = [p for p in f.parameters() if p.requires_grad]; opt = torch.optim.AdamW(P, lr, weight_decay=0.); gen = np.random.default_rng(1); curve = []
    for i in range(STEPS):
        f.train(); x, m = batch(pairs, B, gen, everything)
        if mix: w = torch.from_numpy(np.stack([Z[j:j + T + 1] for j in gen.integers(0, len(Z) - 3_000_000 - T - 1, B // 2)]).astype(np.int64)); x = torch.cat([x[:B // 2], w]); m = torch.cat([m[:B // 2], torch.ones(B // 2, T)])
        e = F.cross_entropy(f(x[:, :-1]).transpose(1, 2), x[:, 1:], reduction='none'); loss = (e * m).sum() / m.sum()
        opt.zero_grad(); loss.backward(); torch.nn.utils.clip_grad_norm_(P, 1.); opt.step(); curve.append(loss.item() / math.log(2))
    return dict(curve=[float(np.mean(curve[j:j + 25])) for j in range(0, STEPS, 25)], learn=sum(p.numel() for p in P))
O = dict(nouns=len(nouns), test_words=TEST[:12], weights=sum(p.numel() for p in model().parameters()), steps=STEPS, ways={})
f = model(); O['base_bits'] = bits(f)
for k in (0, 1, 3): O['ways'][f'ask {k}'] = dict(correct(f, k), bits=O['base_bits'], learn=0); print('ask', k, {a: b for a, b in O['ways'][f'ask {k}'].items() if 'text' not in a}, flush=True)
GRID = dict(full=(1e-4, 3e-4, 1e-3), lora=(1e-3, 3e-3, 1e-2))
for name, kw, pairs, r in (('full', {}, TRAIN, 0), ('all', dict(everything=True), TRAIN, 0), ('mix', dict(mix=True), TRAIN, 0), ('lora 1', {}, TRAIN, 1), ('lora 4', {}, TRAIN, 4), ('lora 16', {}, TRAIN, 16), ('few 30', {}, TRAIN[:30], 0), ('few 300', {}, TRAIN[:300], 0)):
    best = None
    for lr in GRID['lora' if r else 'full']:
        t0 = time.time(); f = model(); f = lora(f, r) if r else f; R = tune(f, pairs, lr=lr, **kw); dev = correct(f, sets=(('dev', DEV),)); R['dev'] = float(np.mean([dev[k] for k in dev if 'text' not in k])); R['lr'] = lr
        print(' ', name, lr, round(R['dev'], 3), flush=True)
        if best is None or R['dev'] > best[0]['dev']: best = (R, f, time.time() - t0)
    R, f, sec = best; R.update(correct(f), bits=bits(f), seconds=sec); O['ways'][name] = R
    print(name, {a: (round(b, 3) if isinstance(b, float) else b) for a, b in R.items() if a not in ('curve',) and 'text' not in a}, R['مثنى made text'][:3], flush=True); json.dump(O, open(A[3], 'w'), ensure_ascii=False)
json.dump(O, open(A[3], 'w'), ensure_ascii=False)
