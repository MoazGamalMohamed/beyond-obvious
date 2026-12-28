"""figs.py check.json OUTDIR: one figure with six of the ten tests: the formula of our solution as a line or an open bar, the program of sim/check.py as points.
Symbols are those of the video: N, M, k, T, P, theta, sigma, n, h; c^2 is the probability of one in the new qubit of problem 10."""
import json, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
R, OUT = json.load(open(sys.argv[1])), sys.argv[2]; B, O, G, V, K = '#0b5fa5', '#c4470f', '#17845a', '#6b3fa0', '#222222'
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'xtick.major.size': 5, 'ytick.major.size': 5, 'legend.frameon': False, 'legend.fontsize': 9.5, 'legend.handlelength': 1.7, 'lines.linewidth': 1.4, 'lines.markersize': 4.6, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
f, A = plt.subplots(3, 2, figsize=(7.4, 8.6)); f.subplots_adjust(wspace=.32, hspace=.30); (a, b), (c, d), (e, g) = A; dots = dict(ls='none', mfc='none', mew=1.2)
# (a) problem 3: one step for every share of the keys
S = lambda f, k: np.sin((2 * k + 1) * np.arcsin(np.sqrt(f))) ** 2; x = np.linspace(0, 1, 401); q = np.array(R['share']['32']); a.plot(x, x, '--', c=O, label='no step: $M/N$'); a.plot(x, S(x, 1), '-', c=K, label=r'one step: $\sin^2 3\theta$'); a.plot(*q.T, 'o', c=B, **dots, label='gates, $N=32$'); a.set(xlim=(0, 1), ylim=(0, 1.62), yticks=(0, .5, 1), xlabel='share of the keys $M/N$', ylabel='success $P$'); a.legend(loc='upper right')
# (b) problem 4: the number of keys is not known
q = np.array(R['unknown']['games']); M = np.arange(1, 400); t = np.arcsin(np.sqrt(M / 1024)); b.semilogx(M, .5 - np.sin(128 * t) / (128 * np.sin(2 * t)), '-', c=K, label='mean of $P$ over 0 to 31 steps'); b.semilogx(q[:, 0], q[:, 2], 'o', c=B, **dots, label='40 000 games'); b.axhline(.5, c=O, lw=1, ls='--'); b.set(xlim=(.8, 500), ylim=(0, 1), xlabel='number of keys $M$, $N=1024$', ylabel='success of one attempt'); b.legend(loc='upper right')
# (c) problem 6: the estimates of the counting circuit
for t_, col, mk in ((4, O, 's'), (7, B, 'o')):
    T = 2 ** t_; w = np.arcsin(.25) / np.pi; m = np.arange(T // 2 + 1); F = lambda y: np.where(abs(np.sin(np.pi * y)) < 1e-12, 1., np.sin(np.pi * T * y) ** 2 / (T * np.sin(np.pi * y) + 1e-300) ** 2); p = F(m / T - w) / 2 + F(m / T + w) / 2; p[1:-1] *= 2; q = np.array(R['counting'][str(t_)]['all']); c.bar(256 * np.sin(np.pi * m / T) ** 2, p, .9 if t_ == 4 else .7, color='#eef2f6', ec=K, lw=.7); c.plot(*q.T, mk, c=col, **dots, label='$T=%d$' % T)
c.axvline(16, c=K, lw=1, ls='--', label='$M=16$'); c.set(xlim=(-1, 41), ylim=(-.02, 1), xlabel='estimate of $M$', ylabel='$P$'); c.legend(loc='upper right')
# (d) problem 7: polls and quantum counting
q, z = np.array(R['poll']), np.array(R['pollq']); x = np.array([50, 2e6]); d.loglog(x, .5 / np.sqrt(x), '-', c=K, label=r'$\sigma=1/(2\sqrt{n})$'); d.loglog(*q.T, 'o', c=B, **dots, label='20 000 polls'); d.loglog(x, np.pi / x, '--', c=K, label=r'bound $\pi/T$'); d.loglog(*z.T, 's', c=V, **dots, label='counting circuit'); d.axhline(1e-3, c=O, lw=1, ls=':'); d.set(xlim=(50, 2e6), ylim=(1e-4, 5), xlabel='persons $n$ or steps $T$', ylabel='error of the share'); d.legend(loc='upper right')
# (e) problem 9: from the middle of the maze to the exit
q = np.array(R['maze']['reach']); e.semilogy(q[:, 0], 1 / (2 ** (q[:, 0] + 1) - 1), '-', c=K, label=r'$h=1/(2^{n+1}-1)$'); e.semilogy(*q.T, 'o', c=B, **dots, label='linear equations'); e.semilogy([3], [1 / 15], 's', c=O, ms=6, mfc='none', mew=1.1, label='$n=3$: 1/15'); e.set(xlim=(0, 31), ylim=(1e-10, 30), xlabel='height of the trees $n$', ylabel='$h$'); e.legend(loc='upper right')
# (f) problem 10: one more qubit
q = np.array(R['sure']['curve']); x = np.linspace(0, 1, 401); g.plot(x, S(x / 8, 2), '-', c=K, label=r'two steps: $\sin^2 5\theta$'); g.plot(q[:, 0], q[:, 2], 'o', c=B, **dots, label='16 amplitudes'); g.plot(x, S(x / 8, 1), '--', c=K, label=r'one step: $\sin^2 3\theta$'); g.plot(q[:, 0], q[:, 1], 's', c=G, **dots); g.axvline(8 * np.sin(np.pi / 10) ** 2, ymax=1 / 2.15, c=O, lw=1, ls='--', label='$c^2=0.764$'); g.set(xlim=(0, 1), ylim=(0, 2.15), yticks=(0, .5, 1), xlabel='probability of one in the new qubit $c^2$', ylabel='success $P$'); g.legend(loc='upper right', ncol=1)
for q, l, u, w in zip(A.ravel(), 'abcdef', (.04, .04, .04, .04, .04, .04), (.90, .90, .90, .06, .06, .90)): q.text(u, w, f'({l})', transform=q.transAxes, va='bottom', ha='left', fontsize=11.5)
for x in ('pdf', 'png'): f.savefig(f'{OUT}/answers.{x}', dpi=250)
