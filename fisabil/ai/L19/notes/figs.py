"""figs.py: the figures of the notes of Lecture 19, drawn from the files written by count.py, cut.py and probe.py.
   python figs.py SIMDIR OUTDIR
Symbols are those of the notes: k (length of the past), s with a bar (mean surprise in bits). Markers are measured; dotted lines guide the eye."""
import json, sys, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
SIM, OUT = sys.argv[1], sys.argv[2]; B, O, G = '#0b5fa5', '#c4470f', '#17845a'; J = lambda n: json.load(open(f'{SIM}/{n}.json')); C, U, P = J('count')['sizes'], J('cut'), J('probe')
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'legend.frameon': False, 'legend.fontsize': 9.5, 'lines.linewidth': 1.4, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
PT = dict(mfc='white', mew=1.2, ms=5)


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


# ---- a longer past: better, then worse
f, a = plt.subplots(figsize=(4.8, 3.4)); R, S = C['100000000'], C['1000000']; k = [r['k'] for r in R]
a.plot(k, [r['bits'] for r in S], '^:', c=G, label='table, new text, $10^6$ counted', **PT); a.plot(k, [r['bits'] for r in R], 'o:', c=B, label='table, new text, $10^8$ counted', **PT); a.plot(k, [r['own'] for r in R], 's:', c=O, label='table, its own text', **PT)
a.plot([16], [P['window']['bits']], '*', c='k', mfc='white', ms=11, label='window network'); a.plot([18], [P['door']['bits']], '*', c='k', ms=11, label='door network')
a.axhline(np.log2(38), c='k', ls='--', lw=.9); a.text(18.6, np.log2(38) + .08, r'$\log_2 38$', ha='right')
a.set(xlabel='length of the past, $k$', ylabel=r'mean surprise, $\bar s$ (bits per sign)', xlim=(-.7, 19), ylim=(0, 5.8)); a.set_xticks([0, 2, 4, 6, 8, 10, 16, 18]); a.set_xticklabels(['0', '2', '4', '6', '8', '10', '16', 'all']); a.xaxis.set_minor_locator(matplotlib.ticker.NullLocator()); a.legend(loc='upper center', bbox_to_anchor=(.62, .93), fontsize=8.5); save(f, 'turn')
# ---- the network learns
f, a = plt.subplots(figsize=(4.8, 3.2))
for n, m, c, t in (('window', 'o', B, 'window network'), ('door', 's', O, 'door network')): L = np.array(P[n]['log'][1:]); a.semilogx(L[:, 0], L[:, 1], m + ':', c=c, label=t, **PT)
b = min(r['bits'] for r in R); a.axhline(b, c='k', ls='--', lw=.9, label='best table ($k=6$)'); a.set(xlabel='signs read in learning', ylabel=r'mean surprise, $\bar s$ (bits per sign)'); a.legend(); save(f, 'learn')
# ---- surprise inside a word
f, a = plt.subplots(figsize=(4.8, 3.2)); v = U['place'][:7]; a.plot(range(1, 8), v, 'o:', c=B, **PT); a.set(xlabel='place of the letter in the word', ylabel='mean surprise (bits)', xlim=(.5, 7.5), ylim=(0, 4.2)); a.set_xticks(range(1, 8)); a.xaxis.set_minor_locator(matplotlib.ticker.NullLocator()); save(f, 'place')
