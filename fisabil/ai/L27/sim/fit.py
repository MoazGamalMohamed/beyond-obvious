"""fit.py RESULTS_DIR OUT.json : the isoFLOP analysis of Lecture 27 (approach 2 of Hoffmann et al. 2022).
For each budget C: the exam surprise at the end of each training against log10 N, a parabola through the points, its lowest point N_opt, and D_opt = C / (6 N_opt), the letters that the rule C = 6 N D leaves for it.
Then straight lines through log N_opt and log D_opt against log C: N_opt ~ C^a, D_opt ~ C^b; for C = 6 N D exactly, a + b = 1.
Errors of a and b: refit with each budget's parabola through its points left out one at a time (jackknife), so the spread says how much one training moves the answer."""
import glob, json, math, sys, numpy as np
R = {}; CUT = []
for f in glob.glob(f'{sys.argv[1]}/**/c*_L*d*.json', recursive=True):
    r = json.load(open(f)); c = f.split('/')[-1].split('_')[0][1:]; D = r['steps'] * r['batch'] * r['T']
    if r['log'][-1]['step'] < r['steps']: CUT.append(f.split('/')[-1]); continue      # stopped by the 6-hour limit of the computer before its last step: its learning rate never reached the end of its schedule
    R.setdefault(c, []).append(dict(N=r['weights'], D=D, L=r['L'], d=r['d'], val=r['log'][-1]['val'], best=min(u['val'] for u in r['log']), C=6 * r['weights'] * D + 6 * r['L'] * r['T'] * r['d'] * D))
def vertex(P):
    x = np.log10([p['N'] for p in P]); y = np.array([p['val'] for p in P]); a, b, c = np.polyfit(x, y, 2)
    return (-b / (2 * a), c - b * b / (4 * a), a) if a > 0 else (None, None, a)
O = dict(budgets={}, fits={})
for c, P in sorted(R.items(), key=lambda t: float(t[0])):
    P.sort(key=lambda p: p['N']); C = float(c); v, Lmin, curv = vertex(P) if len(P) >= 3 else (None, None, None)
    jack = [vertex(P[:i] + P[i + 1:])[0] for i in range(len(P))] if len(P) >= 4 else []
    O['budgets'][c] = dict(C=C, points=P, logN_opt=v, L_opt=Lmin, curvature=curv, jack=[j for j in jack if j is not None])
    if v is not None: O['budgets'][c]['N_opt'] = 10 ** v; O['budgets'][c]['D_opt'] = C / (6 * 10 ** v); O['budgets'][c]['D_over_N'] = C / (6 * 10 ** (2 * v))
B = [b for b in O['budgets'].values() if b['logN_opt'] is not None]
if len(B) >= 2:
    lc = np.log10([b['C'] for b in B]); ln = np.array([b['logN_opt'] for b in B]); a, a0 = np.polyfit(lc, ln, 1); ld = np.log10([b['D_opt'] for b in B]); bb, b0 = np.polyfit(lc, ld, 1)
    lL = np.log10([b['L_opt'] for b in B]); g, g0 = np.polyfit(lc, lL, 1)
    O['fits'] = dict(a=a, a0=a0, b=bb, b0=b0, sum=a + bb, loss_slope=g, loss0=g0)
print(json.dumps({c: dict(N_opt=b.get('N_opt'), L=b['L_opt'], n=len(b['points']), DN=b.get('D_over_N')) for c, b in O['budgets'].items()}, indent=1)); print(O['fits'])
O['cut'] = CUT; print('cut, not used:', CUT)
json.dump(O, open(sys.argv[2], 'w'), indent=1)
