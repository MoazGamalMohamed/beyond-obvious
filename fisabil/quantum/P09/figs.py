"""figs.py check.json OUTDIR: one figure with four of the ten tests: the formula of our solution as a line, the program of sim/check.py as points.
Symbols are those of the video: p (probability of an error on one qubit), p_L (probability that the state is lost), theta (angle of the rotation), T (length of a cycle)."""
import json, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
R, OUT = json.load(open(sys.argv[1])), sys.argv[2]; B, O, G, V, K = '#0b5fa5', '#c4470f', '#17845a', '#6b3fa0', '#222222'
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'xtick.major.size': 5, 'ytick.major.size': 5, 'legend.frameon': False, 'legend.fontsize': 9.5, 'legend.handlelength': 1.7, 'lines.linewidth': 1.4, 'lines.markersize': 4.6, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
f, ((a, b), (c, d)) = plt.subplots(2, 2, figsize=(7.4, 5.9)); f.subplots_adjust(wspace=.34, hspace=.30); dots = dict(ls='none', mfc='none', mew=1.2)
# (a) problem 1: three and five qubits
x = np.logspace(-3, np.log10(.5), 200)
for z, y, col, mk, l in ((R['five']['curve3'], 3 * x**2 * (1 - x) + x**3, O, 's', 'three: $3p^2(1-p)+p^3$'), (R['five']['curve5'], 10 * x**3 * (1 - x)**2 + 5 * x**4 * (1 - x) + x**5, B, 'o', 'five: $10p^3(1-p)^2+\\ldots$')): a.loglog(x, y, '-', c=col, lw=1.1); a.loglog(*np.array(z).T, mk, c=col, **dots, label=l)
a.set(xlim=(1e-3, .5), ylim=(1e-8, 30), xlabel='probability of a flip $p$', ylabel=r'state lost, $p_\mathrm{L}$'); a.legend(loc='upper left')
# (b) problem 4: the rotation
z = np.array(R['forty']); t = np.linspace(0, 180, 300); h = np.radians(t / 2); b.plot(t, np.cos(h)**2, '-', c=K); b.plot(t, np.sin(h)**2, '-', c=K, label=r'$\cos^2(\theta/2)$, $\sin^2(\theta/2)$')
for j, col, mk, l in ((1, B, 'o', 'outcomes 00'), (2, O, 's', 'outcomes 11'), (3, G, '^', 'state lost')): b.plot(z[::2, 0], z[::2, j], mk, c=col, **dots, label=l)
b.set(xlim=(-3, 183), ylim=(-.05, 2.15), yticks=(0, .5, 1), xticks=(0, 45, 90, 135, 180), xlabel=r'angle $\theta$ (degrees)', ylabel='probability'); b.legend(loc='upper left', labelspacing=.3)
# (c) problem 5: the length of a cycle
x = np.linspace(.5, 6.5, 100); T = [1, 2, 3, 6]; c.plot(x, 3 * (x / 60)**2 * 6 / x, '-', c=K, label=r'$3p^2\times6/T$, $p=T/60$'); c.plot(T, [R['rounds'][str(t)] for t in T], 'o', c=B, **dots, label='flips at random times'); c.axhline(R['rounds']['one'], c=O, lw=1, ls='--', label='one qubit, no code'); c.set(xlim=(0, 7), ylim=(0, .15), xlabel=r'length of a cycle $T$ ($\mu$s)', ylabel=r'state lost in 6 $\mu$s'); c.legend(loc='upper left')
# (d) problem 10: three codes
x = np.logspace(-4, -1.5, 14); y = np.array([1e-4, 10**-1.5])
for k, n, m, col, mk, l in (('seven', 7, 147 / 9, V, '^', 'seven: $16.3p^2$'), ('nine', 9, 13, O, 's', 'nine: $13p^2$'), ('five', 5, 10, B, 'o', 'five: $10p^2$')): d.loglog(y, m * y**2, '-', c=col, lw=1.1); d.loglog(x, [sum(v * (p / 3)**w * (1 - p)**(n - w) for w, v in enumerate(R['choose'][k]['bad'])) for p in x], mk, c=col, **dots, label=l)
d.loglog(y, y, '--', c=K, lw=1, label='one ion: $p$'); d.axvline(.002, ymax=.55, c=G, lw=1, ls=':'); d.text(.0022, 2e-8, '$p=0.002$', color=G, fontsize=9.5); d.set(xlim=(1e-4, 10**-1.5), ylim=(1e-8, 1e2), xlabel='probability of an error $p$', ylabel=r'state lost, $p_\mathrm{L}$'); d.legend(loc='upper left')
for q, l, u, w in zip((a, b, c, d), 'abcd', (.90, .90, .90, .90), (.06, .90, .06, .06)): q.text(u, w, f'({l})', transform=q.transAxes, va='bottom', ha='left', fontsize=11.5)
for x in ('pdf', 'png'): f.savefig(f'{OUT}/answers.{x}', dpi=250)
