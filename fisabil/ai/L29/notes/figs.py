"""figs.py: the figures of the notes of Lecture 29, drawn from the files written by sim/*.py.
   python figs.py RESULTS OUTDIR
Symbols are those of the notes: t (number of swaps done), L (layers of the transformer), n (attempts that vote), k (steps of a chain), eps (chance of an error in a step),
eps' (the same among the kept chains), P_t (share of right places after t swaps)."""
import json, sys, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
SIM, OUT = sys.argv[1], sys.argv[2]; B, O, G, P, GR = '#0b5fa5', '#c4470f', '#17845a', '#7b3fa0', '#7d8b93'; J = lambda n: json.load(open(f'{SIM}/{n}.json'))
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'legend.frameon': False, 'legend.fontsize': 9, 'lines.linewidth': 1.4, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
PT = dict(mfc='white', mew=1.2, ms=5); made = []
def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f); made.append(name)
def rule(e, k): lam = 1 - 1.25 * np.asarray(e, float); return e * (1 - lam ** (k - 1)) / (1 + 4 * lam ** k)
# ---- the game: share of right places after t swaps
t = np.arange(1, 25); f, a = plt.subplots(figsize=(5.0, 3.6)); a.plot(t, J('steps')['acc'], 'o-', c=G, **PT, label=r'writes its steps, $L=1$')
for L, c, m in ((1, '#f3b27a', 's'), (2, '#e88a3c', '^'), (3, O, 'v'), (4, '#8a2f08', 'D')): a.plot(t, J(f'direct_{L}')['acc'], m + '-', c=c, **{**PT, 'ms': 4}, label=rf'answers at once, $L={L}$')
r = 4; tt = np.linspace(r, 24, 200); a.plot(tt, .2 + .8 * .5 ** (tt - r), ls='--', c=GR, lw=1.1, label=r'follows 4 swaps, then none'); a.axhline(.2, ls=':', c=GR, lw=1.1); a.text(.6, .215, 'random guess, 1/5', fontsize=8.5, color=GR)
a.set(xlabel=r'number of swaps $t$', ylabel=r'share of right places $P_t$', xlim=(0, 25), ylim=(0, 1.06)); a.legend(loc='center right', bbox_to_anchor=(1, .6)); save(f, 'game')
# ---- votes
V = J('votes'); n = V['votes']; f, a = plt.subplots(figsize=(4.8, 3.5)); a.plot(n, V['theory'], c=B, label='exact chances, no network'); a.plot(n, V['steps'], 'o', c=B, **PT, label=r'writes, $\varepsilon=0.2$ (measured)'); a.plot(n, V['direct'], 's', c=O, **PT, label=r'answers at once, $L=1$ (measured)')
a.axhline(V['direct_best'], ls='--', c=O, lw=1, label='its most probable answer'); a.axhline(.2, ls=':', c=GR, lw=1.1); a.text(330, .215, 'random guess, 1/5', ha='right', fontsize=8.5, color=GR); a.set(xscale='log', xlabel=r'number of sampled answers in the vote $n$', ylabel='share of right answers', xlim=(.85, 400), ylim=(0, 1.06)); a.legend(loc='upper left'); save(f, 'votes')
# ---- one round: eps -> eps'
R = J('learn'); f, a = plt.subplots(figsize=(4.4, 4.2)); e = np.linspace(0, .22, 200); a.plot([0, .22], [0, .22], ls='--', c=GR, lw=1, label=r"nothing learned, $\varepsilon\prime=\varepsilon$")
for k, c, m in ((8, G, 'o'), (16, P, 's'), (32, O, '^')):
    a.plot(e, rule(e, k), c=c, label=rf'theory, $k={k}$'); q = [u for run in R[str(k)] for u in run]; a.plot([u['eps'] for u in q], [u['eps_kept'] for u in q], m, c=c, **PT)
a.set(xlabel=r'error in a step $\varepsilon$', ylabel=r"the same among the kept attempts $\varepsilon\prime$", xlim=(0, .22), ylim=(0, .22), aspect='equal', xticks=[0, .05, .1, .15, .2], yticks=[0, .05, .1, .15, .2]); a.legend(loc='upper left'); save(f, 'round')
# ---- the rounds
f, a = plt.subplots(figsize=(4.8, 3.5))
for k, c, m in ((8, G, 'o'), (16, P, 's'), (32, O, '^')):
    for j, run in enumerate(R[str(k)]): y = np.array([u['eps'] for u in run]); y[y < 2e-6] = np.nan; a.plot(range(len(y)), y, m + '-', c=c, **PT, lw=1.1, label=rf'$k={k}$' if j == 0 else None)
a.axhline(.2, ls=':', c=GR, lw=1.1); a.text(9.1, .27, "the teacher's error", ha='right', fontsize=8.5, color=GR); a.set(yscale='log', xlabel='round', ylabel=r'error in a step $\varepsilon$', xlim=(-.3, 9.3), ylim=(1e-6, .6)); a.legend(loc='lower left'); save(f, 'rounds')
print('figures:', *made)
