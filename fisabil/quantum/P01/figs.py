"""figs.py check.json OUTDIR: one figure with six of the ten tests: the formula of our solution as a line, the program of sim/check.py as points.
Symbols are those of the video: hf, k_B T, P(0), P(1), z, N, t, phi."""
import json, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from math import erfc
R, OUT = json.load(open(sys.argv[1])), sys.argv[2]; B, O, G, V, K = '#0b5fa5', '#c4470f', '#17845a', '#6b3fa0', '#222222'
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'xtick.major.size': 5, 'ytick.major.size': 5, 'legend.frameon': False, 'legend.fontsize': 9.5, 'legend.handlelength': 1.7, 'lines.linewidth': 1.4, 'lines.markersize': 4.6, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
f, A = plt.subplots(3, 2, figsize=(7.4, 8.6)); f.subplots_adjust(wspace=.30, hspace=.30); (a, b), (c, d), (e, g) = A; dots = dict(ls='none', mfc='none', mew=1.2)
# (a) problem 1: the qubit in a warm gas
x, p = np.array(R['cooling']['mc']).T; a.plot([0, 5.4], [0, -5.4], '-', c=K, label=r'$-hf/k_{\mathrm{B}}T$'); a.plot(x, np.log(p / (1 - p)), 'o', c=B, **dots, label='collisions drawn by lot'); a.set(xlim=(0, 5.4), ylim=(-5.6, .9), xlabel=r'$hf/k_{\mathrm{B}}T$', ylabel=r'$\ln\,[P(1)/P(0)]$'); a.legend(loc='upper right')
# (b) problem 2: the pulse, with the right frequency and with a frequency that is 20 MHz too high
t = np.linspace(0, 60, 400); b.plot(t, np.cos(2 * np.pi * .02 * t), '-', c=K, label='formula'); b.plot(t, 1 - np.sin(np.pi * .02 * np.sqrt(2) * t) ** 2, '-', c=K)
for k, col, m, l in (('curve', B, 'o', 'equal frequencies'), ('off', O, 's', 'difference 20 MHz')): q = np.array(R['pulse'][k])[::4]; b.plot(q[:, 0], q[:, 1], m, c=col, ms=4.2, **dots, label=l)
b.set(xlim=(0, 60), ylim=(-1.12, 2.75), yticks=(-1, 0, 1), xlabel=r'$t$ (ns)', ylabel='$z$'); b.legend(loc='upper right')
# (c) problem 4: 20 000 times 900 measurements
h = np.array(R['repeats']['hist']); s = (783.5 + 2 * np.arange(len(h))) / 900; u = np.linspace(.86, .94, 300); c.bar(s, h, 2 / 900 * .92, color='#b7d0e6', label='20 000 repetitions'); c.plot(u, 20000 * 2 / 900 * np.exp(-(u - .9) ** 2 / 2e-4) / np.sqrt(2 * np.pi) / .01, '-', c=K, label=r'normal, $\sigma=0.01$'); c.set(xlim=(.86, .94), ylim=(0, 2700), xlabel='measured share of 0', ylabel='count'); c.legend(loc='upper right')
# (d) problem 6: the duration of one measurement
n = np.arange(1, 201); y = np.array([erfc(np.sqrt(k) / 3 / np.sqrt(2)) / 2 for k in n]); d.semilogy(n, y + n / 15200, '-', c=K, label='formula, sum'); d.semilogy(n, y, '--', c=V, lw=1.1, label='noise alone'); d.semilogy(n, n / 15200, ':', c=G, lw=1.6, label='fall alone'); j = np.arange(3, 200, 8); d.semilogy(n[j], np.array(R['readout']['error'])[j], 'o', c=B, **dots, label='readings drawn by lot'); d.set(xlim=(0, 200), ylim=(1e-4, 120), xlabel=r'$t$ (ns)', ylabel='probability of an error'); d.legend(loc='upper right')
# (e) problem 7: the fringes behind a 90 : 10 splitter
v = np.linspace(0, 2 * np.pi, 300); e.plot(np.degrees(v), .5 + .3 * np.cos(v), '-', c=K, label=r'$\frac{1}{2}+0.3\cos\varphi$'); e.plot(np.degrees(R['splitter']['phi']), R['splitter']['p'], 'o', c=B, **dots, label='wave equation'); e.set(xlim=(0, 360), ylim=(0, 1.25), xticks=(0, 90, 180, 270, 360), yticks=(0, .5, 1), xlabel=r'$\varphi$ (degrees)', ylabel='$P(0)$'); e.legend(loc='upper right')
# (f) problem 10: N measurements in directions that turn
N = np.logspace(0, 2, 200); g.plot(N, np.cos(np.pi / 2 / N) ** (2 * N), '-', c=K, label=r'$\cos^{2N}(90^\circ/N)$'); S = R['steer']; g.plot([int(k) for k in S], list(S.values()), 'o', c=B, **dots, label='outcomes drawn by lot'); g.set_xscale('log'); g.set(xlim=(.9, 112), ylim=(-.03, 1.45), yticks=(0, .5, 1), xticks=(1, 10, 100), xticklabels=(1, 10, 100), xlabel='$N$', ylabel='probability of success'); g.legend(loc='upper left', bbox_to_anchor=(.10, 1.0))
for q, l in zip(A.ravel(), 'abcdef'): q.text(.02, .965, f'({l})', transform=q.transAxes, va='top', ha='left', fontsize=11.5)
for x in ('pdf', 'png'): f.savefig(f'{OUT}/answers.{x}', dpi=250)
