"""figs.py: the figures of the notes of Lecture 23, drawn from the files written by cheat.py, look.py, pieces.py.
   python figs.py SIMDIR OUTDIR
Symbols are those of the notes: i, l, L, V."""
import json, math, sys, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
SIM, OUT = sys.argv[1], sys.argv[2]; B, O, G = '#0b5fa5', '#c4470f', '#17845a'; J = lambda n: json.load(open(f'{SIM}/{n}.json')); C, K, P = J('cheat'), J('look'), J('pieces')
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'legend.frameon': False, 'legend.fontsize': 9.5, 'lines.linewidth': 1.4, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
PT = dict(mfc='white', mew=1.2, ms=5); NO = matplotlib.ticker.NullLocator


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


# ---- how the surprise falls with the lessons
f, a = plt.subplots(figsize=(4.8, 3.2)); run = {(r['cover'], r['every']): r for r in C['runs']}
for k, c, t in (((False, True), O, 'no mask'), ((True, False), G, 'mask, only the last place asked'), ((True, True), B, 'mask, every place asked')): y = run[k]['curve']; a.plot(np.arange(len(y)) * .05, y, c=c, label=t)
a.axhline(math.log2(C['V']), ls=':', c='k', lw=1, label=r'$\log_2V$'); a.set(xlabel='thousands of lessons', ylabel='surprise on the lessons (bits)', xlim=(0, C['steps'] / 1000), ylim=(0, 5.6)); a.legend(loc='center right', bbox_to_anchor=(1, .3)); save(f, 'learn')
# ---- one letter is changed
f, a = plt.subplots(figsize=(4.8, 3.2)); y = np.array(K['cause']['cover']); i = np.arange(1, len(y) + 1); p = K['cause']['place']; a.plot(i[:p], y[:p], 'o', c=O, label='before the changed letter: 0', **PT); a.plot(i[p:], y[p:], 'o', c=B, label='from the changed letter on', **PT); a.axvline(p + 1, ls=':', c='k', lw=1); a.set(xlabel=r'place, $i$', ylabel='largest change of a score', xlim=(0, len(y) + 1)); a.legend(loc='upper left'); save(f, 'cause')
# ---- pieces per word
f, a = plt.subplots(figsize=(4.8, 3.2)); x = np.array(P['curve']); a.plot(x[1:, 0] - x[0, 0], x[1:, 1], 'o:', c=B, **PT); a.axhline(x[0, 1], ls=':', c=O, lw=1); a.text(12, x[0, 1] - .25, 'letters', color=O); a.set_xscale('log'); a.set(xlabel='number of glued pairs', ylabel='pieces per word', ylim=(1, 5.3)); save(f, 'pieces')
# ---- leaving the tower early
f, a = plt.subplots(figsize=(4.8, 3.2)); y = K['floors']; a.plot(range(len(y)), y, 'o:', c=B, **PT); a.axhline(math.log2(C['V']), ls='--', c='k', lw=1); a.set(xlabel=r'floor, $l$', ylabel='surprise when leaving here (bits)', xticks=range(len(y)), ylim=(0, max(max(y) * 1.1, 5.8))); a.xaxis.set_minor_locator(NO()); save(f, 'floors')
