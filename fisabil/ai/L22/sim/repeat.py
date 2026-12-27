"""repeat.py OUT.json : a page of n different signs out of N, in an order never seen before. Then a sign of the page comes again: what came after it?
Towers of 1 or 2 blocks (one head, no thinking part and with it). Nothing about any page can be known from the weights: the answer is only on the page. Test: 500 new pages, 8 signs of each asked."""
import json, sys, torch, torch.nn.functional as F
from concurrent.futures import ProcessPoolExecutor
from net import Net
N, n, K, d, STEPS = 40, 16, 8, 64, 2000
def batch(B, g, n=n, k=K):
    """a page of n different signs, then k signs of the page in any order (never the last one): at each of them the answer is the sign that came after it on the page"""
    x = torch.rand(B, N, generator=g).argsort(1)[:, :n]; t = torch.rand(B, n - 1, generator=g).argsort(1)[:, :k]; return torch.cat([x, x.gather(1, t)], 1), x.gather(1, t + 1), t
def run(a):
    L, m, seed = a; torch.set_num_threads(1); torch.manual_seed(seed); g = torch.Generator().manual_seed(seed); f = Net(N, d, 1, m, L, N); opt = torch.optim.Adam(f.parameters(), 3e-3); C = []
    for i in range(STEPS):
        x, y, _ = batch(64, g); loss = F.cross_entropy(f(x)[:, n:].reshape(-1, N), y.reshape(-1)); opt.zero_grad(); loss.backward(); opt.step()
        if i % 100 == 99:
            with torch.no_grad(): x, y, t = batch(500, g); C.append(float((f(x)[:, n:].argmax(2) == y).float().mean()))
    with torch.no_grad():
        f(x); W = [b.f.A[:, 0] for b in f.B]; look = lambda A, k: float(A[:, n:].gather(2, (t + k)[..., None]).mean()); prev = [float(A[:, 1:n, :n - 1].diagonal(dim1=1, dim2=2).mean()) for A in W]
    return dict(blocks=L, think=m, seed=seed, curve=C, right=C[-1], same=[look(A, 0) for A in W], after=[look(A, 1) for A in W], prev=prev, maps=[A[0].tolist() for A in W], page=x[0].tolist())
if __name__ == '__main__':
    J = [(1, 0, 0), (2, 0, 0), (1, 256, 0), (2, 0, 1), (2, 256, 0), (2, 0, 2)]
    with ProcessPoolExecutor(4) as p:
        R = []
        for r in p.map(run, J): R.append(r); print(r['blocks'], r['think'], r['seed'], round(r['right'], 3), [round(c, 2) for c in r['curve'][::3]], r['same'], r['after'], r['prev'], flush=True)
    json.dump(R, open(sys.argv[1], 'w'))
