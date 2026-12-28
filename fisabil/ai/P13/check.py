"""check.py OUT.json : every number of problem video 13 (Lectures 27 and 28), made by programs that do not use the formula of the solution.
Needs NumPy, SciPy and PyTorch; about ten seconds."""
import json, math, sys
import numpy as np, torch
from scipy.optimize import minimize_scalar
rng = np.random.default_rng(13); torch.manual_seed(13); R = {}
# 1  the isoFLOP curve from three points: least squares through the three (log10 N, loss) points, then the lowest point found by a fine scan
x, y = np.array([6., 6.5, 7.]), np.array([2.34, 2.20, 2.26]); C = 1e15
c2, c1, c0 = np.polyfit(x, y, 2); X = np.linspace(5.5, 7.5, 2_000_001); Y = np.polyval([c2, c1, c0], X); i = int(Y.argmin())
N_opt = 10 ** X[i]; D_opt = C / (6 * N_opt)
R['valley'] = dict(kappa=c2, x_opt=X[i], N_opt=N_opt, L_min=Y[i], D_opt=D_opt, D_per_N=D_opt / N_opt,
                   half_loss=float(np.polyval([c2, c1, c0], X[i] - math.log10(2)) - Y[i]), fit_residual=float(abs(np.polyval([c2, c1, c0], x) - y).max()))
# 2  the compute-optimal split: the test loss of Besiroglu et al. 2024 (Table 1), minimised numerically over N for each budget, D = C / (6 N)
E, A, B, al, be = 1.8172, 482.01, 2085.43, 0.3478, 0.3658
def best(C):
    f = lambda u: E + A / (10 ** u) ** al + B / (C / (6 * 10 ** u)) ** be
    u = minimize_scalar(f, bounds=(3, 16), method='bounded', options=dict(xatol=1e-10)).x; N = 10 ** u; D = C / (6 * N)
    return dict(N=N, D=D, model=A / N ** al, data=B / D ** be, L=f(u))
Cs = [1e18, 1e20, 1e22, 5.76e23, 1e25]; V = {f'{c:.3g}': best(c) for c in Cs}
for v in V.values(): v['ratio'] = v['model'] / v['data']
slope = np.polyfit(np.log10(Cs), np.log10([V[f'{c:.3g}']['N'] for c in Cs]), 1)[0]
ch = V['5.76e+23']; R['vessels'] = dict(params=dict(E=E, A=A, B=B, alpha=al, beta=be), by_C=V, a_slope=slope,
                     chin=dict(N=ch['N'], D=ch['D'], D_per_N=ch['D'] / ch['N'], ratio=ch['ratio']))
# 3  emergent abilities and the exact match metric: answers of k = 10 letters, each letter right with probability p, drawn one by one; the share of answers right in full
k, n = 10, 400_000; U = torch.rand(n, k, dtype=torch.float64)
R['jump'] = {str(p): dict(full=float((U < p).all(1).double().mean()), letters=float((U < p).double().mean())) for p in (0.7, 0.8, 0.9, 0.95)}
R['jump_half'] = float(U.max(1).values.median())                                              # all ten right when the largest of the ten draws is below p
R['jump_at_0.933'] = float((U < 0.933).all(1).double().mean())
# 4  a proper scoring rule: the outcome drawn a million times with p = 0.7; the mean surprise (ln) of each forecast q, and the q that makes it least
p = 0.7; hit = rng.random(1_000_000) < p
S = lambda q: float(np.where(hit, -np.log(q), -np.log(1 - q)).mean())
Q = np.round(np.arange(0.01, 1.0, 0.01), 2); SQ = [S(q) for q in Q]
R['honest'] = dict(S={str(q): S(q) for q in (0.5, 0.7, 0.9)}, q_best=float(Q[int(np.argmin(SQ))]), share=float(hit.mean()))
R['honest']['extra'] = {q: R['honest']['S'][q] - R['honest']['S']['0.7'] for q in ('0.5', '0.9')}
# 5  the Good-Turing estimate of the missing mass: twenty sentences; take each sentence out in turn and ask whether its person is still in the other nineteen
text = ['A'] * 6 + ['B'] * 4 + ['C'] * 2 + ['D'] * 2 + list('EFGHIJ'); rng.shuffle(text)
new = sum(text[j] not in (text[:j] + text[j + 1:]) for j in range(len(text)))
R['gt'] = dict(N=len(text), people=len(set(text)), left_out_new=int(new), share=new / len(text), err=new / len(text) * 11 / 12)
# the theorem in the world of the lecture: 4000 people, lambda_i ~ i^-1.1, 12000 sentences, 300 new draws: mean of N1/N and of the true missing mass
lam = np.arange(1, 4001) ** -1.1; lam /= lam.sum(); n1, m0 = [], []
for _ in range(300):
    c = rng.multinomial(12000, lam); n1.append((c == 1).sum() / 12000); m0.append(lam[c == 0].sum())
R['gt_world'] = dict(N1_over_N=float(np.mean(n1)), m0=float(np.mean(m0)), sd=float(np.std(m0)))
# 6  reward and KL divergence, three answers: climb J = E_pi[r] - beta KL(pi || pi_ref) on the scores, by gradient ascent, from a far start; no formula
pref, r = torch.tensor([0.5, 0.3, 0.2], dtype=torch.float64), torch.tensor([0., 1., 2.], dtype=torch.float64)
J = lambda P, b: float((P * r).sum() - b * (P * (P / pref).log()).sum())
def climb(b, steps=20000):
    z = torch.tensor([3., 0., -3.], dtype=torch.float64, requires_grad=True); opt = torch.optim.Adam([z], lr=0.03)
    sch = torch.optim.lr_scheduler.ExponentialLR(opt, 0.9997)
    for _ in range(steps):
        P = torch.softmax(z, 0); loss = -((P * r).sum() - b * (P * (P / pref).log()).sum()); opt.zero_grad(); loss.backward(); opt.step(); sch.step()
    return torch.softmax(z, 0).detach()
P1 = climb(1.0); R['boltz'] = dict(pi=P1.tolist(), J=J(P1, 1.0), J_pref=J(pref, 1.0), J_best=float(r[2] - math.log(1 / 0.2)),
                                    lnZ=float(torch.log((pref * r.exp()).sum())), pi_formula=(pref * r.exp() / (pref * r.exp()).sum()).tolist())
R['boltz']['gap'] = float((P1 - torch.tensor(R['boltz']['pi_formula'], dtype=torch.float64)).abs().max())
R['boltz']['limits'] = {str(b): climb(b).tolist() for b in (100.0, 0.02)}
json.dump(R, open(sys.argv[1] if len(sys.argv) > 1 else 'check.json', 'w'), indent=1, default=float)
print(json.dumps(R, indent=0, default=float)[:3500])
