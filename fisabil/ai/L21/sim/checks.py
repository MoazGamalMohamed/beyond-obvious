"""checks.py OUT.json : the theorems of Lecture 21 against numbers that do not use them.
1 reordering the words reorders the outputs; 2 the sines and cosines: one step is one rotation, and the product of two positions depends only on their distance; 3 a head written by hand whose weight is on the previous word;
4 one head cannot tell before from after: a linear programme searches ALL output matrices and finds none, for two heads it finds one; 5 eight numbers of a head written by hand that solve 'it' in one layer with two heads"""
import json, math, sys, torch, numpy as np
from scipy.optimize import linprog
from net import Attend, Net, positions
torch.set_grad_enabled(False); torch.set_default_dtype(torch.float64); torch.manual_seed(3); R = {}
f = Attend(32, 4); X = torch.randn(1, 9, 32); P = torch.randperm(9); R['shuffle'] = float((f(X[:, P]) - f(X)[:, P]).abs().max()); R['shuffle_with_places'] = float((f((X + positions(9, 32))[:, P]) - f(X[:, P] + positions(9, 32))).abs().max())
d = 64; C = positions(400, d); w = 10000. ** (-torch.arange(0, d, 2) / d); s = 7; T = torch.zeros(d, d)
for i in range(d // 2): c, z = math.cos(w[i] * s), math.sin(w[i] * s); T[2 * i:2 * i + 2, 2 * i:2 * i + 2] = torch.tensor([[c, z], [-z, c]])
R['turn'] = float((C[:-s] @ T.T - C[s:]).abs().max()); G = C @ C.T; R['product'] = float(max((G[t, t + 20] - torch.cos(20 * w).sum()).abs() for t in range(0, 380, 19))); R['by_distance'] = [float(torch.cos(k * w).sum() / (d / 2)) for k in range(0, 60)]
B = torch.zeros(d, d)
for i in range(d // 2): c, z = math.cos(w[i]), math.sin(w[i]); B[2 * i:2 * i + 2, 2 * i:2 * i + 2] = torch.tensor([[c, -z], [z, c]])
S = (C @ B.T) @ C.T; R['one_back'] = float((S[1:].argmax(1) == torch.arange(399)).double().mean()); R['nearest_other'] = float(max(torch.cos(k * w).sum() / (d / 2) for k in range(1, 400)))
R['one_back_weight'] = {str(b): float(torch.softmax(b * S[1:60, :60], 1)[torch.arange(59), torch.arange(59)].mean()) for b in (1, 5, 20)}
def tables(A, N=5):
    """A[h] = weights of a head on (before, after). Is there a matrix M_h (N x N) for each head and each question, so that the right name beats every other name by 1 in all N(N-1) sentences?"""
    H = len(A); ok = []
    for q in (0, 1): ok.append([])
    for q in (0, 1):
        rows = []
        for a in range(N):
            for b in range(N):
                if a == b: continue
                y = (a, b)[q]
                for x in range(N):
                    if x == y: continue
                    r = np.zeros((H, N, N))
                    for h in range(H): r[h, x, a] += A[h][0]; r[h, y, a] -= A[h][0]; r[h, x, b] += A[h][1]; r[h, y, b] -= A[h][1]
                    rows.append(r.ravel())
        k = linprog(np.zeros(H * N * N), A_ub=np.array(rows), b_ub=-np.ones(len(rows)), bounds=(None, None)); ok[q] = k.status == 0
    return ok[0] and ok[1]
g = np.linspace(0, 1, 21); R['one_head_found'] = sum(tables([(a, 1 - a)]) for a in g); R['two_heads_found'] = bool(tables([(1, 0), (0, 1)])); R['two_blurred_heads_found'] = bool(tables([(.7, .3), (.4, .6)]))
# theorem 5: head 1 scores: outside 5, 'small' 10, others 0; head 2: inside 5, 'big' 10. Weight that reaches each thing
def wt(v): v = np.exp(np.array(v, float)); return v / v.sum()
R['trick'] = dict(big=[float(wt([5, 0, 0])[0]), float(wt([0, 5, 10])[1])], small=[float(wt([5, 0, 10])[0]), float(wt([0, 5, 0])[1])])
R['weights_by_heads'] = {h: sum(p.numel() for p in Attend(64, h).parameters()) for h in (1, 2, 4, 8)}
# numbers of the solved problems
Xp = np.array([[1., 0], [0, 1], [1, 1]]); Sp = Xp @ Xp.T / 2 ** .5; Ap = np.exp(Sp); Ap /= Ap.sum(1, keepdims=True); R['p1'] = dict(S=Sp.tolist(), A=Ap.tolist(), Y=(Ap @ Xp).tolist())
z = np.random.default_rng(1); x = z.normal(size=(3, 1)); r0 = np.ptp(x); worst = 0
for _ in range(2000):
    a = .1 + .7 * z.dirichlet(np.ones(3) * .2, 3); y = z.normal(size=(3, 1)); worst = max(worst, float(np.ptp(a @ y) / np.ptp(y)))
R['p4'] = dict(bound=.7, worst=worst, ten=.7 ** 10)
print({k: v for k, v in R.items() if k != 'by_distance'}); print([round(x, 2) for x in R['by_distance'][:12]]); json.dump(R, open(sys.argv[1], 'w'))
