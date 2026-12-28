"""law.py FIT.json RESULTS_DIR OUT.json [nboot] : the second, independent analysis of Lecture 27, and the checks.
1. count : the operations of one training step counted by torch itself (FlopCounterMode counts every matrix product, 2 m n k), against C = (6 N + 6 L T d) per letter.
2. law   : approach 3 of Hoffmann et al. (2022): one surface L(N, D) = E + A / N^alpha + B / D^beta through ALL finished trainings at once,
           fitted on log L with the Huber loss (delta = 1e-3) from a grid of starting points; errors by the bootstrap (the trainings drawn again with replacement, nboot times: 1000 unless given; run_all.py uses 200).
           Its compute-optimal exponent a = beta / (alpha + beta) must agree with the parabola method of fit.py (approach 2) if both are right.
3. slope : the exponent a of fit.py with its error from the jackknife errors of the three vertices (weighted straight line), and the local slopes between neighbouring budgets.
   law_big: the same surface without the smallest budget (10^14).
4. tests : the abilities of every finished training (agreement of ة, copying a random string) against its test loss."""
import glob, json, math, sys, numpy as np, torch
from scipy.optimize import minimize
from gpt import GPT
FIT = json.load(open(sys.argv[1])); O = {}
# 1. counting the operations
from torch.utils.flop_counter import FlopCounterMode
rows = []
for L, d, h in [(2, 64, 2), (4, 128, 4), (6, 256, 8), (8, 512, 16)]:
    T, B = 128, 4; f = GPT(38, T, d, h, L); N = sum(p.numel() for p in f.parameters()); x = torch.randint(0, 38, (B, T + 1))
    with FlopCounterMode(display=False) as fw: S = f(x[:, :-1])
    with FlopCounterMode(display=False) as bw:
        loss = torch.nn.functional.cross_entropy(f(x[:, :-1]).flatten(0, 1), x[:, 1:].flatten()); loss.backward()
    fwd = fw.get_total_flops() / (B * T); tot = bw.get_total_flops() / (B * T)
    Nm = sum(p.numel() for n, p in f.named_parameters() if p.dim() == 2 and not n.startswith('positions'))      # weights that enter a matrix product: all but the matrix of positions, the normalizations and the biases
    rows.append(dict(L=L, d=d, N=N, N_matrix=Nm, forward=fwd, total=tot, back_over_fwd=(tot - fwd) / fwd, forward_rule=2 * Nm + 4 * L * T * d, total_rule=6 * Nm + 12 * L * T * d, C_rule=6 * N + 6 * L * T * d))
O['count'] = rows
# 2. the surface L(N, D)
P = [(p['N'], p['D'], p['val']) for b in FIT['budgets'].values() for p in b['points']]; P = np.array(P)
def fit(P, starts=None):
    N, D, L = P.T; lN, lD, lL = np.log(N), np.log(D), np.log(L)
    def obj(t):
        e, a, b, al, be = t; r = np.logaddexp(np.logaddexp(a - al * lN, b - be * lD), e) - lL; u = np.abs(r); return np.where(u < 1e-3, .5 * r * r, 1e-3 * (u - .5e-3)).sum()
    best = None
    grid = starts or [[e0, a0, b0, al, be] for e0 in (-1., 0., .5) for a0 in (0., 5., 10.) for b0 in (0., 5., 10.) for al in (0., .5, 1.) for be in (0., .5, 1.)]
    for t0 in grid:
        r = minimize(obj, t0, method='L-BFGS-B')
        if best is None or r.fun < best.fun: best = r
    e, a, b, al, be = best.x; return dict(E=math.exp(e), A=math.exp(a), B=math.exp(b), alpha=al, beta=be, a=be / (al + be), x=best.x.tolist())
law = fit(P); pred = law['E'] + law['A'] / P[:, 0] ** law['alpha'] + law['B'] / P[:, 1] ** law['beta']
law['max_rel_err'] = float(np.max(np.abs(pred - P[:, 2]) / P[:, 2])); law['rms'] = float(np.sqrt(np.mean((pred - P[:, 2]) ** 2))); law['n'] = len(P)
g = np.random.default_rng(0); S0 = [law['x']] + [[e0, a0, b0, al, be] for e0 in (-1., .5) for a0 in (0., 5.) for b0 in (5., 10.) for al in (.2,) for be in (.5,)]      # each redraw starts from the full fit and 8 grid points
BS = [fit(P[g.integers(0, len(P), len(P))], S0) for _ in range(int(sys.argv[4]) if len(sys.argv) > 4 else 1000)]
for k in ('E', 'alpha', 'beta', 'a'):
    v = np.array([b[k] for b in BS]); law[k + '_lo'], law[k + '_hi'] = float(np.percentile(v, 16)), float(np.percentile(v, 84)); law[k + '_sd'] = float(v.std())
law['gamma'] = law['alpha'] * law['beta'] / (law['alpha'] + law['beta'])      # reducible loss at the optimum falls as C^-gamma
law['halve'] = 2 ** (1 / law['gamma'])                                         # compute factor that halves the reducible loss
O['law'] = law
# the same surface without the smallest budget, whose short trainings (warm-up of 300 steps in runs of 529 to 4623 steps for the larger shapes) sit far from the vertex of the isoFLOP curve
Pb = np.array([(p['N'], p['D'], p['val']) for k, b in FIT['budgets'].items() if float(k) > 1e14 for p in b['points']]); lb = fit(Pb); lb['n'] = len(Pb)
BSb = [fit(Pb[g.integers(0, len(Pb), len(Pb))], [lb['x']] + S0[1:]) for _ in range(len(BS))]
for k in ('E', 'alpha', 'beta', 'a'):
    v = np.array([b[k] for b in BSb]); lb[k + '_lo'], lb[k + '_hi'] = float(np.percentile(v, 16)), float(np.percentile(v, 84))
lb['gamma'] = lb['alpha'] * lb['beta'] / (lb['alpha'] + lb['beta']); lb['halve'] = 2 ** (1 / lb['gamma']); O['law_big'] = lb
# 3. the exponent with errors
Bd = [FIT['budgets'][k] for k in ('1e14', '3e14', '1e15')]; lc = np.log10([b['C'] for b in Bd]); v = np.array([b['logN_opt'] for b in Bd])
se = lambda j: math.sqrt((len(j) - 1) / len(j) * sum((x - np.mean(j)) ** 2 for x in j))
s = np.array([se(b['jack']) for b in Bd]); w = 1 / s ** 2; X = np.vstack([lc, np.ones(3)]).T; Cov = np.linalg.inv(X.T @ (w[:, None] * X)); aw = Cov @ X.T @ (w * v)
O['slope'] = dict(a=FIT['fits']['a'], b=FIT['fits']['b'], a_weighted=float(aw[0]), a_err=float(math.sqrt(Cov[0, 0])), vertex_se=s.tolist(),
                  local=[dict(C=[Bd[i]['C'], Bd[i + 1]['C']], a=float((v[i + 1] - v[i]) / (lc[i + 1] - lc[i])), err=float(math.hypot(s[i], s[i + 1]) / (lc[i + 1] - lc[i]))) for i in range(2)],
                  flat=[dict(C=b['C'], curvature=b['curvature'], cost_x2=b['curvature'] * math.log10(2) ** 2) for b in Bd])
# 4. abilities against the test loss
T = []
for f in glob.glob(f'{sys.argv[2]}/**/c*_L*d*.json', recursive=True):
    r = json.load(open(f)); l = r['log'][-1]; T.append(dict(name=f.split('/')[-1][:-5], N=r['weights'], val=l['val'], agree=l['agree'], copy=l['copy'], done=l['step'] == r['steps']))
T.sort(key=lambda t: -t['val']); O['tests'] = T; O['copy_chance'] = 1 / 36
json.dump(O, open(sys.argv[3], 'w'), indent=1)
print(json.dumps(O['count'], indent=0)); print({k: (round(v, 4) if isinstance(v, float) else v) for k, v in law.items()}); print(json.dumps(O['slope'], indent=0))
