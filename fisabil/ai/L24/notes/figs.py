"""figs.py: the figures of the notes of Lecture 24, drawn from the files written by train.py, tables.py, bench.py, checks.py.
   python figs.py SIMDIR OUTDIR
Symbols are those of the notes: m (training step), k (letters of past seen by a counting table), L (surprise in bits per letter)."""
import json, math, sys, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
SIM, OUT = sys.argv[1], sys.argv[2]; B, O, G, P, GR = '#0b5fa5', '#c4470f', '#17845a', '#7b3fa0', '#7d8b93'; J = lambda n: json.load(open(f'{SIM}/{n}.json'))
Bg, Mi, Sm, Li, T, C = J('big'), J('mid'), J('small'), J('little'), J('tables'), J('checks')
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'legend.frameon': False, 'legend.fontsize': 9.5, 'lines.linewidth': 1.4, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
PT = dict(mfc='white', mew=1.2, ms=5)
def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)
col = lambda R, k: (np.array([u['step'] for u in R['log']]), np.array([u[k] for u in R['log']]))
# ---- the stairs: exam surprise of the big network against the counting tables with k letters of past
f, a = plt.subplots(figsize=(4.8, 3.4)); m, v = col(Bg, 'val'); a.plot(m[1:], v[1:], c=B, label=r'network, exam $\mathcal{L}$')
for t in T: a.axhline(t['bits'], ls=':', c=GR, lw=.9); a.text(17500, t['bits'], f"$k={t['k']}$", va='center', fontsize=8.5, color=GR) if t['k'] in (0, 1, 2, 3, 6) else None
for u in C['ladder']: j = list(m).index(u['step']); a.plot(m[j], v[j], 'o', c=O, **PT)
a.plot([], [], 'o', c=O, label='first step below table $k$', **PT); a.plot([], [], ':', c=GR, label='counting table, $k$ letters of past'); a.set_xscale('log'); a.set(xlabel=r'training step $m$', ylabel=r'exam surprise $\mathcal{L}$ (bits per letter)', xlim=(25, 16000), ylim=(1.9, 4.6)); a.legend(loc='center right', bbox_to_anchor=(1, .81), fontsize=8.5, labelspacing=.25); save(f, 'stairs')
# ---- word start against word inside, and the agreement test
f, a = plt.subplots(figsize=(4.8, 3.2)); m, s = col(Bg, 'start'); _, i = col(Bg, 'inside'); a.plot(m[1:], s[1:], c=O, label='first letter of a word'); a.plot(m[1:], i[1:], c=B, label='letters inside a word'); a.set_xscale('log'); a.set(xlabel=r'training step $m$', ylabel=r'exam surprise $\mathcal{L}$ (bits per letter)', xlim=(25, 16000)); a.legend(loc='upper right'); save(f, 'parts')
f, a = plt.subplots(figsize=(4.8, 3.0)); m, g = col(Bg, 'agree'); a.plot(m[1:], g[1:], 'o-', c=G, ms=3, mfc='white', mew=1); a.axhline(.5, ls=':', c=GR, lw=1); a.text(30, .52, 'always a space', fontsize=8.5, color=GR); a.set_xscale('log'); a.set(xlabel=r'training step $m$', ylabel=r'agreement right, $A$', xlim=(25, 16000), ylim=(.3, 1.02)); save(f, 'agree')
# ---- one million letters: lessons against exam; and the big training
f, a = plt.subplots(figsize=(4.8, 3.2)); m, tr = col(Li, 'train'); _, va = col(Li, 'val'); a.plot(m[1:], tr[1:], c=B, label=r'lessons, $10^6$ letters'); a.plot(m[1:], va[1:], c=O, label=r'exam, $10^6$ letters'); m2, tr2 = col(Bg, 'train'); _, va2 = col(Bg, 'val'); a.plot(m2[1:], tr2[1:], c=B, ls='--', lw=1, label=r'lessons, $2.2\times10^8$ letters'); a.plot(m2[1:], va2[1:], c=O, ls='--', lw=1, label=r'exam, $2.2\times10^8$ letters')
L_ = C['little']; a.plot(L_['best_step'], L_['best_val'], 'o', c=O, **PT); a.set(xlabel=r'training step $m$', ylabel=r'surprise $\mathcal{L}$ (bits per letter)', xlim=(0, 16000), ylim=(1.2, 4.2)); a.legend(loc='upper right', fontsize=8.5); save(f, 'memory')
# ---- three sizes, the same letters
f, a = plt.subplots(figsize=(4.8, 3.2))
for R, c, n in ((Sm, O, Sm['weights']), (Mi, P, Mi['weights']), (Bg, G, Bg['weights'])): m, v = col(R, 'val'); e = int(math.floor(math.log10(n))); a.plot(m[1:], v[1:], c=c, label=rf"$N={n / 10 ** e:.1f}\times10^{{{e}}}$")
a.set_xscale('log'); a.set(xlabel=r'training step $m$', ylabel=r'exam surprise $\mathcal{L}$ (bits per letter)', xlim=(25, 16000), ylim=(1.9, 4.6)); a.legend(loc='upper right'); save(f, 'sizes')
print('figures: stairs parts agree memory sizes')
