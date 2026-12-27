"""votes.py OUT.json DIRECT.pt : Lecture 29, part 4. What does a vote of many chains repair, and what not?
steps  : the machine that learned from the careless teacher of learn.py (every step wrong with chance 0.2, dice): k = 8 swaps, chains drawn at temperature 1, the last places vote.
direct : the machine of direct.py that answers at once: its answers to the same questions are drawn from its own probabilities, and vote.
Theory for 'steps' : a chain ends at the right cup with chance q = 1/5 + 4/5 (3/4)^8 and at each of the 4 others with chance (1 - q)/4; chains are independent; the winner is the
cup with the most votes (ties by dice). Its chance is computed by drawing 200 000 votes from these five chances (multinomial): no network in it."""
import json, os, sys, time
import numpy as np
from cups import *
torch.set_num_threads(int(os.environ.get('TH', 1))); k, eps, M = 8, .2, 2000; NV = [1, 3, 5, 11, 21, 41, 81, 161, 321]; t0 = time.time(); g = torch.Generator().manual_seed(5); h = np.random.default_rng(5)


def winner(C, r):
    """C (M, 5): votes for every cup; the winner, ties by dice"""
    return (C + r.random(C.shape) * .5).argmax(1)


f = machine(k, 1, 0, True, 64, 4)
def careless(i): p0 = torch.randint(0, N, (256,), generator=g); S = torch.randint(0, 10, (256, k), generator=g); return p0, S, follow(p0, S, eps, g)
train(f, loss_steps, careless, 1500, 2e-3); p0, S, P = questions(M, k, g); y = P[:, -1].numpy(); print('trained', round(time.time() - t0), 's', flush=True)
top = max(NV); E = []
for i in range(0, top, 20): m = min(20, top - i); E.append(write(f, p0.repeat(m), S.repeat(m, 1), g=g)[:, -1].view(m, M))
E = torch.cat(E).numpy(); R = dict(k=k, eps=eps, questions=M, votes=NV, one=float((E == y).mean()), steps=[], theory=[], greedy=float((write(f, p0, S, tau=0)[:, -1] == P[:, -1]).float().mean()))
q = .2 + .8 * (1 - 1.25 * eps) ** k; R['q'] = q
for n in NV:
    C = np.stack([(E[:n] == c).sum(0) for c in range(N)], 1); R['steps'].append(float((winner(C, h) == y).mean()))
    T = h.multinomial(n, [q] + [(1 - q) / 4] * 4, 200000); R['theory'].append(float((winner(T, h) == 0).mean()))
W = torch.load(sys.argv[2]); K, d = W['places.weight'].shape[0] - 1, W['words.weight'].shape[1]; L = 1 + max(int(n.split('.')[1]) for n in W if n.startswith('blocks')); f = GPT(V, K + 1, d, 4, L); f.load_state_dict(W); f.eval()
Q = answers(f, p0, S)[:, k - 1].numpy().astype(float); Q /= Q.sum(1, keepdims=True); R['direct_floors'] = L; R['direct_one'] = float(Q[np.arange(M), y].mean()); R['direct_best'] = float((Q.argmax(1) == y).mean()); R['direct'] = []
for n in NV: C = np.stack([h.multinomial(n, v) for v in Q]); R['direct'].append(float((winner(C, h) == y).mean()))
R['seconds'] = time.time() - t0; json.dump(R, open(sys.argv[1], 'w')); print({a: (np.round(b, 3).tolist() if isinstance(b, list) else b) for a, b in R.items()})
