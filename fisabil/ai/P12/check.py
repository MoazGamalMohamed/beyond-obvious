"""check.py OUT.json : every number of problem video 12 (Lectures 25 and 26), made by programs that do not use the formula of the solution.
Needs NumPy and PyTorch; a few seconds."""
import itertools, json, math, sys
import numpy as np, torch
torch.manual_seed(12); R = {}
# 1  temperature by hand: the softmax of the scores divided by tau, done by torch; and the second way, p^(1/tau) divided by its sum
s = torch.tensor([2., 0.]); p1 = torch.softmax(s, 0)
R['temp'] = {str(t): dict(p=float(torch.softmax(s / t, 0)[0]), power=float(p1[0] ** (1 / t) / (p1 ** (1 / t)).sum())) for t in (0.5, 1.0, 2.0)}
R['temp_check'] = max(abs(v['p'] - v['power']) for v in R['temp'].values())
# 2  the coin: all 2^10 sequences written out one by one; the most likely one, and the chance of exactly 9 heads
q, N = 0.9, 10; best, p9, one9 = None, 0., 0.
for seq in itertools.product((1, 0), repeat=N):
    p = math.prod(q if x else 1 - q for x in seq)
    if best is None or p > best[1]: best = (seq, p)
    if sum(seq) == 9: p9 += p; one9 = p
PK = [0.] * (N + 1)
for seq in itertools.product((1, 0), repeat=N): PK[sum(seq)] += math.prod(q if x else 1 - q for x in seq)
R['coin'] = dict(best=list(best[0]), p_best=best[1], p9=p9, one9=one9, n_seq=2 ** N, PK=PK)
# 3  nucleus sampling: sort, add up from the largest, keep the fewest that reach p, divide by their sum
def nucleus(P, top):
    P = np.array(P); o = np.argsort(-P, kind='stable'); c = np.cumsum(P[o]); n = int(np.searchsorted(c, top - 1e-12) + 1); keep = o[:n]; return (P[keep] / P[keep].sum()).tolist()
P = [0.6, 0.2, 0.1, 0.05, 0.05]; R['nucleus'] = {str(t): nucleus(P, t) for t in (0.5, 0.75, 0.9)}; R['nucleus_flat'] = len(nucleus([0.25] * 4, 0.75))
# 4  the loss mask: torch's cross entropy on 19 places (12 of the question at 1/2, 7 of the answer at 0.9), with the mask and without
logp = torch.log(torch.tensor([0.5] * 12 + [0.9] * 7)); m = torch.tensor([0.] * 12 + [1.] * 7)
R['mask'] = dict(masked=float(-(logp * m).sum() / m.sum() / math.log(2)), unmasked=float(-logp.mean() / math.log(2)), question_share=float(-logp[:12].sum() / -logp.sum()))
# 5  the count of low-rank adaptation: the weights torch really makes for A (r x d) and B (d x r); the rank of B A
R['lora'] = {}
for d, r in ((256, 1), (4096, 8)):
    A = torch.nn.Linear(d, r, bias=False); B = torch.nn.Linear(r, d, bias=False); n = sum(p.numel() for p in (*A.parameters(), *B.parameters()))
    R['lora'][f'{d}_{r}'] = dict(added=n, full=d * d, share=n / (d * d))
    if d == 256: R['lora'][f'{d}_{r}']['rank'] = int(torch.linalg.matrix_rank(B.weight @ A.weight))      # B A has rank r: one direction read, one written
# 6  catastrophic forgetting in the harmonic approximation: gradient descent on the old loss (1/2) h x^2 (curvature h) plus the new (1/2) k (x - 1)^2 from x = 0, h = 3, k = 1
h, k, x = 3., 1., 0.
for _ in range(2000): x -= 0.05 * (h * x + k * (x - 1))
R['spring'] = dict(x=x, old=0.5 * h * x * x, new=0.5 * k * (x - 1) ** 2)
for hh in (1e-3, 1e3):
    x = 0.
    for _ in range(200000): x -= min(0.05, 0.5 / (hh + k)) * (hh * x + k * (x - 1))
    R['spring'][f'x_h{hh:g}'] = x
json.dump(R, open(sys.argv[1] if len(sys.argv) > 1 else 'check.json', 'w'), indent=1)
print(json.dumps(R, indent=0)[:2500])
