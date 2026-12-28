"""figs.py: the figures of the notes of Lecture 30, drawn from the files written by sim/*.py.
   python figs.py RESULTS OUTDIR
Symbols are those of the notes: N (pages of the library), s_w (surprise of a word), x = sum of s_w - ln N, m (facts, or pages, in one vector), d (numbers of a vector),
m* = d/(2 ln N) (the rule), L (floors of the tower), k (how often a person was mentioned)."""
import json, sys, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
SIM, OUT = sys.argv[1], sys.argv[2]; B, O, G, P, GR = '#0b5fa5', '#c4470f', '#17845a', '#7b3fa0', '#7d8b93'; J = lambda n: json.load(open(f'{SIM}/{n}.json'))
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'legend.frameon': False, 'legend.fontsize': 9, 'lines.linewidth': 1.4, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
PT = dict(mfc='white', mew=1.2, ms=5); made = []
def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f); made.append(name)
# ---- the reader: share of right answers on pages of 8 people, while it learns
R = J('reader'); f, a = plt.subplots(figsize=(4.8, 3.5))
for L, c, m in (('2', G, 'o'), ('1', O, 's')): t, y = np.array(R[L]['log']).T; a.plot(t, y, m + '-', c=c, **{**PT, 'ms': 4}, lw=1.1, label=rf'$L={L}$ floor' + 's' * (L == '2'))
a.axhline(R['ceiling'], ls='--', c=GR, lw=1.1, label='the most common month of the page'); a.axhline(1 / 12, ls=':', c=GR, lw=1.3, label='luck, 1/12')
x = [0] + [i for i, _ in R['2']['rung']] + [t[-1]]   # the pages grow: n people at most, in the lessons of the machine with two floors
for i, n in enumerate((2, 4, 8)):
    if i: a.axvline(x[i], c=G, lw=.8, ls=':')
    a.text((x[i] + x[i + 1]) / 2, .15, rf'$n\leq {n}$', fontsize=9, color=G, ha='center')
a.set(xlabel='step of training', ylabel='share of right months, 8 people', xlim=(-60, t[-1] + 60), ylim=(0, 1.06)); a.legend(loc='center right'); save(f, 'reader')
# ---- the law of words
D = J('law'); f, a = plt.subplots(figsize=(4.8, 3.6)); x = np.linspace(-4, 8.5, 400); a.plot(x, np.exp(-np.exp(-x)), c='k', lw=1.2, label=r'theory, $e^{-e^{-x}}$')
for N, c, m in (('1000', G, 'o'), ('10000', P, 's'), ('100000', O, '^')):
    e = f'10^{{{len(N) - 1}}}'
    for kind, fill, t in (('lot', c, 'by lot'), ('real', 'white', 'real pages')): q = np.array([v for v in D[kind][N] if v and -4 < v[0] < 8.4]); a.plot(q[:, 0], q[:, 1], m, c=c, mfc=fill, mew=1.1, ms=5, label=rf'$N={e}$, {t}')
a.set(xlabel=r'$x=\sum_w s_w-\ln N$', ylabel='chance that the page is the only one $P$', xlim=(-4, 8.5), ylim=(-.02, 1.06)); a.legend(loc='lower right', fontsize=8.5); save(f, 'law')
# ---- real questions: the right page first of N
S, K = J('search'), J('ranks'); N = np.array(S['N'], float); f, a = plt.subplots(figsize=(4.8, 3.6))
for i, (k, c, m, t) in enumerate((('both', G, 'o', 'words and vectors'), ('words', B, 's', 'words'), ('arrows', P, '^', 'vectors, trained'), ('raw', GR, 'v', 'vectors of Lecture 17, not trained'))):
    y = np.array(S[k]['first'])
    if k != 'raw': y[-1] = K['first'][{'words': 0, 'arrows': 1, 'both': 2}[k]]
    a.plot(N, y, m + '-', c=c, **PT, lw=1.1, label=t)
a.set(xscale='log', xlabel='number of pages $N$', ylabel='share of questions with the right page first', xlim=(200, 3.4e5), ylim=(0, 1.02)); a.legend(loc='upper right', fontsize=8.5, bbox_to_anchor=(1, 1)); a.set_ylim(0, 1.25); a.set_yticks([0, .2, .4, .6, .8, 1]); save(f, 'search')
# ---- how much a vector carries
W = J('wall'); f, a = plt.subplots(figsize=(4.8, 3.6))
for n, c, m in (('100', G, 'o'), ('1000', B, 's'), ('10000', P, '^'), ('100000', O, 'D')):
    a.plot(W['m'], W['theory'][n], c=c, lw=1.2); a.plot(W['m'], W['runs'][n], m, c=c, **PT, label=rf'$N=10^{len(n) - 1}$'); a.plot([W['star'][n]] * 2, [0, .07], c=c, lw=2.2)
a.plot([], [], '|', c=GR, ms=9, mew=2.2, label=r'$m^*=d/(2\ln N)$'); a.set(xscale='log', xlabel='facts in one vector $m$', ylabel='share of questions with the right page first', xlim=(.93, 70), ylim=(0, 1.05)); a.set_xticks([1, 2, 4, 8, 16, 32, 64]); a.set_xticklabels(['1', '2', '4', '8', '16', '32', '64']); a.xaxis.set_minor_locator(matplotlib.ticker.NullLocator()); a.legend(loc='upper right'); save(f, 'wall')
# ---- longer pieces, one vector each
M = J('merge'); f, a = plt.subplots(figsize=(4.8, 3.5))
for k, c, m, t in (('both', G, 'o', 'words and vectors'), ('words', B, 's', 'words'), ('arrows', P, '^', 'one vector for the piece')): a.plot(M['m'], M[k], m + '-', c=c, **PT, lw=1.1, label=t)
a.set(xscale='log', xlabel='pages in one piece $m$', ylabel='share of questions with the right piece first', xlim=(.93, 70), ylim=(0, 1.02)); a.set_xticks([1, 2, 4, 8, 16, 32, 64]); a.set_xticklabels(['1', '2', '4', '8', '16', '32', '64']); a.xaxis.set_minor_locator(matplotlib.ticker.NullLocator()); a.legend(loc='upper right'); save(f, 'merge')
# ---- when to ask: what the library costs and what it gives
C = J('calls'); runs = C['seeds']; f, a = plt.subplots(figsize=(4.8, 3.6)); u = np.linspace(0, .12, 200)
q = np.mean([[r['never'], r['closed_by_count']['0'][0] / 6000] for r in runs], 0); a.plot(u, np.minimum(q[0] + (1 - q[0]) / q[1] * u, 1), ls='--', c=GR, lw=1.1, label='asks about the unknown people only')
th = np.mean([r['by_threshold'] for r in runs], 0); a.plot(th[:, 1], th[:, 2], 's-', c=O, **{**PT, 'ms': 4}, lw=1.1, label='asks when its confidence is below a limit')
a.plot([r['learned']['asks'] for r in runs], [r['learned']['right'] for r in runs], 'o', c=G, **{**PT, 'ms': 6}, label=f'decides by itself ({len(runs)} runs)'); a.plot(0, q[0], '*', c='k', ms=9, label='never asks')
a.set(xlabel='share of questions sent to the library', ylabel='share of right answers', xlim=(-.004, .12), ylim=(.9, 1.006)); a.legend(loc='lower right', fontsize=8.5); save(f, 'calls')
# ---- whom does it ask about?
f, a = plt.subplots(figsize=(4.8, 3.4)); ks = ['0', '1', '2', '3', '4-7', '8+']
for j, r in enumerate(runs): a.plot(range(6), [r['asks_by_count'][k][1] for k in ks], 'o', c=G, **PT, label='decides by itself' if j == 0 else None); a.plot(range(6), [r['kept_by_count'].get(k, 0) for k in ks], '_', c=O, ms=14, mew=1.6, label='requests kept in its text' if j == 0 else None)
a.set(xlabel='how often the first text mentioned the person $k$', ylabel='share of questions sent to the library', xlim=(-.5, 5.5), ylim=(-.03, 1.05)); a.set_xticks(range(6)); a.set_xticklabels(['0', '1', '2', '3', '4 to 7', '8 or more']); a.xaxis.set_minor_locator(matplotlib.ticker.NullLocator()); a.legend(loc='upper right'); save(f, 'asks')
print('figures:', *made)
