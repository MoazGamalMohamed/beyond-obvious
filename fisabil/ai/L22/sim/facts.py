"""facts.py OUT.json : 4000 facts with random answers: (one of 200 things, one of 20 questions) -> one of 20 answers. The text is two words, the thing and the question; the answer is read at the question.
One layer: attention alone, or attention and a feed-forward network with m hidden neurons. Share of the facts that are answered right after training (nothing else could be asked: there is no rule)."""
import json, sys, torch, torch.nn.functional as F
from concurrent.futures import ProcessPoolExecutor
from net import Net
E, Q, A, d, STEPS = 200, 20, 20, 32, 2000
def run(a):
    m, seed = a; torch.set_num_threads(1); torch.manual_seed(seed); y = torch.randint(A, (E * Q,)); x = torch.stack([torch.arange(E).repeat_interleave(Q), E + torch.arange(Q).repeat(E)], 1); f = Net(E + Q, d, 2, m, 1, A); opt = torch.optim.Adam(f.parameters(), 5e-3); sch = torch.optim.lr_scheduler.OneCycleLR(opt, 1e-2, STEPS)
    for i in range(STEPS): loss = F.cross_entropy(f(x)[:, 1], y); opt.zero_grad(); loss.backward(); opt.step(); sch.step()
    with torch.no_grad(): return m, seed, float((f(x)[:, 1].argmax(1) == y).float().mean()), sum(p.numel() for p in f.parameters())
if __name__ == '__main__':
    with ProcessPoolExecutor(4) as p: R = list(p.map(run, [(m, s) for m in (512, 0, 256, 128, 64, 32, 16) for s in range(2)]))
    for r in R: print(r, flush=True)
    json.dump(R, open(sys.argv[1], 'w'))
