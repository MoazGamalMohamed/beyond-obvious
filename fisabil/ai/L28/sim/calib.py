"""calib.py LETTERS.npy MODEL.pt OUT.json : Lecture 28, part 2. Is the model of Lecture 24 calibrated: does its confidence match its accuracy?
Over 51 200 positions (800 windows x the second half of 128 letters) of Wikipedia text it never trained on: the probability it gives its top letter (confidence) against how often that letter is right.
Claim (cross-entropy is a proper scoring rule): training to the lowest surprise makes the stated probabilities match the frequencies, so the points lie on the diagonal.
Then the same model with a temperature tau (Lecture 25): tau < 1 makes it overconfident, tau > 1 underconfident (confidence below accuracy); the expected calibration error ECE grows on both sides."""
import json, math, sys, numpy as np, torch
from gpt import GPT
torch.set_num_threads(4); A = sys.argv
Z = np.load(A[1], mmap_mode='r'); S0 = torch.load(A[2]); T = S0['positions.weight'].shape[0]; d = S0['embedding.weight'].shape[1]; L = 1 + max(int(k.split('.')[1]) for k in S0 if k.startswith('layers.')); H = 8 if d >= 256 else 4
V = S0['embedding.weight'].shape[0]; f = GPT(V, T, d, H, L); f.load_state_dict(S0); f.eval()
X = torch.from_numpy(np.stack([Z[i:i + T + 1] for i in np.random.default_rng(3).integers(len(Z) - 3_000_000, len(Z) - T - 1, 800)]).astype(np.int64))
with torch.no_grad(): S = torch.cat([f(x[:, :-1]) for x in X.split(50)])[:, T // 2:]           # second half of each window: the model has a long past to read
Y = X[:, 1:][:, T // 2:]; S, Y = S.reshape(-1, V), Y.reshape(-1)
bins = np.linspace(0, 1, 11); R = dict(positions=int(len(Y)), T=T, d=d, L=L)
for tau in (0.5, 0.7, 1.0, 1.5, 2.0):
    P = torch.softmax(S / tau, 1); c, k = P.max(1); ok = (k == Y).numpy(); c = c.numpy(); rows = []
    for a, b in zip(bins[:-1], bins[1:]):
        s = (c >= a) & (c < b) if b < 1 else (c >= a)
        if s.sum() >= 30: rows.append(dict(lo=float(a), hi=float(b), n=int(s.sum()), conf=float(c[s].mean()), acc=float(ok[s].mean())))
    R[str(tau)] = dict(rows=rows, ece=sum(r['n'] * abs(r['conf'] - r['acc']) for r in rows) / len(c), acc=float(ok.mean()), conf=float(c.mean()),
                       bits=float(-torch.log2(P[torch.arange(len(Y)), Y]).mean()))
    print(tau, round(R[str(tau)]['ece'], 4), round(R[str(tau)]['acc'], 3), round(R[str(tau)]['conf'], 3), round(R[str(tau)]['bits'], 3))
json.dump(R, open(A[3], 'w'), indent=1)
