"""touch.py OUT.json STEPS.pt : Lecture 29, parts 2 and 6. Is the written chain the real cause of the answer? Change it by hand and look at the end.
The step-by-step version of direct.py, K = 24 swaps, 5000 new questions; it always writes the most probable token.
  change : after t steps the place it wrote is replaced by another cup. Does the end follow the text (the place reached from the false cup) or the truth?
  forget : after t steps the start and the t swaps that are already done are replaced by others drawn at random. Does it still arrive? If the last place says all, the past is not needed."""
import json, sys
from cups import *
torch.set_num_threads(1); W = torch.load(sys.argv[2]); V0, d = W['embedding.weight'].shape; K = (W['positions.weight'].shape[0] - 2) // 2; L = 1 + max(int(n.split('.')[1]) for n in W if n.startswith('layers'))
f = GPT(V, 2 * K + 2, d, 4, L); f.load_state_dict(W); f.eval(); g = torch.Generator().manual_seed(11); p0, S, P = questions(5000, K, g); A = write(f, p0, S, tau=0)
R = dict(K=K, layers=L, right=float((A[:, -1] == P[:, -1]).float().mean()), change=[], forget=[])
for t in (4, 8, 12, 16, 20):
    a = A[:, :t].clone(); a[:, -1] = (a[:, -1] + torch.randint(1, N, (len(a),), generator=g)) % N; Z = write(f, p0, S, tau=0, start=a); false = follow(a[:, -1], S[:, t:])
    R['change'].append(dict(t=t, text=float((Z[:, -1] == false[:, -1]).float().mean()), truth=float((Z[:, -1] == P[:, -1]).float().mean())))
    S2 = S.clone(); S2[:, :t] = torch.randint(0, 10, (len(S), t), generator=g); q0 = torch.randint(0, N, p0.shape, generator=g); Z = write(f, q0, S2, tau=0, start=A[:, :t]); R['forget'].append(dict(t=t, right=float((Z[:, -1] == P[:, -1]).float().mean())))
json.dump(R, open(sys.argv[1], 'w')); print(R)
