"""jobs.py [OUT.json] : writes fisabil/ai/sim_job.json (or OUT.json) for the scaling experiment of Lecture 27 (one GitHub computer per training).
Compute of one training: C = (6 N + 6 L T d) D floating-point operations (Kaplan et al. 2020, eq. 2.1, forward + backward = 3 x forward),
N = all weights, D = letters seen = steps x 32 pages x 128 letters. For each budget C and each shape, D = C / (6 N + 6 L T d).
A training is kept only if it sees every letter at most once (D <= 219 million) and has at least 500 steps."""
import json, sys, torch
from gpt import GPT
SHAPES = [(2, 64, 2), (3, 96, 3), (4, 128, 4), (4, 192, 6), (6, 256, 8), (6, 320, 10), (8, 384, 12), (8, 512, 16)]
BUDGETS = {'1e14': 1e14, '3e14': 3e14, '1e15': 1e15, '3e15': 3e15}
T, B, MAXD = 128, 32, 219_000_000
jobs = []
for c, C in BUDGETS.items():
    for L, d, h in SHAPES:
        N = sum(p.numel() for p in GPT(38, T, d, h, L).parameters()); D = C / (6 * N + 6 * L * T * d); steps = round(D / (B * T))
        if steps < 500 or D > MAXD or (C >= 3e15 and N < 4e6): continue      # the last rule: small shapes at the largest budget would take longer than the 340 minutes of one computer
        name = f'c{c}_L{L}d{d}'; print(name, N, steps)
        jobs.append(dict(name=name, dir='L27/sim', run=f'python get.py $DATA && python text.py $DATA/0.parquet $DATA && python train.py $DATA/letters.npy $OUT/{name}.pt {L} {d} {h} {T} {steps} 1e-3 {B} 0', shape=[L, d, h, T, steps, B]))
json.dump(dict(jobs=jobs), open(sys.argv[1] if len(sys.argv) > 1 else '../../sim_job.json', 'w'), indent=1); print(len(jobs), 'trainings')
