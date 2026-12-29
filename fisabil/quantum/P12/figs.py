"""figs.py check.json OUTDIR: one figure with four of the ten tests: the formula of our solution as a line, the program of sim/check.py as points.
Symbols are those of the video: theta (rotation of every qubit), phi (rotation of the protected state), d (number of copies), N (size of the problem), S (score)."""
import json, sys
from math import comb
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
R, OUT = json.load(open(sys.argv[1])), sys.argv[2]; B, O, G, V, K = '#0b5fa5', '#c4470f', '#17845a', '#6b3fa0', '#222222'
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'xtick.major.size': 5, 'ytick.major.size': 5, 'legend.frameon': False, 'legend.fontsize': 9.5, 'legend.handlelength': 1.7, 'lines.linewidth': 1.4, 'lines.markersize': 4.6, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
f, ((a, b), (c, e)) = plt.subplots(2, 2, figsize=(7.4, 5.9)); f.subplots_adjust(wspace=.34, hspace=.30); dots = dict(ls='none', mfc='none', mew=1.2)
# (a) problem 1: rotation of the protected state
x = np.array([.7, 18]); a.loglog(x, np.degrees(2 * np.radians(x) ** 3), '-', c=B, label=r'$\varphi=2\,\theta^3$'); a.loglog(*np.array(R['turn']['curve'])[:, :2].T, 'o', c=O, **dots, label='512 amplitudes'); a.loglog(x, x, '--', c=K, lw=1, label='no protection')
a.set(xlim=(.7, 18), ylim=(1e-4, 3e4), xlabel=r'rotation of every qubit $\theta$ (degrees)', ylabel=r'rotation of the state $\varphi$ (degrees)'); a.legend(loc='upper left')
# (b) problem 6: d copies, an event on twenty of them; the line is the exact sum of the two binomial distributions
def both(d, p=.05, h=20):
    P = np.convolve([comb(h, k) * .5 ** h for k in range(h + 1)], [comb(d - h, k) * p ** k * (1 - p) ** (d - h - k) for k in range(d - h + 1)]); Q = [comb(d, k) * p ** k * (1 - p) ** (d - k) for k in range(d + 1)]; return 1e-3 * P[d // 2 + 1:].sum() + sum(Q[d // 2 + 1:])
D = np.array(R['event']['curve']); b.semilogy(D[:, 0], [both(int(d)) for d in D[:, 0]], '-', c=B, label='exact sum'); b.semilogy(D[:, 0], D[:, 2], 'o', c=O, **dots, label='errors at random'); b.axhline(1e-6, c=K, lw=1, ls='--'); b.text(20.7, 4e-7, 'wanted: $10^{-6}$', fontsize=9.5, va='top'); b.plot(37, both(37), '*', c=V, ms=10, zorder=5, ls='none', label='our solution: $d=37$')
b.set(xlim=(20, 46), ylim=(1e-9, 2e-2), xlabel='number of copies $d$', ylabel='error per round'); b.legend(loc='upper right')
# (c) problem 8: running times and the sizes where the quantum machine gets ahead
x = np.array([1, 1e14]); c.loglog(x, 1e-7 * x, '-', c=O, label='ordinary: $N$'); c.loglog(x, .03 * x ** .5, '-', c=B, label=r'quantum: $N^{1/2}$'); c.loglog(x, .03 * x ** .25, '-', c=G, label=r'quantum: $N^{1/4}$')
for t, col in ((R['race']['root2'], B), (R['race']['root4'], G)): c.plot(t / 1e-7, t, 'o', c=col, **dots)
c.set(xlim=(1, 1e14), ylim=(1e-7, 1e12), xlabel='size of the problem $N$', ylabel='time (s)', xticks=[1, 1e4, 1e8, 1e12]); c.legend(loc='upper left'); c.annotate('2.5 hours', (9e10, 9e3), (1.0e10, 3e-1), fontsize=9.5, arrowprops=dict(arrowstyle='-', lw=.7)); c.annotate('2 seconds', (2e7, 2), (1e8, 3e-5), fontsize=9.5, arrowprops=dict(arrowstyle='-', lw=.7))
# (d) problem 9: how often each score is measured
H = np.array(R['wave']['hist']); s = np.arange(11); e.bar(s - .2, H[0], .38, color=O, label='at random: mean 4.55'); e.bar(s + .2, H[1], .38, color=B, label='one wave: mean 6.17'); [e.plot([v, v], [0, .325], '--', c=q, lw=1) for v, q in ((R['wave']['random'], O), (R['wave']['score'], B))]
e.set(xlim=(-.7, 10.7), ylim=(0, .42), xlabel='score $S$', ylabel='probability', xticks=range(0, 11, 2)); e.legend(loc='upper left')
for q, l, u, w in zip((a, b, c, e), 'abcd', (.89, .03, .89, .89), (.03, .03, .03, .88)): q.text(u, w, f'({l})', transform=q.transAxes, va='bottom', ha='left', fontsize=11.5)
for x in ('pdf', 'png'): f.savefig(f'{OUT}/answers.{x}', dpi=250)
