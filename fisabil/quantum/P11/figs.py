"""figs.py check.json OUTDIR: one figure with four of the ten tests: the formula of our solution as a line, the program of sim/check.py as points.
Symbols are those of the video: m (number of steps), M (number of measurements), epsilon (error of the energy), sum |g| (sizes of the terms added up), x = p/<p> (brightness of a string), F = <x> - 1 (score)."""
import json, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
R, OUT = json.load(open(sys.argv[1])), sys.argv[2]; B, O, G, V, K = '#0b5fa5', '#c4470f', '#17845a', '#6b3fa0', '#222222'
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'xtick.major.size': 5, 'ytick.major.size': 5, 'legend.frameon': False, 'legend.fontsize': 9.5, 'legend.handlelength': 1.7, 'lines.linewidth': 1.4, 'lines.markersize': 4.6, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
f, ((a, b), (c, d)) = plt.subplots(2, 2, figsize=(7.4, 5.9)); f.subplots_adjust(wspace=.34, hspace=.30); dots = dict(ls='none', mfc='none', mew=1.2)
# (a) problem 2: error of the state after m steps; the lines start at the measured value of m = 64
S = R['steps']; x = np.array([3, 4e4])
for n, e, q, col, mk, t in (('simple', S['64'][0], 1, O, 's', '$1/m$'), ('symmetric', S['64'][1], 2, B, 'o', '$1/m^2$')): a.loglog(x, e * (64 / x) ** q, '-', c=col, lw=1.1, label=f'{n}: {t}'); a.loglog(*np.array(S['curve'][n]).T, mk, c=col, **dots); a.plot(S[n], 1e-4, '*', c=V, ms=9, zorder=5)
a.axhline(1e-4, c=K, lw=1, ls='--'); a.text(150, 1.6e-4, 'wanted: $10^{-4}$', fontsize=9.5); a.set(xlim=(3, 4e4), ylim=(1e-6, 30), xlabel='number of steps $m$', ylabel='error of the state'); a.legend(loc='upper right')
# (b) problem 6: error of the energy with M measurements
D = R['shots']; x = np.array([4e5, 3e11]); b.loglog(x, 36 / np.sqrt(x), '-', c=O, label=r'$\varepsilon=\sum|g|\,/\sqrt{M}$'); b.loglog(*np.array(D['curve']).T, 'o', c=B, **dots, label='1000 terms, measured'); b.loglog([1.3e9, 1.3e11], [D['need'], D['need2']], '*', c=V, ms=9, ls='none', label='1.5 days and 150 days')
b.set(xlim=(4e5, 3e11), ylim=(4e-5, 2), xlabel='number of measurements $M$', ylabel=r'error of the energy $\varepsilon$ (hartree)'); b.legend(loc='upper right')
# (c) problem 7: two measured points continued to zero noise
s = np.linspace(0, 1.7, 80); Q = R['zero']; c.plot(s, .54 * (.43 / .54) ** ((s - 1) / .6), '-', c=G, label='exponential: 0.79'); c.plot(s, .54 - .11 / .6 * (s - 1), '--', c=O, label='straight line: 0.72'); c.plot([1, 1.6], [.54, .43], 'o', c=B, label='measured, error 0.01'); w = np.array(Q['some'])
c.plot(.03 * np.cos(np.arange(len(w)) * 2.4), w, '.', c=V, ms=3.5, alpha=.6); c.errorbar([.1], [Q['exp']], [Q['spread']], c=V, capsize=3, lw=1.3, label=r'spread $\pm0.05$'); c.set(xlim=(-.1, 1.8), ylim=(.35, 1.2), xlabel='strength of the noise', ylabel='mean value'); c.legend(loc='upper right')
# (d) problem 10: how often a brightness x appears
z = np.array(R['spoof']['hist']); x = np.linspace(0, 7, 300); d.axvspan(0, .5, color='#dddddd', lw=0); d.plot(x, x * np.exp(-x), '-', c=B, label=r'ideal: $x\,e^{-x}$, $F=1$'); d.plot(x, 4 * (1 - np.exp(-x)) ** 3 * np.exp(-x), '-', c=O, label=r'best of four: $4(1-e^{-x})^3e^{-x}$, $F=1.08$')
d.plot(z[:, 0], z[:, 1], 'o', c=B, **dots); d.plot(z[:, 0], z[:, 2], 's', c=O, **dots); d.set(xlim=(0, 7), ylim=(0, .62), xlabel=r'brightness of a string $x=p/\langle p\rangle$', ylabel='how often (density)'); d.legend(loc='upper right', fontsize=8.8)
for q, l, u, w in zip((a, b, c, d), 'abcd', (.03, .03, .03, .90), (.03, .03, .03, .52)): q.text(u, w, f'({l})', transform=q.transAxes, va='bottom', ha='left', fontsize=11.5)
for x in ('pdf', 'png'): f.savefig(f'{OUT}/answers.{x}', dpi=250)
