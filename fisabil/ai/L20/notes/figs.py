"""figs.py: the figures of the notes of Lecture 20, drawn from the files written by scale.py, pairs.py, look.py, many.py.
   python figs.py SIMDIR OUTDIR
Symbols are those of the notes: d, a_t, m, n, h_t, L. Markers are measured; dotted lines guide the eye."""
import json, sys, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
SIM, OUT = sys.argv[1], sys.argv[2]; B, O, G = '#0b5fa5', '#c4470f', '#17845a'; J = lambda n: json.load(open(f'{SIM}/{n}.json')); S, P, L, Z = J('scale'), J('pairs'), J('look'), J('many')
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'legend.frameon': False, 'legend.fontsize': 9.5, 'lines.linewidth': 1.4, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
PT = dict(mfc='white', mew=1.2, ms=5)


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


# ---- the search freezes when the arrows grow
f, a = plt.subplots(figsize=(4.8, 3.2)); d = S['d']; a.semilogx(d, [r['slope'] for r in S['raw']], 'o:', c=O, label=r'score $\mathbf{q}\cdot\mathbf{k}_t$', base=2, **PT); a.semilogx(d, [r['slope'] for r in S['div']], 's:', c=B, label=r'score $\mathbf{q}\cdot\mathbf{k}_t/\sqrt{d}$', base=2, **PT)
a.set(xlabel='length of the arrows, $d$', ylabel=r'$\sum_{t,u}\,|\partial a_t/\partial s_u|$', ylim=(0, 2)); a.legend(loc='lower left'); a.xaxis.set_minor_locator(matplotlib.ticker.NullLocator()); save(f, 'scale')
# ---- where it looks
M = next(r['map'] for r in P if r['kind'] == 'look'); A = np.array(M['a']); role = {'تسعة': 'units (9)', 'و': 'and', 'سبعون': 'tens (70)', '،': 'comma', 'خمسة': 'units (5)', 'ثلاثون': 'tens (30)', 'اثنا': 'units (2)', 'عشر': 'ten (10)', '.': 'end'}
f, a = plt.subplots(figsize=(4.8, 4.2)); im = a.imshow(A, cmap='Blues', vmin=0, vmax=1, aspect='auto'); a.set_xticks(range(A.shape[1])); a.set_xticklabels([str(v) if v < 10 else 'gap' for v in M['read']]); a.set_yticks(range(len(A))); a.set_yticklabels([role[w] for w in M['write']]); a.xaxis.set_minor_locator(matplotlib.ticker.NullLocator()); a.yaxis.set_minor_locator(matplotlib.ticker.NullLocator()); a.tick_params(length=0); a.set(xlabel='digit read', ylabel='word written'); f.colorbar(im, label=r'weight, $a_t$', pad=.02); save(f, 'map')
# ---- the bag and the paper
f, a = plt.subplots(figsize=(4.8, 3.2)); m = np.arange(1, 13)
for k, s, c, t in (('look', 's', B, 'may look back'), ('bag', 'o', O, 'one memory only')): v = np.array([[100 * r['right'][str(i)] for i in m] for r in P if r['kind'] == k]); a.plot(m, v.mean(0), s + ':', c=c, label=t, **PT); a.vlines(m, v.min(0), v.max(0), color=c, lw=1)
a.axvline(8.5, c='k', ls='--', lw=.9); a.set(xlabel='numbers on the page, $m$', ylabel='numbers written rightly (%)', xlim=(.5, 12.5), ylim=(0, 109)); a.legend(loc='lower left'); save(f, 'pairs')
# ---- the message has a short road
f, a = plt.subplots(figsize=(4.8, 3.2))
for k, s, c, t in (('chain', 'o', O, 'plain network'), ('back', 's', B, 'plain network that looks back')): v = np.array(L[k][::-1]); i = np.arange(len(v)); ok = v > 1e-24; a.semilogy(i[ok][::3], v[ok][::3], s + ':', c=c, label=t, **{**PT, 'ms': 4})
a.set(xlabel='steps back from the end of the text', ylabel=r'length of $\partial L/\partial\mathbf{h}_t$', xlim=(-1, 62), ylim=(1e-24, 1e5)); a.legend(loc='lower right', bbox_to_anchor=(1, .45)); save(f, 'back')
# ---- how much each can carry
f, a = plt.subplots(figsize=(4.8, 3.2)); R = np.array(Z['30']); a.semilogx(R[:, 0], 100 * (1 - R[:, 2]), 's:', c=B, label='attention', **PT); a.semilogx(R[:, 0], 100 * (1 - R[:, 1]), 'o:', c=O, label='Hopfield (one table)', **PT); a.axvline(Z['rule30'], c='k', ls='--', lw=.9); a.text(Z['rule30'] * .75, 60, r'$\ln 2/P$', ha='right')
a.set(xlabel='pictures kept, $n$', ylabel='found without error (%)', ylim=(0, 109)); a.legend(loc='center', bbox_to_anchor=(.5, .4)); save(f, 'many')
