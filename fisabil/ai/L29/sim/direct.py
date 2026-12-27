"""direct.py OUT.json KIND FLOORS SEED : Lecture 29, part 1. One training: the machine that answers at once (KIND = direct) or the machine that writes its steps (KIND = steps), with FLOORS floors.
Test: 20 000 new questions; share of right places after t = 1..K swaps. The machine 'steps' reads only its own writing (the most probable piece every time).
Theory of forgetting: a swap that nobody followed leaves half of what we know about the ball: it moves the cup of the ball with chance 4/10, to one of 4 others, so the
advantage over luck is multiplied by 1 - (4/10)(5/4) = 1/2. A machine that follows r swaps and no more is right with chance 1/5 + 4/5 (1/2)^(t-r) for t > r."""
import json, os, sys, time
from cups import *
torch.set_num_threads(int(os.environ.get('TH', 1))); OUT, KIND, L, SEED = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
K = int(os.environ.get('K', 24)); STEPS = int(os.environ.get('STEPS', 6000 if KIND == 'direct' else 1500)); B = int(os.environ.get('B', 128)); t0 = time.time()
g = torch.Generator().manual_seed(1000 + SEED); f = machine(K, L, SEED, KIND == 'steps')
log = train(f, loss_steps if KIND == 'steps' else loss_direct, lambda i: questions(B, K, g), STEPS, say=250)
p0, S, P = questions(20000, K, torch.Generator().manual_seed(7)); A = []
for i in range(0, len(p0), 2000): A.append(write(f, p0[i:i + 2000], S[i:i + 2000], tau=0) if KIND == 'steps' else answers(f, p0[i:i + 2000], S[i:i + 2000]).argmax(2))
A = torch.cat(A); acc = (A == P).float().mean(0)
json.dump(dict(kind=KIND, floors=L, seed=SEED, K=K, steps=STEPS, batch=B, parameters=sum(p.numel() for p in f.parameters()), log=log, acc=[float(v) for v in acc], seconds=time.time() - t0), open(OUT, 'w'))
torch.save(f.state_dict(), OUT.replace('.json', '.pt')); print(KIND, L, SEED, round(time.time() - t0), 's', [round(float(v), 3) for v in acc])
