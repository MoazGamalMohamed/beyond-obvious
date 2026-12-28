"""train.py LETTERS.npy OUT.pt [L d h T steps lr batch data] : one small language model (sim/gpt.py, the architecture of Lecture 23) learns Arabic Wikipedia letter by letter, from random weights.
Kept along the way (OUT.json): loss on the training text and on the test text, what it generates, and three tests that are not part of the training goal:
  agree : after a noun and an adjective, does it put ة when the noun has ة (المدينة جميلة) and a space when it has none (البيت جميل)?
  start, inside : loss at the first letter of a word, and at the letters after it
  copy  : 24 random letters, written twice: share of correct predictions in the second copy
data = number of letters it may learn from (0 = all but the last 3 million, which are kept for the test)."""
import json, math, sys, time, numpy as np, torch, torch.nn.functional as F
from gpt import GPT
a = sys.argv; Lf, d, h, T, STEPS, LR, B, DATA = (int(a[3]) if len(a) > 3 else 6), (int(a[4]) if len(a) > 4 else 256), (int(a[5]) if len(a) > 5 else 8), (int(a[6]) if len(a) > 6 else 128), (int(a[7]) if len(a) > 7 else 20000), (float(a[8]) if len(a) > 8 else 1e-3), (int(a[9]) if len(a) > 9 else 32), (int(a[10]) if len(a) > 10 else 0)
ABC = ' .' + 'ءآأؤإئابةتثجحخدذرزسشصضطظعغفقكلمنهوىي'; V = len(ABC); enc = lambda s: [ABC.index(c) for c in s]; dec = lambda v: ''.join(ABC[i] for i in v)
Z = np.load(a[1], mmap_mode='r'); N = len(Z) - 3_000_000; N = min(N, DATA) if DATA else N; torch.manual_seed(0); r = np.random.default_rng(0); torch.set_num_threads(4)
sample = lambda n, lo, hi, g: torch.from_numpy(np.stack([Z[i:i + T + 1] for i in g.integers(lo, hi - T - 1, n)]).astype(np.int64))
VAL = sample(200, len(Z) - 3_000_000, len(Z), np.random.default_rng(7)); TRN = sample(200, 0, N, np.random.default_rng(8))
FEM = 'المدينة الشجرة السيارة المدرسة الغرفة الحديقة القرية الجامعة اللغة الدولة الطاولة الرسالة المكتبة الساحة البحيرة الجزيرة'.split(); MAS = 'البيت الكتاب الطريق البحر الجبل القصر المسجد النهر الباب المكان الشارع البلد المطار الجسر الحقل الميناء'.split(); ADJ = 'جميل كبير صغير قديم جديد بعيد طويل واسع'.split()
f = GPT(V, T, d, h, Lf); n_w = sum(p.numel() for p in f.parameters()); opt = torch.optim.AdamW(f.parameters(), LR, betas=(.9, .95), weight_decay=.1); warm = 300
sch = torch.optim.lr_scheduler.LambdaLR(opt, lambda i: min(1, (i + 1) / warm) * (.1 + .9 * .5 * (1 + math.cos(math.pi * min(i, STEPS) / STEPS))))
@torch.no_grad()
def measure(step):
    f.eval(); o = dict(step=step)
    for k, X in (('train', TRN), ('val', VAL)):
        S = torch.cat([f(x[:, :-1]) for x in X.split(100)]); b = F.cross_entropy(S.transpose(1, 2), X[:, 1:], reduction='none') / math.log(2); o[k] = float(b.mean())
        if k == 'val': s = X[:, :-1] == 0; o['start'] = float(b[s].mean()); o['inside'] = float(b[(~s) & (X[:, 1:] != 0) & (X[:, 1:] != 1)].mean())
    ok = []
    for nouns, want in ((FEM, ABC.index('ة')), (MAS, 0)):
        for w in nouns:
            for j in ADJ:
                x = torch.tensor([enc('. ' + w + ' ' + j)]); p = torch.softmax(f(x)[0, -1], 0); other = 0 if want else ABC.index('ة'); ok.append(bool(p[want] > p[other]))
    o['agree'] = float(np.mean(ok)); o['agree_f'] = float(np.mean(ok[:len(ok) // 2])); o['agree_m'] = float(np.mean(ok[len(ok) // 2:]))
    g = torch.Generator().manual_seed(1); s = torch.randint(2, V, (200, 24), generator=g); x = torch.cat([s, s], 1); o['copy'] = float((f(x[:, :-1])[:, 24:].argmax(2) == x[:, 25:]).float().mean())
    g = torch.Generator().manual_seed(2); o['write'] = [dec(v) for v in f.write(torch.tensor([enc('. ')] * 3), 150, g)[:, 2:].tolist()]
    f.train(); return o
R = dict(L=Lf, d=d, h=h, T=T, steps=STEPS, lr=LR, batch=B, data=N, weights=n_w, log=[], curve=[]); SNAP = sorted({0, 30, 100, 300, 1000, 3000, STEPS} | set(range(0, STEPS + 1, max(1, STEPS // 40)))); t0 = time.time(); C = []
for i in range(STEPS + 1):
    if i in SNAP: R['log'].append(measure(i)); L_ = R['log'][-1]; print(i, round(L_['train'], 3), round(L_['val'], 3), L_['agree'], L_['copy'], round(time.time() - t0), L_['write'][0][:60], flush=True); json.dump(R, open(a[2].replace('.pt', '.json'), 'w'), ensure_ascii=False)
    if i == STEPS: break
    x = sample(B, 0, N, r); loss = f.loss(x); C.append(loss.item() / math.log(2)); opt.zero_grad(); loss.backward(); torch.nn.utils.clip_grad_norm_(f.parameters(), 1.); opt.step(); sch.step()
    if i % 50 == 49: R['curve'].append(float(np.mean(C[-50:])))
R['seconds'] = time.time() - t0; torch.save(f.state_dict(), a[2]); json.dump(R, open(a[2].replace('.pt', '.json'), 'w'), ensure_ascii=False)
