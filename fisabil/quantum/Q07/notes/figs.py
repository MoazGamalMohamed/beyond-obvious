"""figs.py: the data figures of the notes of Lecture 7, drawn from the files that sim/cards.py and sim/spins.py write.
   python figs.py cards.json spins.json OUTDIR
Symbols are those of the notes: S, E, theta, V. The points of the laboratories are the published numbers (Hensen 2015, Storz 2023, Weihs 1998, Tittel 1998)."""
import json, sys
from math import comb
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
C, P, OUT = *(json.load(open(f)) for f in sys.argv[1:3]), sys.argv[3]; B, O, V, W, K = '#0b5fa5', '#c4470f', '#17845a', '#6b3fa0', '#222222'
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True,
                     'ytick.right': True, 'xtick.minor.visible': True, 'ytick.minor.visible': True, 'xtick.major.size': 5, 'ytick.major.size': 5, 'xtick.minor.size': 2.5, 'ytick.minor.size': 2.5, 'legend.frameon': False, 'legend.fontsize': 9.5,
                     'legend.handlelength': 1.8, 'lines.linewidth': 1.5, 'lines.markersize': 4.6, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


def letter(x, t, X=.018, Y=.955): x.text(X, Y, f'({t})', transform=x.transAxes, va='top', ha='left', fontsize=11.5, color=K)


Q = 8 ** .5                                                                       # 2 sqrt 2
# 1. the cards: a blind search, and the Delft experiment repeated with the best cards
f, (a, c) = plt.subplots(2, 1, figsize=(4.7, 6.4)); f.subplots_adjust(hspace=.32); R = C['search']; n = np.arange(len(R['paths'][0])) * R['every']
for i, p in enumerate(R['paths']): a.plot(n, p, '-', c=B, lw=.7, alpha=.5, label='40 of 1000 searches' if i == 0 else None)
a.axhline(2, c=O, ls='--', lw=1.4, label='$S=2$'); a.axhline(Q, c=V, ls=':', lw=1.6, label=r'$S=2\sqrt{2}$'); a.set(xlim=(0, 1500), ylim=(-.6, 3.4), xlabel='number of random changes', ylabel='$S$'); a.legend(loc='lower right'); letter(a, 'a')
h = np.array(C['hist']['count']) / sum(C['hist']['count']); k = np.arange(C['hist']['from'], C['hist']['from'] + len(h)); won = C['won']; N = C['trials']; q = [comb(N, int(v)) * .75 ** int(v) * .25 ** (N - int(v)) for v in k]
c.bar(k[k < won], h[k < won], width=.8, color='#7fb2dc', label='cards, simulated'); c.bar(k[k >= won], h[k >= won], width=.8, color=O, label='196 or more'); c.plot(k, q, '-', c=K, lw=1.1, label='formula'); c.axvline(won - .5, c=K, ls='--', lw=1.1); c.text(won + .6, .052, 'Delft: 196', fontsize=10)
c.set(xlim=(158, 212), ylim=(0, .074), xlabel='won trials out of 245', ylabel='share of the experiments'); c.legend(loc='upper left', bbox_to_anchor=(.0, .90)); letter(c, 'b'); save(f, 'cards')

# 2. two electrons in silicon: the correlation against the angle; S after n trials
f, (a, c) = plt.subplots(2, 1, figsize=(4.7, 6.4)); f.subplots_adjust(hspace=.32); u = np.linspace(-90, 270, 721); d = np.array(P['deg'])
a.plot(u, np.cos(np.radians(u)), '-', c=K, lw=1.1, label=r'$\cos\theta$'); a.plot(u, 1 - 2 * np.abs(np.where(u > 180, u - 360, u)) / 180, '--', c=O, lw=1.2, label='simplest cards'); a.plot(d, P['E0'], 's', c=B, ms=5, mfc='none', mew=1.1, label=r'first at $0^\circ$'); a.plot(d, P['E45'], 'o', c=V, ms=2.6, label=r'first at $45^\circ$')
a.set(xlim=(-90, 270), ylim=(-1.15, 1.75), xticks=(-90, 0, 90, 180, 270), yticks=(-1, 0, 1), xlabel=r'angle between the two directions, $\theta$ (degrees)', ylabel='$E$'); a.legend(loc='upper right', ncol=2, columnspacing=1, handletextpad=.5); letter(a, 'a')
r = np.array(P['run']); c.plot(r[:, 0], r[:, 1], '-', c=B, lw=1.2, label='trials one by one'); c.axhline(Q, c=V, ls=':', lw=1.6, label=r'$2\sqrt{2}$'); c.axhline(2, c=O, ls='--', lw=1.4, label='cards: 2'); c.set(xlim=(0, 4000), ylim=(1.7, 3.3), xlabel='number of trials', ylabel='$S$'); c.legend(loc='lower right', ncol=3, columnspacing=1); letter(c, 'b'); save(f, 'spins')

# 3. the laboratories
f, a = plt.subplots(figsize=(4.7, 2.9)); L = [('Geneva 1998', Q * .853, None), ('Innsbruck 1998', 2.73, .02), ('Delft 2015', C['lab']['S'], C['lab']['dS']), ('Zurich 2023', 2.0747, .0033)]
a.axvspan(1.7, 2, color=O, alpha=.13, lw=0); a.axvline(2, c=O, ls='--', lw=1.4); a.axvline(Q, c=V, ls=':', lw=1.6)
for i, (name, s, e) in enumerate(L): a.errorbar(s, i, xerr=e, fmt='D' if e is None else 'o', c=W if e is None else B, ms=5, mfc='none' if e is None else B, capsize=3, lw=1.2)
a.set(xlim=(1.7, 2.95), ylim=(3.7, -.7), yticks=range(4), yticklabels=[l[0] for l in L], xlabel='$S$'); a.tick_params(axis='y', which='minor', left=False, right=False); a.text(1.985, 3.45, 'cards', color=O, ha='right', fontsize=10); a.text(Q - .012, 3.45, r'$2\sqrt{2}$', color=V, ha='right', fontsize=10); save(f, 'labs')
print('best cards: share with %d or more %.4f simulated, %.4f from the formula | S: search %.4f, silicon %.4f' % (won, C['share'], sum(q[i] for i in range(len(k)) if k[i] >= won), R['largest'], P['S']))
