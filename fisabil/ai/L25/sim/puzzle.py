"""puzzle.py LETTERS.npy MODEL.pt OUT.json [which] : the puzzle of the lecture. The beginnings are those of sample.py (the same random generator); we take beginning number `which`.
From it the model generates 100 letters five times at tau = 1 (five different texts), then once with the greedy choice (tau = 0).
Also the distribution of the next letter right after the beginning at tau = 0.3, 0.5, 1, 2 (its 8 most likely letters) and its entropy in bits.
On the greedy text: the share of 12-letter strings that already occurred earlier in it (the 'repeat' of sample.py).
And whole distributions to draw (tau = 1, sorted): right after the beginning ('first_all'), and at two positions of the real text that follows the beginning:
the first position right after «ال» at the start of a word ('after_al') and the first position inside a word, three letters in and more to come, not after «ال» ('inside');
for each: the 38 probabilities, the word around it, and how many letters top-p keeps for p = 0.9."""
import json, math, sys, numpy as np, torch
from gpt import GPT
ABC = ' .' + 'ءآأؤإئابةتثجحخدذرزسشصضطظعغفقكلمنهوىي'; V = len(ABC); dec = lambda v: ''.join(ABC[i] for i in v)
Z = np.load(sys.argv[1], mmap_mode='r'); S = torch.load(sys.argv[2]); T = S['positions.weight'].shape[0]; d = S['embedding.weight'].shape[1]; L = 1 + max(int(k.split('.')[1]) for k in S if k.startswith('layers.'))
f = GPT(V, T, d, 8, L); f.load_state_dict(S); f.eval(); which = int(sys.argv[4]) if len(sys.argv) > 4 else 1; W = 300
g = np.random.default_rng(3); at = g.integers(len(Z) - 3_000_000, len(Z) - T - W, 200)[which]; P = torch.from_numpy(np.array(Z[at:at + T // 2]).astype(np.int64))[None]
def rep(s): seen, c = set(), 0; [None for i in range(len(s) - 11) if (c := c + (s[i:i + 12] in seen)) is not None and seen.add(s[i:i + 12])]; return c / (len(s) - 11)
with torch.no_grad():
    x = P.repeat(5, 1); gen = torch.Generator().manual_seed(9)
    for _ in range(100): x = torch.cat([x, torch.multinomial(torch.softmax(f(x[:, -T:])[:, -1], 1), 1, generator=gen)], 1)
    y = P.clone()
    for _ in range(100): y = torch.cat([y, f(y[:, -T:])[:, -1].argmax(1, keepdim=True)], 1)
    sc = f(P)[0, -1].double()
O = dict(start=dec(P[0].tolist()), five=[dec(v[T // 2:]) for v in x.tolist()], greedy=dec(y[0, T // 2:].tolist())); O['repeat'] = rep(O['greedy'])
O['first'] = {str(t): [[ABC[i], float(p)] for p, i in zip(*torch.softmax(sc / t, 0).sort(descending=True))][:8] for t in (.3, .5, 1., 2.)}      # the next letter after the beginning, at four temperatures
RT = np.array(Z[at:at + T // 2 + W]).astype(np.int64); sp = {ABC.index(' '), ABC.index('.')}; A_, L_ = ABC.index('ا'), ABC.index('ل')
def place(t):
    with torch.no_grad(): p = torch.softmax(f(torch.from_numpy(RT[max(0, t - T):t])[None])[0, -1].double(), 0)
    q = p.sort(descending=True).values; keep = int(((q.cumsum(0) - q) < .9).sum()); a = t
    while a > 0 and RT[a - 1] not in sp: a -= 1
    b = t
    while b < len(RT) and RT[b] not in sp: b += 1
    return dict(t=int(t), word=dec(RT[a:b].tolist()), before=dec(RT[a:t].tolist()), p=[float(v) for v in q], keep=keep, tail=float(q[q < .01].sum()), tail_n=int((q < .01).sum()))
t1 = next(t for t in range(T // 2 + 1, len(RT)) if RT[t - 3] in sp and RT[t - 2] == A_ and RT[t - 1] == L_)
t2 = next(t for t in range(T // 2 + 1, len(RT)) if RT[t - 4] in sp and all(RT[t - j] not in sp for j in (0, 1, 2, 3)) and not (RT[t - 3] == A_ and RT[t - 2] == L_))
O['after_al'], O['inside'] = place(t1), place(t2)
pa = torch.softmax(sc, 0).sort(descending=True).values; O['first_all'] = dict(p=[float(v) for v in pa], tail=float(pa[pa < .01].sum()), tail_n=int((pa < .01).sum()), keep=int(((pa.cumsum(0) - pa) < .9).sum()))
O['first_H'] = {str(t): float(-(torch.softmax(sc / t, 0) * torch.log_softmax(sc / t, 0)).sum() / math.log(2)) for t in (.3, .5, 1., 2.)}
print(O['start'][-40:], '|', O['greedy'], round(O['repeat'], 3)); print('after al:', O['after_al']['word'], O['after_al']['keep'], ' inside:', O['inside']['word'], O['inside']['keep'], ' first:', O['first_all']['keep'], O['first_all']['tail_n'], round(O['first_all']['tail'], 4)); [print('  ', t[:70]) for t in O['five']]; json.dump(O, open(sys.argv[3], 'w'), ensure_ascii=False)
