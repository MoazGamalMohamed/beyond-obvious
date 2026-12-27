"""figs.py: the figures of the notes of Lecture 21, drawn from the files written by checks.py, depth.py, neighbours.py, pronoun.py.
   python figs.py SIMDIR OUTDIR
Symbols are those of the notes: t, s, a_ts, p_t, d. Markers are measured; dotted lines guide the eye."""
import json, sys, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
SIM, OUT = sys.argv[1], sys.argv[2]; B, O, G = '#0b5fa5', '#c4470f', '#17845a'; J = lambda n: json.load(open(f'{SIM}/{n}.json')); C, D, N, P = J('checks'), J('depth'), J('neighbours'), J('pronoun')
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'legend.frameon': False, 'legend.fontsize': 9.5, 'lines.linewidth': 1.4, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
PT = dict(mfc='white', mew=1.2, ms=5); NO = matplotlib.ticker.NullLocator


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


# ---- averages of averages
f, a = plt.subplots(figsize=(4.8, 3.2)); l = np.arange(13); a.plot(l, D['pure'], 'o:', c=O, label=r'$\mathbf{x}_t\leftarrow\mathbf{y}_t$', **PT); a.plot(l, D['added'], 's:', c=B, label=r'$\mathbf{x}_t\leftarrow\mathbf{x}_t+\mathbf{y}_t$', **PT)
a.set(xlabel='looks, one after another', ylabel='mean cosine between two words', xlim=(-.4, 12.4), ylim=(-.05, 1.08)); a.legend(loc='center right'); save(f, 'melt')
# ---- the product of two places knows only their distance
f, a = plt.subplots(figsize=(4.8, 3.2)); k = np.arange(-40, 41); a.plot(k, [C['by_distance'][abs(i)] for i in k], '-', c=B); a.plot(k[::2], [C['by_distance'][abs(i)] for i in k[::2]], 'o', c=B, **{**PT, 'ms': 3.5}); a.set(xlabel=r'distance, $t-s$', ylabel=r'$\mathbf{p}_t\cdot\mathbf{p}_s\,/\,(d/2)$', xlim=(-40, 40), ylim=(0, 1.08)); save(f, 'dist')
# ---- two heads share the work
f, a = plt.subplots(figsize=(4.4, 4.2)); M = np.array(next(r for r in N if r['name'] == 'two' and r['seed'] == 0)['map']); n = M.shape[1]; i, j = np.mgrid[1:n + 1, 1:n + 1]
back = int(np.trace(M[1], -1) > np.trace(M[0], -1))
for h, c, m, t in ((back, O, 's', 'head that looks back'), (1 - back, B, 'o', 'head that looks ahead')): a.scatter(j, i, 190 * M[h], c=c, marker=m, lw=0, label=t, alpha=.85)
a.plot([.5, n + .5], [.5, n + .5], 'k--', lw=.8); a.set(xlabel=r'word that answers, $s$', ylabel=r'word that asks, $t$', xlim=(.5, n + .5), ylim=(n + .5, .5), xticks=range(1, n + 1), yticks=range(1, n + 1)); a.xaxis.set_minor_locator(NO()); a.yaxis.set_minor_locator(NO()); lg = a.legend(loc='upper right'); [setattr(q, '_sizes', [60]) for q in lg.legend_handles]; save(f, 'heads')
# ---- one look, two looks
f, a = plt.subplots(figsize=(4.8, 3.2)); T = np.arange(1, 31) * 50
for r in P:
    if r['steps'] != 1500: continue
    if r['layers'] == 2 and r['place']: a.plot(T, 100 * np.array(r['curve']), '-', c=B, lw=1.2, label='two looks' if r['seed'] == 0 else None)
    if r['layers'] == 1: a.plot(T, 100 * np.array(r['curve']), '-' if r['heads'] == 1 else '--', c=O, lw=1.2, label=f"one look, {r['heads']} head" + 's' * (r['heads'] > 1))
    if not r['place']: a.plot(T, 100 * np.array(r['curve']), ':', c=G, label='two looks, no places')
a.set(xlabel='lessons', ylabel='right answers (%)', xlim=(0, 1500), ylim=(30, 109)); a.legend(loc='center right', bbox_to_anchor=(1, .55)); save(f, 'learn')
# ---- how it found the owner of the pronoun
f, a = plt.subplots(figsize=(4.6, 4.2)); r = next(r for r in P if r['layers'] == 2 and r['seed'] == 0 and r['place']); W = ['did not fit', 'the bag', 'in', 'the car', 'because it', 'is big']; i, j = np.mgrid[0:6, 0:6]
for l, c, m, t in ((0, B, 'o', 'first look'), (1, O, 's', 'second look')): a.scatter(j, i, 330 * np.array(r['look']['big'][l]), c=c, marker=m, lw=0, alpha=.7, label=t)
a.set(xlabel='word that answers', ylabel='word that asks', xlim=(-.5, 5.5), ylim=(5.5, -.5), xticks=range(6), yticks=range(6)); a.set_xticklabels(W, rotation=35, ha='right'); a.set_yticklabels(W); a.xaxis.set_minor_locator(NO()); a.yaxis.set_minor_locator(NO()); lg = a.legend(loc='upper center', bbox_to_anchor=(.5, 1.13), ncol=2); [setattr(q, '_sizes', [60]) for q in lg.legend_handles]; save(f, 'pronoun')
