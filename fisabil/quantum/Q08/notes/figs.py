"""figs.py: the data figures of the notes of Lecture 8, drawn from the files that sim/copy.py and sim/teleport.py write.
   python figs.py copy.json teleport.json OUTDIR
Symbols are those of the notes: F (average fidelity), C, n (Bloch vector of qubit 1), r (Bloch vector of qubit 3), L, p. The points of the laboratories are the published numbers (Ren 2017, Pfaff 2014, Steffen 2013)."""
import json, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
S, T, OUT = *(json.load(open(f)) for f in sys.argv[1:3]), sys.argv[3]; B, O, V, W, K = '#0b5fa5', '#c4470f', '#17845a', '#6b3fa0', '#222222'
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True,
                     'ytick.right': True, 'xtick.minor.visible': True, 'ytick.minor.visible': True, 'xtick.major.size': 5, 'ytick.major.size': 5, 'xtick.minor.size': 2.5, 'ytick.minor.size': 2.5, 'legend.frameon': False, 'legend.fontsize': 9.5,
                     'legend.handlelength': 1.8, 'lines.linewidth': 1.5, 'lines.markersize': 4.6, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
FB = r'$\overline{F}$'


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


def letter(x, t, X=.018, Y=.955): x.text(X, Y, f'({t})', transform=x.transAxes, va='top', ha='left', fontsize=11.5, color=K)


# 1. the blind searches: a copying machine; a measurement and an answer
f, ax = plt.subplots(2, 1, figsize=(4.7, 6.4)); f.subplots_adjust(hspace=.32)
for x, (k, lim, tex, c, name), t in zip(ax, (('copy', 5 / 6, r'$\overline{F}=5/6$', V, 'copying machines'), ('measure', 2 / 3, r'$\overline{F}=2/3$', O, 'measurements')), 'ab'):
    n = np.arange(len(S[k]['paths'][0])) * S['every']
    for i, p in enumerate(S[k]['paths']): x.plot(n, p, '-', c=B, lw=.7, alpha=.5, label='40 of 400 searches' if i == 0 else None)
    x.axhline(lim, c=c, ls='--', lw=1.5, label=tex); x.set(xlim=(0, 6000), ylim=(.2, 1), xlabel='number of random changes', ylabel=FB); x.legend(loc='lower right', title=name, title_fontsize=10); letter(x, t)
save(f, 'search')

# 2. three electrons in silicon: the outcome 10, and less entanglement
f, (a, c) = plt.subplots(2, 1, figsize=(4.7, 6.4)); f.subplots_adjust(hspace=.32); n, r = np.array(T['cloud']['in']), np.array(T['cloud']['out']); u = np.array([-1, 1])
a.plot(u, u, '-', c=K, lw=1.1, label='formula'); a.plot(u, -u, '-', c=K, lw=1.1)
for i, (m, col, ms) in enumerate((('o', B, 4), ('s', O, 3.6), ('^', V, 4.2))): a.plot(n[i], r[i], m, c=col, ms=ms, mfc='none', mew=.9, label='$%s$' % 'xyz'[i])
a.set(xlim=(-1.05, 1.05), ylim=(-1.15, 1.75), yticks=(-1, 0, 1), xlabel='component of $n$: qubit 1 before', ylabel='component of $r$: qubit 3 after'); a.legend(loc='upper right', ncol=4, columnspacing=.9, handletextpad=.4); letter(a, 'a')
C, F = np.array(T['less']).T; x = np.linspace(0, 1, 50); c.plot(x, (2 + x) / 3, '-', c=K, lw=1.2, label=r'$(2+C)/3$'); c.plot(C, F, 'o', c=B, ms=5.5, label='Schrödinger equation'); c.axhline(2 / 3, c=O, ls='--', lw=1.4, label=r'$2/3$')
c.set(xlim=(-.03, 1.03), ylim=(.62, 1.02), xlabel='amount of entanglement of the pair, $C$', ylabel=FB); c.legend(loc='lower right', bbox_to_anchor=(1, .12)); letter(c, 'b'); save(f, 'tele')

# 3. the laboratories
f, a = plt.subplots(figsize=(4.7, 2.6)); L = [('Zurich 2013', .824, .023), ('Delft 2014', .77, .03), ('Micius 2017', .80, .01)]; a.axvspan(.4, 2 / 3, color=O, alpha=.13, lw=0); a.axvline(2 / 3, c=O, ls='--', lw=1.4)
for i, (name, s, e) in enumerate(L): a.errorbar(s, i, xerr=e, fmt='o', c=B, ms=5, capsize=3, lw=1.2)
a.errorbar(.50, 1, xerr=.03, fmt='s', c=W, mfc='none', ms=5.5, capsize=3, lw=1.2); a.set(xlim=(.4, 1), ylim=(2.7, -.7), yticks=range(3), yticklabels=[l[0] for l in L], xlabel=FB); a.tick_params(axis='y', which='minor', left=False, right=False)
a.text(.66, 2.5, 'measure and send', color=O, ha='right', fontsize=10); a.text(.50, .72, 'no correction', color=W, ha='center', fontsize=9.5); save(f, 'labs')

# 4. the loss in a fibre and on the way to the satellite
f, a = plt.subplots(figsize=(4.7, 3.3)); x = np.linspace(0, 1500, 300); a.semilogy(x, 10 ** (-.02 * x), '-', c=B, label='fibre, 0.2 dB/km'); a.plot([500, 1400], [10 ** -4.1, 10 ** -5.2], 'o-', c=V, ms=5, label='ground to Micius, 41 to 52 dB'); a.plot(1000, 1e-20, 's', c=O, ms=5.5, mfc='none', mew=1.3, label=r'1000 km: $10^{-20}$')
a.set(xlim=(0, 1500), ylim=(1e-30, 10), xlabel='distance $L$ (km)', ylabel='probability of arrival, $p$', yticks=[10. ** -k for k in (0, 10, 20, 30)]); a.yaxis.set_minor_locator(matplotlib.ticker.LogLocator(base=10, subs=[1], numticks=40)); a.yaxis.set_minor_formatter(matplotlib.ticker.NullFormatter()); a.legend(loc='lower left'); save(f, 'loss')
print('largest fidelity: copies %.4f (5/6 = 0.8333), measurement %.4f (2/3 = 0.6667) | silicon: average %.4f, largest difference from (2+C)/3 %.4f' % (S['copy']['largest'], S['measure']['largest'], T['F'][0], np.abs(F - (2 + C) / 3).max()))
