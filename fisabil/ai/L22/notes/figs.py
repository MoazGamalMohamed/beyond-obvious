"""figs.py: the figures of the notes of Lecture 22, drawn from the files written by facts.py, tower.py, repeat.py.
   python figs.py SIMDIR OUTDIR
Symbols are those of the notes: x, f, LN, L, l, m. Markers are measured; dotted lines guide the eye."""
import json, sys, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
SIM, OUT = sys.argv[1], sys.argv[2]; B, O, G = '#0b5fa5', '#c4470f', '#17845a'; J = lambda n: json.load(open(f'{SIM}/{n}.json')); T, F, R = J('tower'), J('facts'), J('repeat')
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'legend.frameon': False, 'legend.fontsize': 9.5, 'lines.linewidth': 1.4, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
PT = dict(mfc='white', mew=1.2, ms=5); NO = matplotlib.ticker.NullLocator


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)
KIND = (('plain', O, '^', r'$\mathbf{x}\leftarrow f(\mathbf{x})$'), ('add', G, 's', r'$\mathbf{x}\leftarrow\mathbf{x}+f(\mathbf{x})$'), ('block', B, 'o', r'$\mathbf{x}\leftarrow\mathbf{x}+f(\mathrm{LN}(\mathbf{x}))$'))
# ---- facts that are kept, against the number of cells
f, a = plt.subplots(figsize=(4.8, 3.2)); ms = [0, 16, 32, 64, 128, 256, 512]; y = [100 * np.mean([r[2] for r in F if r[0] == m]) for m in ms]; a.plot(range(7), y, 'o:', c=B, **PT); a.set(xlabel=r'cells in the feed-forward part, $m$', ylabel='facts answered rightly (%)', xticks=range(7), xticklabels=ms, ylim=(68, 102)); a.xaxis.set_minor_locator(NO()); save(f, 'facts')
# ---- right answers against the number of floors
f, a = plt.subplots(figsize=(4.8, 3.2)); LS = [1, 2, 4, 8, 16, 32]
for k, c, m, t in KIND: a.plot(LS, [100 * np.mean([r[3] for r in T['learn'] if r[0] == k and r[1] == L]) for L in LS], m + ':', c=c, label=t, **PT)
a.set_xscale('log', base=2); a.set(xlabel=r'layers, $L$', ylabel='right answers (%)', xticks=LS, xticklabels=LS, ylim=(-3, 107)); a.xaxis.set_minor_locator(NO()); a.legend(loc='center left', bbox_to_anchor=(.22, .55)); save(f, 'tower')
# ---- size of the arrow, floor by floor, before learning
f, a = plt.subplots(figsize=(4.8, 3.2)); l = np.arange(49); u = T['start']
for k, c, m, t in KIND: a.plot(l[::4], u[k]['up'][::4], m, c=c, label=t, **PT)
c2 = (u['block']['up'][48] ** 2 - 1) / 48; a.plot(l, np.sqrt(1 + c2 * l), 'k--', lw=1, label=r'$\sqrt{1+c^2l}$'); a.set_yscale('log'); a.set(xlabel=r'layer, $l$', ylabel=r'size of the numbers in $\mathbf{x}_l$', xlim=(-1, 49), ylim=(.007, 60)); a.legend(loc='lower center', ncol=2, fontsize=9); save(f, 'size')
# ---- the message of the error, from the top down
f, a = plt.subplots(figsize=(4.8, 3.2))
for k, c, m, t in KIND: v = np.array(u[k]['down']); a.plot(l[v > 0][::-1][::3], v[v > 0][::-1][::3], m, c=c, label=t, **PT)
a.set_yscale('log'); a.set(xlabel=r'layer, $l$', ylabel=r'size of $\partial\mathcal{L}/\partial\mathbf{x}_l$', xlim=(-1, 49), ylim=(1e-30, 1e8)); a.legend(loc='lower left', bbox_to_anchor=(0, .1)); save(f, 'message')
# ---- a name met once
f, a = plt.subplots(figsize=(4.8, 3.2))
for r in R:
    x = .25 * (np.arange(len(r['curve'])) + 1); c = np.array(r['curve']) * 100; s0 = r['seed'] == 0
    if r['blocks'] == 2: a.plot(x, c[:, 0], '--', c=G, lw=1, label='two layers, known symbol' if s0 else None); a.plot(x, c[:, 1], '-', c=B, label='two layers, new symbol' if s0 else None)
    else: a.plot(x, c[:, 1], '-', c=O, label='one layer, new symbol' if s0 else None)
a.axhline(100 * R[0]['guess'], ls=':', c='k', lw=1, label='choosing by lot'); a.set(xlabel='training step (thousands)', ylabel='right answers (%)', xlim=(0, 10), ylim=(0, 105)); a.legend(loc='center right', bbox_to_anchor=(1, .42)); save(f, 'repeat')
