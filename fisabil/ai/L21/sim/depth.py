"""depth.py OUT.json : looks stacked on looks, before any learning. How alike do the words become? Mean cosine between the arrows of 12 words, 40 random networks.
'pure' = the arrow is replaced by what it read; 'added' = what it read is added to the arrow."""
import json, sys, torch
from net import Attend
torch.manual_seed(0); torch.set_grad_enabled(False); d, n, L, S = 64, 12, 12, 40; R = {}
def alike(X): U = X / X.norm(dim=2, keepdim=True); G = U @ U.transpose(1, 2); return float((G.sum() - S * n) / (S * n * (n - 1)))
for name in ('pure', 'added'):
    F = [[Attend(d, 2) for _ in range(S)] for _ in range(L)]; X = torch.randn(S, n, d); r = [alike(X)]
    for l in range(L): Y = torch.stack([F[l][i](X[i:i + 1])[0] for i in range(S)]); X = X + Y if name == 'added' else Y; r.append(alike(X))
    R[name] = r; print(name, [round(v, 3) for v in r])
json.dump(R, open(sys.argv[1], 'w'))
