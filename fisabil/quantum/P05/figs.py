"""figs.py check.json OUTDIR: one figure with six of the ten tests: the formula of our solution as a line or an open bar, the program of sim/check.py as points.
Symbols are those of the video: P, r, n, N, phi."""
import json, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, matplotlib.ticker
R, OUT = json.load(open(sys.argv[1])), sys.argv[2]; B, O, G, V, K = '#0b5fa5', '#c4470f', '#17845a', '#6b3fa0', '#222222'
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'xtick.major.size': 5, 'ytick.major.size': 5, 'legend.frameon': False, 'legend.fontsize': 9.5, 'legend.handlelength': 1.7, 'lines.linewidth': 1.4, 'lines.markersize': 4.6, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
f, A = plt.subplots(3, 2, figsize=(7.4, 8.6)); f.subplots_adjust(wspace=.32, hspace=.30); (a, b), (c, d), (e, g) = A; dots = dict(ls='none', mfc='none', mew=1.2)
# the average of several arrows, one for each input x, each turned by turn(x): what the solutions add head to tail
share = lambda turns: abs(np.exp(2j * np.pi * np.asarray(turns, float)).sum()) ** 2
# (a) problem 3: random inputs until two of them are partners; n inputs make n^2/2 pairs and each pair hits with probability 1/2^m, so half the runs succeed after sqrt(2 ln2 2^m) inputs
q = np.array(R['birthday']['small'] + [[40, R['birthday']['inputs']]], float); x = np.linspace(9, 43, 50); a.semilogy(x, np.sqrt(2 * np.log(2) * 2. ** x), '-', c=K, label=r'$\sqrt{2\ln 2\;2^{m}}$'); a.semilogy(q[:-1, 0], q[:-1, 1], 'o', c=B, **dots, label='random inputs'); a.semilogy(q[-1:, 0], q[-1:, 1], 's', c=O, **dots, label='$P=0.48$, 400 runs'); a.set(xlim=(9, 43), ylim=(8, 3e8), xlabel='bits of the secret $m$', ylabel='inputs for $P=1/2$'); a.legend(loc='upper left')
# (b) problems 4 and 5: the results of the Fourier transform for two steps
u = np.arange(8)
for w, S, y, col, l in ((-.19, (1, 5), R['start']['15']['P'], B, r'$|1\rangle+|5\rangle$'), (.19, (1, 3, 4, 6), R['no_fit']['P'], V, r'$|1\rangle+|3\rangle+|4\rangle+|6\rangle$')): b.bar(u + w, [share([k * v / 8 for v in S]) / (8 * len(S)) for k in u], .34, color='#eef2f6', ec=K, lw=.9); b.plot(u + w, y, 'o', c=col, **dots, label=l)
b.minorticks_off(); b.tick_params(axis='x', length=0); b.set(xlim=(-.6, 7.6), ylim=(-.02, .79), xticks=u, yticks=(0, .25, .5), xlabel='result', ylabel='$P$'); b.legend(loc='upper right')
# (c) problem 6: gates that are left for 50 qubits when the smallest angle is one turn over 2^m
q = np.array(R['cut']['curve']); x = np.linspace(1, 50, 200); c.plot(x, 50 * x - x * (x - 1) / 2, '-', c=K, label='$50\\,m-m(m-1)/2$'); c.plot(*q[::3].T, 'o', c=B, **dots, label='gates counted'); c.plot([15, 15, 0], [0, 645, 645], c=O, lw=1, ls='--', label='$m=15$: 645 gates'); c.set(xlim=(0, 51), ylim=(0, 2150), xlabel='smallest angle: one turn over $2^{m}$', ylabel='gates that are left'); c.legend(loc='upper left')
# (d) problem 8: the angle 1/3 with two counting qubits
u = np.arange(4); d.bar(u, [share([x * (1 / 3 - k / 4) for x in range(4)]) / 16 for k in u], .5, color='#eef2f6', ec=K, lw=.9, label='four arrows added'); d.plot(u, R['third']['P'], 'o', c=B, **dots, label='circuit'); d.minorticks_off(); d.tick_params(axis='x', length=0); d.set(xlim=(-.6, 3.6), ylim=(-.03, 1.09), xticks=u, yticks=(0, .25, .5, .75, 1), xlabel=r'result ($\varphi=1/3$)', ylabel='$P$'); d.legend(loc='upper right')
# (e) problem 8: how often the first ten digits are wrong, in the worst place, with p more counting qubits
q = np.array(R['third']['fail']); x = np.linspace(0, 6, 60); e.semilogy(x, q[0, 1] * .5 ** x, '-', c=K, label='one half for each qubit'); e.semilogy(*q.T, 'o', c=B, **dots, label='circuit, worst angle'); e.axhline(.01, c=O, lw=1, ls='--', label='1 in 100'); e.set(xlim=(-.3, 6.3), ylim=(1.5e-3, 1.5), xlabel='more counting qubits', ylabel='$P$ of a failure'); e.legend(loc='upper right')
# (f) problem 9: a million passes in all, one photon in a hundred is lost in each pass
q = np.array(R['photons']['curve']); q = q[q[:, 0] <= 500]; x = np.logspace(0, 2.8, 200); g.loglog(x, 1e-3 / np.sqrt(x * .99 ** x), '-', c=K, label=r'$10^{-3}/\sqrt{n\,0.99^{\,n}}$'); g.loglog(*q.T, 'o', c=B, **dots, label='photons counted'); g.axvline(100, c=O, lw=1, ls='--', label='$n=100$'); g.yaxis.set_minor_formatter(matplotlib.ticker.NullFormatter()); g.set(xlim=(.8, 700), ylim=(1e-4, 9e-3), xlabel='passes for each photon $n$', ylabel=r'error of $\varphi$ (rad)'); g.legend(loc='upper left')
for q, l, u, w in zip(A.ravel(), 'abcdef', (.90, .04, .90, .04, .04, .04), (.06, .90, .06, .90, .06, .06)): q.text(u, w, f'({l})', transform=q.transAxes, va='bottom', ha='left', fontsize=11.5)
for x in ('pdf', 'png'): f.savefig(f'{OUT}/answers.{x}', dpi=250)
