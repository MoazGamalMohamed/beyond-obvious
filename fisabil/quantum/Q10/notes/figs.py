"""figs.py: the data figures of the notes of Lecture 10, drawn from the files that sim/erase.py, sim/gates.py and sim/clean.py write.
   python figs.py erase.json gates.json clean.json OUTDIR
Symbols are those of the notes: tau (time of one erasure), Q (heat given to the water), kT, delta (angle of the clean-up), V (visibility). Points and bars: programs. Lines: the theorems and one fit."""
import json, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
E, G, C, OUT = *(json.load(open(f)) for f in sys.argv[1:4]), sys.argv[4]; B, O, V, W, K = '#0b5fa5', '#c4470f', '#17845a', '#6b3fa0', '#222222'; LN2 = np.log(2)
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True,
                     'ytick.right': True, 'xtick.minor.visible': True, 'ytick.minor.visible': True, 'xtick.major.size': 5, 'ytick.major.size': 5, 'xtick.minor.size': 2.5, 'ytick.minor.size': 2.5, 'legend.frameon': False, 'legend.fontsize': 9.5,
                     'legend.handlelength': 1.8, 'lines.linewidth': 1.5, 'lines.markersize': 4.6, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


def letter(x, t, X=.018, Y=.955): x.text(X, Y, f'({t})', transform=x.transAxes, va='top', ha='left', fontsize=11.5, color=K)


# 1. the heat of erasure: average against the time; single runs
f, (a, b) = plt.subplots(2, 1, figsize=(4.7, 6.4)); f.subplots_adjust(hspace=.32); t = np.geomspace(4, 220, 200)
for key, c, m, name in (('erase', O, 'o', 'erasure'), ('mix', B, 's', 'no erasure')):
    d = np.array([[r['tau'], r['heat'], r['error']] for r in E[key]]); w = 1 / d[:, 2] ** 2; A = np.c_[np.ones(len(d)), 1 / d[:, 0]]; M = np.linalg.inv(A.T @ (A * w[:, None])); q0, fric = M @ (A.T @ (w * d[:, 1])); print(f'{name}: Q/kT = {q0:.3f} +- {M[0, 0] ** .5:.3f} + ({fric:.2f} +- {M[1, 1] ** .5:.2f}) s / tau')
    a.errorbar(d[:, 0], d[:, 1], d[:, 2], fmt=m, c=c, capsize=2, label=name + ', program'); a.plot(t, q0 + fric / t, '-', c=c, lw=1.1, label=r'fit $Q_0+B/\tau$')
a.axhline(LN2, c=K, ls='--', lw=1.1, label=r'$\ln 2$'); a.axhline(0, c=K, lw=.6); a.set(xscale='log', xlim=(4, 220), ylim=(-.12, 2.2), xlabel=r'$\tau$ (s)', ylabel=r'$\langle Q\rangle/kT$'); h, l = a.get_legend_handles_labels(); o = [3, 0, 4, 1, 2]; a.legend([h[i] for i in o], [l[i] for i in o], ncol=2, loc='upper right', columnspacing=1.2); letter(a, 'a')
n = np.array(E['erase_hist']); x = -6 + .25 * (np.arange(len(n)) + .5); p = n / n.sum() / .25; b.bar(x, p, .25, color=np.where(x < LN2, B, O).tolist(), edgecolor='white', lw=.3); b.axvline(LN2, c=K, ls='--', lw=1.1); r20 = next(r for r in E['erase'] if r['tau'] == 20); b.axvline(r20['heat'], c=W, lw=1.4)
b.text(LN2 - .15, .47, r'$\ln 2$', ha='right', color=K); b.text(r20['heat'] + .15, .47, 'average', ha='left', color=W); b.set(xlim=(-3.5, 5), ylim=(0, .52), xlabel=r'$Q/kT$ of one run, $\tau=20$ s', ylabel='probability density'); letter(b, 'b'); save(f, 'heat')

# 2. machines on three bits; interference against the angle of the clean-up
f, (a, b) = plt.subplots(2, 1, figsize=(4.7, 6.4)); f.subplots_adjust(hspace=.32); L = np.array(G['levels']); a.bar(range(len(L)), L, .72, color=O); a.set(yscale='log', ylim=(.6, 1e5), xlabel='gates in the shortest circuit', ylabel='reversible operations', xticks=range(len(L))); a.xaxis.set_minor_locator(matplotlib.ticker.NullLocator())
for i, v in enumerate(L): a.text(i, v * 1.25, str(v), ha='center', fontsize=8.6)
letter(a, 'a'); d = np.array(C['weak']); u = np.linspace(0, 180, 200); b.plot(u, np.sin(np.radians(u) / 2), '-', c=V, label=r'$V=|\langle g_0|g_1\rangle|=\sin(\delta/2)$'); b.plot(d[:, 0], d[:, 1], 'o', c=V, label=r'$V$, program'); b.set(xlim=(-4, 184), ylim=(-.03, 1.12), xlabel=r'$\delta$ (degrees)', ylabel=r'$V$', xticks=range(0, 181, 45)); b.legend(loc='lower right'); letter(b, 'b'); save(f, 'garbage')
