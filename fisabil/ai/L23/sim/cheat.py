"""cheat.py LETTERS.npy OUT.json [STEPS] : three networks with the same number of weights learn the next letter on Arabic Wikipedia:
with the causal mask; without it (data leakage: the next letter is in the input); with the mask, but the loss is computed at the last letter only.
exam  : test on texts of 64 letters that were not used in training, the next letter is asked at every position: accuracy, and mean surprise in bits.
alone : the same at the last letter only, where the answer is never in the input.
write : text generated letter by letter."""
import json, math, sys, time, numpy as np, torch
from gpt import GPT
V, T, d, h, L, B, STEPS = 38, 64, 128, 4, 4, 32, int(sys.argv[3]) if len(sys.argv) > 3 else 6000
def train(a):
    mask, every, steps, path = a; torch.set_num_threads(1); Z = np.load(path, mmap_mode='r'); N = len(Z) - 3_000_000; r = np.random.default_rng(1); torch.manual_seed(1); f = GPT(V, T, d, h, L, mask)
    opt = torch.optim.AdamW(f.parameters(), 1e-3, betas=(.9, .95), weight_decay=.01); warm = min(200, steps // 10); sch = torch.optim.lr_scheduler.LambdaLR(opt, lambda i: min(1, (i + 1) / warm) * .5 * (1 + math.cos(math.pi * i / steps)))
    page = lambda n, lo, hi, r: torch.from_numpy(np.stack([Z[i:i + T + 1] for i in r.integers(lo, hi - T - 1, n)]).astype(np.int64)); C, t = [], time.time(); test = page(2000, N + 1_000_000, len(Z), np.random.default_rng(7))
    for i in range(steps):
        x = page(B, 0, N, r); loss = f.loss(x) if every else torch.nn.functional.cross_entropy(f(x[:, :-1])[:, -1], x[:, -1]); C.append(loss.item() / math.log(2)); opt.zero_grad(); loss.backward(); torch.nn.utils.clip_grad_norm_(f.parameters(), 1.); opt.step(); sch.step()
        if i % 500 == 0: print(mask, every, i, round(C[-1], 2), round(time.time() - t), flush=True)
    with torch.no_grad():
        S = torch.cat([f(p[:, :-1]) for p in test.split(100)]); y = test[:, 1:]; bits = torch.nn.functional.cross_entropy(S.transpose(1, 2), y, reduction='none') / math.log(2); ok = (S.argmax(2) == y).float()
    g = torch.Generator().manual_seed(3); start = test[:4, :20]; out = f.write(start, 80, g)
    return dict(mask=mask, every=every, curve=[float(np.mean(C[max(0, i - 25):i + 25])) for i in range(0, steps, 50)], first=C[0], exam=[float(ok.mean()), float(bits.mean())], place=bits.mean(0).tolist(), alone=[float(ok[:, -1].mean()), float(bits[:, -1].mean())], write=out.tolist()), {k: v for k, v in f.state_dict().items()}
if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor
    J = [(True, True, STEPS, sys.argv[1]), (False, True, STEPS, sys.argv[1]), (True, False, STEPS, sys.argv[1])]
    with ProcessPoolExecutor(3) as p: R = list(p.map(train, J))
    torch.save(R[0][1], sys.argv[2].replace('.json', '.pt')); json.dump(dict(V=V, T=T, d=d, L=L, steps=STEPS, runs=[r[0] for r in R]), open(sys.argv[2], 'w'))
    for r, _ in R: print({k: r[k] for k in ('mask', 'every', 'first', 'exam', 'alone')})
