"""figs.py check.json OUTDIR: one figure with four of the ten tests: the formula of our solution as a line, the program of sim/check.py as points.
Symbols are those of the video: p (probability of a flip, or of a gate error in problem 7), p_L (probability that the state is lost), d (side of the board), eps_d (error of the logical qubit in one round), Lambda (error suppression factor), p_th (threshold)."""
import json, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
R, OUT = json.load(open(sys.argv[1])), sys.argv[2]; B, O, G, V, K = '#0b5fa5', '#c4470f', '#17845a', '#6b3fa0', '#222222'
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'xtick.major.size': 5, 'ytick.major.size': 5, 'legend.frameon': False, 'legend.fontsize': 9.5, 'legend.handlelength': 1.7, 'lines.linewidth': 1.4, 'lines.markersize': 4.6, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
f, ((a, b), (c, d)) = plt.subplots(2, 2, figsize=(7.4, 5.9)); f.subplots_adjust(wspace=.34, hspace=.30); dots = dict(ls='none', mfc='none', mew=1.2)
# (a) problem 3: the board of nine
x = np.logspace(-3, np.log10(.35), 100); a.loglog(x, 18 * x**2, '-', c=O, label='two flips: $18p^2$'); a.loglog(x, x, '--', c=K, lw=1, label='one qubit: $p$'); a.loglog(*np.array(R['nine']['curve']).T, 'o', c=B, **dots, label='all 512 patterns'); a.axvline(R['nine']['even'], ymax=.62, c=G, lw=1, ls=':'); a.text(.082, 3e-5, '$p=0.075$', color=G, fontsize=9.5)
a.set(xlim=(1e-3, .35), ylim=(1e-5, 30), xlabel='probability of a flip $p$', ylabel=r'state lost, $p_\mathrm{L}$'); a.legend(loc='upper left')
# (b) problem 6: the repetition code; line = binomial sum
from math import comb
x = np.linspace(.05, .65, 120)
for n, col, mk in ((3, O, 's'), (11, B, 'o'), (51, G, '^')): b.plot(x, sum(comb(n, k) * x**k * (1 - x)**(n - k) for k in range(n // 2 + 1, n + 1)), '-', c=col, lw=1.1); b.plot(*np.array(R['row']['curves'][str(n)]).T, mk, c=col, **dots, label=f'$d={n}$')
b.axvline(.5, c=K, lw=1, ls=':'); b.text(.485, .93, 'threshold $1/2$', ha='right', va='center', fontsize=9.5); b.set(xlim=(.05, .65), ylim=(-.03, 1.03), xlabel='probability of a flip $p$', ylabel=r'state lost, $p_\mathrm{L}$'); b.legend(loc='center left', bbox_to_anchor=(0, .6))
# (c) problem 7: the whole circuit at two gate errors, line = the rule Lambda = p_th/p from the first point
for p, col, mk in (('0.00625', O, 's'), ('0.0025', B, 'o')): z = np.array(R['lambda']['eps'][p]); L = .01 / float(p); D = np.array([3, 7]); c.semilogy(D, z[0, 1] * L ** (-(D - 3) / 2.), '-', c=col, lw=1.1, label=rf'$\Lambda=p_\mathrm{{th}}/p={L:g}$'); c.errorbar(z[:, 0], z[:, 1], z[:, 1] / np.sqrt(z[:, 2]), fmt=mk, c=col, capsize=2, **dots, label=f'simulation, $p={p}$')
c.set(xlim=(2.5, 7.5), ylim=(3e-5, .3), xticks=(3, 5, 7), xlabel='side of the board $d$', ylabel=r'error of one round, $\varepsilon_d$'); c.xaxis.set_minor_locator(matplotlib.ticker.NullLocator()); c.legend(loc='upper left', labelspacing=.3)
# (d) problems 9 and 10: how far can a bigger board take us?
z = np.array([r for r in R['bursts']['curve'] if r[0] <= 77]); d.semilogy(z[:, 0], z[:, 1], '-', c=B, label=r'$\Lambda=2.14$ (Willow)'); k = np.arange(0, 21); d.semilogy(7 + 2 * k, 8.9e-5 * 4.5**-k, '-', c=G, label=r'$\Lambda=4.5$ (half the error)'); d.semilogy(z[::2, 0], z[::2, 2], 's', c=O, **dots, label='with one rare event an hour')
d.axhline(.01 / R['oneday']['rounds'], c=K, lw=1, ls='--'); d.text(6, 1.1e-14, 'allowed for a day', ha='left', fontsize=9.5); d.plot([69, 35], [1.43e-3 * 2.14**-31, 8.9e-5 * 4.5**-14], '*', c=V, ms=9, label='$d=69$ and $d=35$'); d.set(xlim=(5, 79), ylim=(1e-15, 1e7), yticks=[1e-15, 1e-12, 1e-9, 1e-6, 1e-3], xlabel='side of the board $d$', ylabel=r'error of one round, $\varepsilon_d$'); d.yaxis.set_minor_locator(matplotlib.ticker.NullLocator()); d.legend(loc='upper right', labelspacing=.3)
for q, l, u, w in zip((a, b, c, d), 'abcd', (.90, .04, .90, .03), (.90, .90, .90, .90)): q.text(u, w, f'({l})', transform=q.transAxes, va='bottom', ha='left', fontsize=11.5)
for x in ('pdf', 'png'): f.savefig(f'{OUT}/answers.{x}', dpi=250)
