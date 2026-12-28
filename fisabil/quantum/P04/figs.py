"""figs.py check.json OUTDIR: one figure with six of the ten tests: the formula of our solution as a line or an open bar, the program of sim/check.py as points.
Symbols are those of the video: T, P, n, r, theta, f, g."""
import json, sys
from math import comb
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
R, OUT = json.load(open(sys.argv[1])), sys.argv[2]; B, O, G, V, K = '#0b5fa5', '#c4470f', '#17845a', '#6b3fa0', '#222222'
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'xtick.major.size': 5, 'ytick.major.size': 5, 'legend.frameon': False, 'legend.fontsize': 9.5, 'legend.handlelength': 1.7, 'lines.linewidth': 1.4, 'lines.markersize': 4.6, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
f, A = plt.subplots(3, 2, figsize=(7.4, 8.6)); f.subplots_adjust(wspace=.30, hspace=.30); (a, b), (c, d), (e, g) = A; dots = dict(ls='none', mfc='none', mew=1.2)
# (a) problem 1: the number of T gates of 40 rotations with an error below 1e-7, and our ten per decimal digit
n = R['gates']['T']; a.axhline(70, c=K, label=r'$10\,\log_{10}(1/10^{-7})=70$'); a.plot(range(1, len(n) + 1), n, 'o', c=B, **dots, label='gates found by computer'); a.set(xlim=(0, 41), ylim=(0, 119), xlabel='rotation', ylabel='$T$ gates per rotation'); a.legend(loc='upper right')
# (b) problem 3: attempts for eighty magic states (400 of the 20 000 runs)
q = np.array(R['magic']['some']); h, x = np.histogram(q, bins=np.arange(400, 801, 25)); x0 = (x[1:] + x[:-1]) / 2; m = np.arange(400, 801); p = np.array([comb(int(k) - 1, 79) * .14 ** 80 * .86 ** (int(k) - 80) for k in m])
b.plot(m, 25 * p, '-', c=K, label='formula'); b.errorbar(x0, h / len(q), np.sqrt(h) / len(q), fmt='o', c=B, mfc='none', mew=1.2, lw=.9, label='400 runs'); b.axvline(80 / .14, c=O, lw=1, ls='--', label='$80/0.14=571$'); b.set(xlim=(395, 960), ylim=(0, .29), xlabel='attempts for 80 gates', ylabel='share of runs'); b.legend(loc='upper right')
# (c) problem 4: the first result, measured in every direction of the x-z plane
q = np.array(R['mixture']['curve']); x = np.linspace(0, 180, 200); t = np.radians(x); c.plot(x, .5 + .5 * (.75 * np.cos(t) + .25 * np.sin(t)), '-', c=K, label=r'$(1+\vec r\cdot\hat n)/2$'); c.plot(q[:, 0], q[:, 1], 'o', c=B, **dots, label='random outcomes'); c.axvline(np.degrees(np.arctan(1 / 3)), c=O, lw=1, ls='--', label=r'direction of $\vec r$')
c.set(xlim=(-3, 183), ylim=(0, 1.3), xticks=(0, 45, 90, 135, 180), yticks=(0, .5, 1), xlabel='direction of measurement (degrees from $z$)', ylabel='$P$'); c.legend(loc='upper right')
# (d) problem 7: the coherence after n particles
q = np.array(R['collisions']['curve']); x = np.linspace(0, 300, 300); d.plot(x, .99 ** x, '-', c=K, label='$0.99^{\\,n}$'); d.plot(*q[::12].T, 'o', c=B, **dots, label='one particle after the other'); d.plot([0, 100, 100], [np.exp(-1)] * 2 + [0], c=O, lw=1, ls='--', label='$1/e$'); d.set(xlim=(-4, 304), ylim=(0, 1.3), yticks=(0, .5, 1), xlabel='particles $n$', ylabel='coherence'); d.legend(loc='upper right')
# (e) problem 8: how often a balanced function looks constant
q = np.array(R['imprecise']); x = np.linspace(0, 90, 200); e.plot(x, (1 - np.cos(np.radians(x))) / 2, '-', c=K, label=r'$(1-\cos\theta)/2$'); e.plot(q[:, 0], q[:, 1], 'o', c=B, **dots, label='balanced function'); e.plot(q[:, 0], 1 - q[:, 2], 's', c=G, **dots, label='constant function'); e.set(xlim=(-2, 92), ylim=(-.03, .75), xticks=(0, 30, 60, 90), yticks=(0, .25, .5), xlabel=r'error of the pulse $\theta$ (degrees)', ylabel='wrong results'); e.legend(loc='upper left')
# (f) problem 9: the four results for two functions
k = ['00', '01', '10', '11']; u = np.arange(4)
for w, v, y, col, l in ((-.19, 'sum', [0, 0, 0, 1], B, r'$f=a\oplus b$'), (.19, 'product', [.25] * 4, V, '$g=ab$')): g.bar(u + w, y, .34, color='#eef2f6', ec=K, lw=.9); g.plot(u + w, [R['two_bits'][v][i] for i in k], 'o', c=col, **dots, label=l)
g.minorticks_off(); g.tick_params(axis='x', length=0); g.set(xlim=(-.6, 3.6), ylim=(-.03, 1.4), xticks=u, yticks=(0, .25, .5, .75, 1), xlabel='result', ylabel='$P$'); g.set_xticklabels(k); g.legend(loc='upper left')
for q, l, u, w in zip(A.ravel(), 'abcdef', (.04, .04, .20, .04, .90, .90), (.06, .88, .06, .06, .06, .88)): q.text(u, w, f'({l})', transform=q.transAxes, va='bottom', ha='left', fontsize=11.5)
for x in ('pdf', 'png'): f.savefig(f'{OUT}/answers.{x}', dpi=250)
