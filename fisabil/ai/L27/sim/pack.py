"""pack.py RESULTS_DIR SIM.json : gathers the numbers of Lecture 27 for the boards, the notes and the figures, and checks them.
Reads RESULTS_DIR/fit.json (fit.py: the isoFLOP curves, approach 2) and RESULTS_DIR/law.json (law.py: the operation count, the surface, approach 3, the abilities).
Checks (all must pass):
  sum      : a + b = 1 to rounding (forced by D_opt = C / 6 N_opt)
  vertex   : each stored vertex agrees with a parabola refitted here through the same points
  count    : backward = 2 x forward exactly, forward = 2 N_matrix + 4 L T d exactly, and C = (6N + 6LTd) per letter within 5 % of the full count
  lagrange : minimising L(N, C/6N) numerically at 40 budgets gives N_opt ~ C^a with a = beta / (alpha + beta) (the Lagrange result, checked without using it)
  agree    : approach 2 and approach 3 agree within 0.05, with and without the smallest budget"""
import json, math, sys, numpy as np
from scipy.optimize import minimize_scalar
R = sys.argv[1]; F = json.load(open(f'{R}/fit.json')); W = json.load(open(f'{R}/law.json')); S = dict(checks={})
B = {k: b for k, b in F['budgets'].items()}
S['budgets'] = {k: dict(C=b['C'], N=[p['N'] for p in b['points']], D=[p['D'] for p in b['points']], val=[p['val'] for p in b['points']],
                         logN_opt=b['logN_opt'], N_opt=b.get('N_opt'), D_opt=b.get('D_opt'), D_over_N=b.get('D_over_N'), L_opt=b['L_opt'], curvature=b['curvature'],
                         par=(np.polyfit(np.log10([p['N'] for p in b['points']]), [p['val'] for p in b['points']], 2).tolist() if len(b['points']) >= 3 else None)) for k, b in B.items()}
S['cut'] = F['cut']; S['fits'] = F['fits']; S['slope'] = W['slope']; S['law'] = {k: v for k, v in W['law'].items() if k != 'x'}; S['law_big'] = {k: v for k, v in W['law_big'].items() if k != 'x'}
S['count'] = W['count']; S['tests'] = W['tests']; S['copy_chance'] = W['copy_chance']
S['big'] = dict(llama3_C=3.8e25, llama3_N=405e9, llama3_D=15.6e12, llama3_a=0.53, kaplan_a=0.73, hoffmann_a=0.50, hoffmann_alpha=0.34, chinchilla_N=70e9, chinchilla_D=1.4e12)
S['big']['ratio'] = S['big']['llama3_C'] / 3e15
S['checks']['sum'] = abs(F['fits']['a'] + F['fits']['b'] - 1); assert S['checks']['sum'] < 1e-9
dv = []
for k, b in B.items():
    if b['logN_opt'] is None: continue
    a2, a1, a0 = np.polyfit(np.log10([p['N'] for p in b['points']]), [p['val'] for p in b['points']], 2); dv.append(abs(-a1 / (2 * a2) - b['logN_opt']))
S['checks']['vertex'] = max(dv); assert S['checks']['vertex'] < 1e-9
c = W['count']; S['checks']['count_back'] = max(abs(r['back_over_fwd'] - 2) for r in c); S['checks']['count_fwd'] = max(abs(r['forward'] - r['forward_rule']) for r in c)
S['checks']['count_C'] = max(abs(r['C_rule'] - r['total']) / r['total'] for r in c); assert S['checks']['count_back'] < 1e-9 and S['checks']['count_fwd'] == 0 and S['checks']['count_C'] < .05
def lag(L):
    E, A, Bb, al, be = L['E'], L['A'], L['B'], L['alpha'], L['beta']; Cs = np.logspace(14, 24, 40); lo = []
    for C in Cs:
        r = minimize_scalar(lambda x: A / (10 ** x) ** al + Bb / (C / (6 * 10 ** x)) ** be, bounds=(2, 14), method='bounded', options=dict(xatol=1e-10)); lo.append(r.x)
    return float(np.polyfit(np.log10(Cs), lo, 1)[0])
S['checks']['lagrange'] = abs(lag(W['law']) - W['law']['a']); S['checks']['lagrange_big'] = abs(lag(W['law_big']) - W['law_big']['a']); assert max(S['checks']['lagrange'], S['checks']['lagrange_big']) < 1e-4
S['checks']['agree_all'] = abs(F['fits']['a'] - W['law']['a']); S['checks']['agree_big'] = abs(W['slope']['local'][1]['a'] - W['law_big']['a']); assert max(S['checks']['agree_all'], S['checks']['agree_big']) < .05
# the abilities follow the loss more than the size: rank correlations (Spearman) over the finished trainings
from scipy.stats import spearmanr
done = [t for t in W['tests'] if t['done']]; sv = [-t['val'] for t in done]; sn = [t['N'] for t in done]
S['ranks'] = {f'{k}_{w}': float(spearmanr([t[k] for t in done], x)[0]) for k in ('agree', 'copy') for w, x in (('L', sv), ('N', sn))}
# limits and benchmarks: halving factor 2^(1/gamma); at the optimum the two shrinking terms stand in the ratio beta/alpha (the balance of the Lagrange condition); E lies under every measured test loss and under log2 38; Llama 3: 6 N D = its reported compute
for k in ('law', 'law_big'):
    L = W[k]; al, be = L['alpha'], L['beta']; g = al * be / (al + be); C = 1e15
    r = minimize_scalar(lambda x: L['A'] / (10 ** x) ** al + L['B'] / (C / (6 * 10 ** x)) ** be, bounds=(2, 14), method='bounded', options=dict(xatol=1e-12)); N = 10 ** r.x; D = C / (6 * N)
    S['checks'][f'halve_{k}'] = abs(2 ** (1 / g) - L['halve']) / L['halve']; S['checks'][f'balance_{k}'] = abs((L['A'] / N ** al) / (L['B'] / D ** be) - be / al)
    S['checks'][f'E_{k}'] = float(L['E_hi'] < min(t['val'] for t in done) < np.log2(38)) - 1
S['checks']['llama'] = abs(6 * S['big']['llama3_N'] * S['big']['llama3_D'] / S['big']['llama3_C'] - 1)
assert max(S['checks'][f'halve_{k}'] for k in ('law', 'law_big')) < 1e-2 and max(S['checks'][f'balance_{k}'] for k in ('law', 'law_big')) < 1e-4 and S['checks']['E_law'] == 0 and S['checks']['E_law_big'] == 0 and S['checks']['llama'] < .01
json.dump(S, open(sys.argv[2], 'w'), indent=1); print('checks:', {k: float('%.2g' % v) for k, v in S['checks'].items()})
