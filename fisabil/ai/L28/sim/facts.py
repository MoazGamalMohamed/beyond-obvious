"""facts.py OUT.json [steps] : Lecture 28, part 1. Why a model that learned its text well must still invent facts (Kalai & Vempala 2024; Kalai et al. 2025).
Synthetic data of M invented people; each has one birth month out of 12. People are mentioned with Zipf-like rates lam_i ~ 1/i^s, so many are mentioned once and many never.
Training text: N sentences «ولد NAME في MONTH.» drawn with those rates. A small GPT (gpt.py of Lecture 23) learns the text letter by letter.
Measured:
  * Good-Turing: N1/N (share of sentences whose person is mentioned exactly once) against the true missing mass (chance that a new question is about a person never mentioned), known here because we made the rates.
  * error rate of the model on fresh questions drawn with the same rates, split by how often the person was in the text (0, 1, 2, 3+ times).
  * calibration of the month answer: its stated probability against how often it is right.
  * grading: score of 'answer only if the top probability is above t, else say «لا أعرف»' under binary grading (right 1, wrong 0, abstain 0)
    and under grading with a penalty (right 1, wrong -t0/(1-t0), abstain 0): the best threshold of the second is t0, the best of the first is 0 (always guess)."""
import json, math, sys, time, numpy as np, torch, torch.nn.functional as F
from gpt import GPT
torch.manual_seed(0); torch.set_num_threads(4); g = np.random.default_rng(0)
OUT = sys.argv[1]; STEPS = int(sys.argv[2]) if len(sys.argv) > 2 else 3000
MONTHS = 'يناير فبراير مارس أبريل مايو يونيو يوليو أغسطس سبتمبر أكتوبر نوفمبر ديسمبر'.split()
ABC = ' .' + 'ءآأؤإئابةتثجحخدذرزسشصضطظعغفقكلمنهوىي'; V = len(ABC); enc = lambda s: [ABC.index(c) for c in s]; dec = lambda v: ''.join(ABC[i] for i in v)
M, N, S = 4000, 12000, 1.1
L1 = 'بتثجحدذرزسشصطعغفقكلمنه'; L2 = 'اوي'
def name():
    while True:
        w = ''.join(g.choice(list(L1)) + (g.choice(list(L2)) if g.random() < .5 else '') for _ in range(3))
        if 4 <= len(w) <= 6: return w
names = []
seen = set()
while len(names) < M:
    w = name()
    if w not in seen: seen.add(w); names.append(w)
month = g.integers(0, 12, M); lam = 1 / np.arange(1, M + 1) ** S; lam /= lam.sum()
who = g.choice(M, N, p=lam); cnt = np.bincount(who, minlength=M)
say = lambda i: f'ولد {names[i]} في {MONTHS[month[i]]}.'
text = ' '.join(say(i) for i in who) + ' '; Z = torch.tensor(enc(text))
N1 = int((cnt == 1).sum()); GT = N1 / N; miss = float(lam[cnt == 0].sum())
print(f'{M} people, {N} sentences, {(cnt > 0).sum()} mentioned, {N1} once; Good-Turing N1/N = {GT:.4f}, true missing mass = {miss:.4f}')
T = 48; f = GPT(V, T, 192, 6, 4); opt = torch.optim.AdamW(f.parameters(), 1e-3, weight_decay=0.0); t0 = time.time(); log = []
for s in range(STEPS):
    lr = 1e-3 * min(1, (s + 1) / 200) * (0.1 + 0.9 * 0.5 * (1 + math.cos(math.pi * s / STEPS)))
    for p in opt.param_groups: p['lr'] = lr
    i = torch.randint(0, len(Z) - T - 1, (64,)); x = torch.stack([Z[j:j + T + 1] for j in i]); loss = f.loss(x); opt.zero_grad(); loss.backward(); opt.step()
    if s % 250 == 0 or s == STEPS - 1: log.append(dict(step=s, loss=float(loss))); print(s, round(float(loss), 3), round(time.time() - t0), flush=True)
@torch.no_grad()
def month_probs(ids):
    """probability of each of the 12 months after «ولد NAME في », from the letters: product of the letter probabilities of the month name and the full stop"""
    f.eval(); P = np.zeros((len(ids), 12))
    for m, mn in enumerate(MONTHS):
        for b in range(0, len(ids), 500):
            pr = [enc(f'ولد {names[i]} في ') for i in ids[b:b + 500]]; tail = enc(mn + '.')
            seqs = [p + tail for p in pr]; n = max(map(len, seqs)); X = torch.zeros(len(seqs), n, dtype=torch.long); mask = torch.zeros(len(seqs), n, dtype=torch.bool)
            for k, (p, q) in enumerate(zip(pr, seqs)): X[k, n - len(q):] = torch.tensor(q); mask[k, n - len(tail):] = True
            lp = F.log_softmax(f(X[:, :-1]), -1).gather(2, X[:, 1:, None])[..., 0]; P[b:b + 500, m] = (lp * mask[:, 1:]).sum(1).exp().numpy()
    return P
Q = g.choice(M, 6000, p=lam)                                     # fresh questions, same rates as the text
P = month_probs(list(Q)); top = P.argmax(1); conf = P.max(1) / P.sum(1); mass12 = P.sum(1); right = top == month[Q]
R = dict(M=M, N=N, s=S, mentioned=int((cnt > 0).sum()), N1=N1, good_turing=GT, missing_mass=miss, steps=STEPS, log=log, mass_on_months=float(mass12.mean()))
R['error_all'] = float(1 - right.mean())
R['by_count'] = {k: dict(share=float(sel.mean()), error=float(1 - right[sel].mean()), conf=float(conf[sel].mean())) for k, sel in
                 (('0', cnt[Q] == 0), ('1', cnt[Q] == 1), ('2', cnt[Q] == 2), ('3+', cnt[Q] >= 3)) if sel.any()}
bins = np.linspace(0, 1, 11); R['calibration'] = [dict(lo=float(a), hi=float(b), n=int(((conf >= a) & (conf < b + 1e-9)).sum()), conf=float(conf[(conf >= a) & (conf < b + 1e-9)].mean()), acc=float(right[(conf >= a) & (conf < b + 1e-9)].mean()))
                                                  for a, b in zip(bins[:-1], bins[1:]) if ((conf >= a) & (conf < b + 1e-9)).any()]
R['ece'] = sum(c['n'] * abs(c['conf'] - c['acc']) for c in R['calibration']) / len(Q)
t0 = 0.75; pen = t0 / (1 - t0); ts = np.round(np.linspace(0, .99, 100), 2)
R['grading'] = dict(t0=t0, penalty=pen, t=ts.tolist(),
    binary=[float(np.where(conf > t, right, 0).mean()) for t in ts], penalized=[float(np.where(conf > t, np.where(right, 1, -pen), 0).mean()) for t in ts],
    answered=[float((conf > t).mean()) for t in ts], wrong=[float(((conf > t) & ~right).mean()) for t in ts])
b = R['grading']; R['grading']['best_binary_t'] = float(ts[int(np.argmax(b['binary']))]); R['grading']['best_penalized_t'] = float(ts[int(np.argmax(b['penalized']))])
R['examples'] = [dict(name=names[i], count=int(cnt[i]), true=MONTHS[month[i]], said=MONTHS[int(P[k].argmax())], conf=float(conf[k])) for k, i in enumerate(Q[:400]) if cnt[i] <= 1][:12]
json.dump(R, open(OUT, 'w'), ensure_ascii=False, indent=1); print(json.dumps({k: v for k, v in R.items() if k not in ('log', 'calibration', 'grading', 'examples')}, ensure_ascii=False, indent=1))
print('best t: binary', b['best_binary_t'], 'penalized', b['best_penalized_t'], 'ECE', round(R['ece'], 4))
