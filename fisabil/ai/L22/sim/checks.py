"""checks.py OUT.json : the theorems of Lecture 22 against numbers that do not use them, and the numbers of the solved problems."""
import json, math, os, sys, numpy as np, torch
from net import Net, LayerNorm, Block, positions
from repeat import batch, N, n, K
torch.manual_seed(0); D = torch.float64; O = {}
# a memory written by hand: m neurons hold m facts exactly
d, m = 64, 500; x = torch.randn(m, d, dtype=D); x /= x.norm(dim=1, keepdim=True); v = torch.randn(m, d, dtype=D); G = x @ x.T - 2 * torch.eye(m, dtype=D); e = 1 - float(G.max()); f = lambda q: torch.relu((q @ x.T - (1 - e)) / e) @ v
O['memory'] = dict(m=m, d=d, eps=e, error=float((f(x) - v).abs().max()))
# the gradient through L layers whose Jacobian matrices have norm rho
L, r, d = 48, .1, 32; plain, add = [], []
for s in range(200):
    a = b = torch.nn.functional.normalize(torch.randn(d, dtype=D), dim=0)
    for _ in range(L): J = torch.randn(d, d, dtype=D); J *= r / torch.linalg.matrix_norm(J, 2); a = J.T @ a; b = b + J.T @ b
    plain.append(float(a.norm())); add.append(float(b.norm()))
O['message'] = dict(L=L, rho=r, plain=max(plain), bound=r ** L, add=[min(add), max(add)], bounds=[(1 - r) ** L, (1 + r) ** L])
# layer normalization: a scale and a shift of the input do not change the output, and the gradient agrees
g = LayerNorm(d).double(); g.g.data.uniform_(.5, 2); g.b.data.normal_(); w = torch.randn(d, dtype=D); X = torch.randn(d, dtype=D)
def grad(X): X = X.clone().requires_grad_(True); (g(X) @ w).backward(); return X.grad
O['level'] = dict(same=float((g(100 * X + 3) - g(X)).abs().max()), along=float(grad(X) @ (X - X.mean())), shift=float(grad(X).sum()), tenfold=float(grad(X).norm() / grad(10 * X).norm()))
# weights of GPT-2 small (with a bias in every matrix): counted, not from the formula
d, L = 768, 12; b = Block(4 * 12, 12, 16 * 12); per = lambda d: 4 * (d * d + d) + (d * 4 * d + 4 * d) + (4 * d * d + d) + 2 * 2 * d; O['gpt2'] = dict(block=per(d), blocks=L * per(d), all=L * per(d) + 50257 * d + 1024 * d + 2 * d); u = 48; O['count'] = [sum(p.numel() for p in b.parameters()), per(u) - 4 * u]
# one layer cannot (theorem): the four texts of the proof, 3000 random one-layer networks with one head: Z (score y - score y') adds up to nothing
bad = 0
for s in range(3000):
    t = torch.Generator().manual_seed(s); R = lambda *a: torch.randn(*a, dtype=D, generator=t); d = 16; E, P = R(6, d), R(9, d); Q, Kk, V, U = R(d, d) / 4, R(d, d) / 4, R(d, d) / 4, R(6, d)
    def score(p):
        x = E[p] + P[:len(p)]; a = torch.exp((x[-1] @ Q) @ (x @ Kk).T / 4); h = x[-1] * a.sum() + a @ (x @ V); return float((U[2] - U[3]) @ h)
    # words: 0 = s asked, 1 = u, 2 = y, 3 = y'
    A = [score([0, 2, 1, 3, 0]), score([1, 2, 0, 3, 0]), score([0, 3, 1, 2, 0]), score([1, 3, 0, 2, 0])]; bad += abs(A[0] + A[3] - A[1] - A[2]) > 1e-9 * sum(map(abs, A))
O['one'] = dict(networks=3000, break_the_rule=bad)
# two layers can: written by hand, no training. The vector has three parts: word | position | previous word
def hand(B, seed):
    q = torch.Generator().manual_seed(seed); ds, dc = 128, 64; C = positions(n + K, dc); x = torch.rand(B, N, generator=q).argsort(1)[:, :n]; t = torch.rand(B, n - 1, generator=q).argsort(1)[:, :K]; Z = torch.randn(B, N, ds, dtype=D, generator=q); Z /= Z.norm(dim=2, keepdim=True)   # every word of every text is new
    S = Z.gather(1, x[..., None].expand(-1, -1, ds)); S = torch.cat([S, S.gather(1, t[..., None].expand(-1, -1, ds))], 1)
    prev = torch.zeros(n + K, dc, dtype=D); prev[1:] = C[:-1]      # the query 'one position before' = the position encoding rotated back (Lecture 21)
    note = torch.softmax(40 * prev @ C.T, 1) @ S; note[:, 0] = 0                                 # layer 1: note = the previous word
    a = torch.softmax(40 * S[:, n:] @ note[:, :n].transpose(1, 2), 2); y = a @ S[:, :n]          # layer 2: query = the word, key = the note, value = the word
    return float(((y @ S[:, :n].transpose(1, 2)).argmax(2) == t + 1).double().mean())
O['hand'] = hand(2000, 0)
# numbers of the problems
O['whisper'] = (5.4e-10) ** (1 / 8); O['paths'] = [math.comb(48, k) * .1 ** k / 1.1 ** 48 for k in range(12)]; O['mean_path'] = 48 * .1 / 1.1
T = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "results", "tower.json")))['start']; O['walk'] = dict(level=[round(T['block']['up'][k], 2) for k in (0, 12, 24, 36, 48)], plain_add=[round(T['add']['up'][k], 2) for k in (0, 12, 24, 36, 48)], c2=T['block']['up'][48] ** 2 / 48 - 1 / 48)
json.dump(O, open(sys.argv[1], 'w'), indent=1); print(json.dumps(O, indent=0))
