"""figs.py check.json OUTDIR: one figure with six of the ten tests: the formula of our solution as a line, the program of sim/check.py as points.
Symbols are those of the video: V, F, P, n, Q, h, m."""
import json, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
R, OUT = json.load(open(sys.argv[1])), sys.argv[2]; B, O, G, V, K = '#0b5fa5', '#c4470f', '#17845a', '#6b3fa0', '#222222'
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'xtick.major.size': 5, 'ytick.major.size': 5, 'legend.frameon': False, 'legend.fontsize': 9.5, 'legend.handlelength': 1.7, 'lines.linewidth': 1.4, 'lines.markersize': 4.6, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
f, A = plt.subplots(3, 2, figsize=(7.4, 8.6)); f.subplots_adjust(wspace=.30, hspace=.30); (a, b), (c, d), (e, g) = A; dots = dict(ls='none', mfc='none', mew=1.2)
# (a) problem 3: the share V of perfect pairs, the probability P of the Bell state, the average fidelity F of teleportation
q, x = R['noise'], np.linspace(0, 1, 200); a.plot(x, (1 + x) / 2, '-', c=K, label='formulas'); a.plot(x, x + (1 - x) / 4, '-', c=K); a.plot(q['V'], q['F'], 'o', c=B, **dots, label=r'$\overline{F}$: teleportation'); a.plot(q['V'], q['pair'], 's', c=V, **dots, label='$P$: Bell measurement')
a.axhline(2 / 3, c=O, lw=1, ls='--', label='classical limit 2/3'); a.plot([1 / 3] * 2, [.2, 2 / 3], c=O, lw=.9, ls=':'); a.set(xlim=(-.02, 1.02), ylim=(.2, 1.62), yticks=(.25, .5, .75, 1), xlabel='$V$', ylabel=r'$\overline{F}$,  $P$'); a.legend(loc='upper left', ncol=1)
# (b) problem 4: attempts with and without a memory
q = R['network']; n = np.array(q['parts'][:6]); b.semilogy(n, 100. ** n, '--', c=O, label=r'without memory: $100^n$'); b.semilogy(n, [sum(100 / k for k in range(1, m + 1)) for m in n], '-', c=K, label=r'$100\,(1+\frac{1}{2}+\cdots+\frac{1}{n})$'); b.semilogy(n, q['rounds'][:6], 'o', c=B, **dots, label='with a memory')
b.minorticks_off(); b.set(xlim=(.8, 6.2), ylim=(30, 1e18), xticks=n, yticks=(1e2, 1e6, 1e10, 1e14), xlabel='$n$', ylabel='attempts'); b.legend(loc='upper left')
# (c) problem 6: the error rate in each list
q = R['directions']; y = [q['Qz'], q['Qx'], q['Q']]; c.bar(range(3), [0, .5, .005 / .82], .55, color='#dfe8f1', ec=K, lw=1, label='formula'); c.plot(range(3), y, 'o', c=B, **dots, label='photons drawn by lot'); c.minorticks_off()
c.set(xlim=(-.6, 2.6), ylim=(-.02, .75), xticks=range(3), yticks=(0, .25, .5), ylabel='$Q$'); c.set_xticklabels(['$z$ list', '$x$ list', 'both lists']); c.tick_params(axis='x', length=0); c.text(2, .045, r'$6\times10^{-3}$', ha='center', fontsize=10); c.legend(loc='upper left')
# (d) problem 7: the part of the sifted bits that stays in the key
q = R['length']; x = np.linspace(1e-6, .12, 300); h = -x * np.log2(x) - (1 - x) * np.log2(1 - x); s = .05 + 5 * (.05 * .95 / 1e4) ** .5; H = lambda p: -p * np.log2(p) - (1 - p) * np.log2(1 - p); d.plot(100 * x, 1 - 2 * h, '-', c=K, label='$1-2h(Q)$'); p = np.array(q['curve']); d.plot(100 * p[:, 0], p[:, 1], 'o', c=B, **dots, label='counted patterns of errors')
for v, col, m, l in ((.05, G, 's', 'sample: $Q=0.05$'), (s, O, 'D', 'worst case: $Q=0.061$')): d.plot(100 * v, 1 - 2 * H(v), m, c=col, ms=6, label=l)
d.axhline(0, c=K, lw=.7); d.set(xlim=(-.3, 12.3), ylim=(-.1, 1.62), yticks=(0, .5, 1), xlabel=r'$Q$ ($10^{-2}$)', ylabel='share that stays'); d.legend(loc='upper right')
# (e) problem 9: the swap test
q = R['comparison']; x = np.linspace(0, 1, 50); e.plot(x, (1 - x) / 2, '-', c=K, label=r'$(1-|\langle\psi|\phi\rangle|^2)/2$'); e.plot(q['overlap2'], q['P1'], 'o', c=B, **dots, label='outcomes drawn by lot'); e.set(xlim=(-.02, 1.02), ylim=(-.02, .75), yticks=(0, .25, .5), xlabel=r'$|\langle\psi|\phi\rangle|^2$', ylabel='$P(1)$'); e.legend(loc='upper right')
# (f) problem 10: errors of gates and weak traces
q = R['long_run']; x = np.linspace(0, 260, 300); g.plot(x, .979 ** x, '-', c=K, label='formulas'); g.plot(x, np.cos(.1) ** x, '-', c=K); g.plot(*np.array(q['curve']).T, 'o', c=B, **dots, label='no error in $n$ gates'); g.plot(*np.array(q['V']).T, 's', c=G, **dots, label='visibility, $n$ weak traces')
g.set(xlim=(-4, 260), ylim=(-.03, 1.55), yticks=(0, .5, 1), xlabel='$n$', ylabel='probability,  visibility'); g.legend(loc='upper right')
for q, l, u, w in zip(A.ravel(), 'abcdef', (.9, .9, .9, .04, .04, .04), (.06, .08, .88, .06, .06, .06)): q.text(u, w, f'({l})', transform=q.transAxes, va='bottom', ha='left', fontsize=11.5)
for x in ('pdf', 'png'): f.savefig(f'{OUT}/answers.{x}', dpi=250)
