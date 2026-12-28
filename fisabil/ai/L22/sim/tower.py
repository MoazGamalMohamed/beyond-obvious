"""tower.py OUT.json : how the scale of the vector and the gradient change through many layers, and whether training succeeds.
start : before learning, root mean square of the d numbers of a word after every layer, and of dL/dX at every layer (L = a fixed random linear function of the last one). 8 networks of 48 layers.
learn : the previous name among 12 names, 500 training steps, networks of 1 to 32 layers. Accuracy on new texts.
Three kinds: plain (the output replaces the vector), add (residual connection: the output is added), block (residual connection, and layer normalization before every part)."""
import json, sys, torch, torch.nn.functional as F
from concurrent.futures import ProcessPoolExecutor
from net import Net
KIND = dict(plain=(False, False), add=(False, True), block=(True, True)); d, h, m = 32, 2, 64
def start(kind, L=48, S=8):
    up, dn = [0] * (L + 1), [0] * (L + 1)
    for s in range(S):
        torch.manual_seed(s); norm, add = KIND[kind]; f = Net(30, d, h, m, L, 1, norm, add); X = torch.randn(4, 12, d, requires_grad=True); H = [X]
        for b in f.B: H.append(b(H[-1])); H[-1].retain_grad()
        (f.n(H[-1]) * torch.randn(4, 12, d)).sum().backward()
        for i, x in enumerate(H): up[i] += float(x.detach().pow(2).mean()) / S; dn[i] += float(x.grad.pow(2).mean()) / S
    return dict(up=[v ** .5 for v in up], down=[v ** .5 for v in dn])
def learn(a):
    kind, L, seed = a; torch.set_num_threads(1); torch.manual_seed(seed); g = torch.Generator().manual_seed(seed); f = Net(30, d, h, m, L, 30, *KIND[kind]); opt = torch.optim.Adam(f.parameters(), 1e-3); row = lambda B: torch.rand(B, 30, generator=g).argsort(1)[:, :12]
    for i in range(500):
        x = row(64); loss = F.cross_entropy(f(x)[:, 1:].reshape(-1, 30), x[:, :-1].reshape(-1)); opt.zero_grad(); loss.backward(); opt.step()
    with torch.no_grad(): x = row(500); return kind, L, seed, float((f(x)[:, 1:].argmax(2) == x[:, :-1]).float().mean())
if __name__ == '__main__':
    R = dict(start={k: start(k) for k in KIND})
    for k in KIND: print(k, [f'{v:.2g}' for v in R['start'][k]['up'][::8]], [f'{v:.2g}' for v in R['start'][k]['down'][::8]], flush=True)
    J = [(k, L, s) for L in (1, 2, 4, 8, 16, 32) for k in KIND for s in range(2)]
    with ProcessPoolExecutor(4) as p: R['learn'] = list(p.map(learn, J[::-1]))
    for L in (1, 2, 4, 8, 16, 32): print(L, {k: [round(r[3], 2) for r in R['learn'] if r[0] == k and r[1] == L] for k in KIND}, flush=True)
    json.dump(R, open(sys.argv[1], 'w'))
