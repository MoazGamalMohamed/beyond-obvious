"""figs.py check.json OUTDIR: one figure with six of the ten tests: the formula of our solution as a line, the program of sim/check.py as points.
Symbols are those of the video: Theta, P1, G, T1, T2, T_phi, r, m, theta."""
import json, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
R, OUT = json.load(open(sys.argv[1])), sys.argv[2]; B, O, G, V, K = '#0b5fa5', '#c4470f', '#17845a', '#6b3fa0', '#222222'
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'xtick.major.size': 5, 'ytick.major.size': 5, 'legend.frameon': False, 'legend.fontsize': 9.5, 'legend.handlelength': 1.7, 'lines.linewidth': 1.4, 'lines.markersize': 4.6, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
f, A = plt.subplots(3, 2, figsize=(7.4, 8.6)); f.subplots_adjust(wspace=.32, hspace=.30); (a, b), (c, d), (e, g) = A; dots = dict(ls='none', mfc='none', mew=1.2)
# (a) problem 2: the probability of one against the temperature
x = np.logspace(-2, 1, 400); q = np.exp(-.28796 / x); z = np.array(R['cold']); a.semilogx(x * 1e3, q / (1 + q), '-', c=K, label=r'$P_1=1/(1+e^{hf_{01}/k_B\Theta})$'); a.semilogx(z[:, 0] * 1e3, z[:, 2], 'o', c=B, **dots, label='quanta up and down'); a.axvline(288, ymax=.55, c=O, lw=1, ls='--', label=r'$\Theta_{01}=288$ mK'); a.set(xlim=(10, 1e4), ylim=(-.02, .72), xlabel=r'temperature $\Theta$ (mK)', ylabel='$P_1$'); a.legend(loc='upper left')
# (b) problem 3: the controlled Z stopped too late
z = np.array(R['gate']['late']); x = np.linspace(0, 6, 200); b.plot(x, np.sin(2 * np.pi * .02 * x) ** 2, '-', c=K, label=r'$\sin^2(2\pi G\,\delta t)$, $G=20$ MHz'); b.plot(*z.T, 'o', c=V, **dots, label='two transmons, all levels'); b.set(xlim=(0, 6), ylim=(0, .70), xlabel=r'delay $\delta t$ (ns)', ylabel=r'leakage to $|20\rangle$'); b.legend(loc='upper left')
# (c) problem 6: coherence before and after each repair
x = np.linspace(0, 60, 200)
for k, T, col, mk, l in (('quiet', 80, G, '^', 'no noise: $T_2=80$'), ('T1x2', 160 / 7, V, 's', '$2T_1$: $T_2=23$'), ('now', 20, B, 'o', 'now: $T_2=20$')): z = np.array(R['repair'][k]['curve']); c.plot(x, np.exp(-x / T), '-', c=col, lw=1.1); c.plot(z[:, 0], z[:, 1], mk, c=col, **dots, label=l + r' $\mu$s')
c.set(xlim=(0, 62), ylim=(0, 1.62), yticks=(0, .5, 1), xlabel=r'time ($\mu$s)', ylabel='coherence'); c.legend(loc='upper right')
# (d) problem 7: the error caused by time
z = np.array(R['time']); x = np.array([4, 100]); d.loglog(x, x / 6 * (2 / 20e3 + 1 / 40e3), '-', c=K, label=r'$r=t/3T_2+t/6T_1$'); d.loglog(*z.T, 'o', c=B, **dots, label='Lindblad equation'); d.axhline(8e-4, c=O, lw=1, ls='--', label='measured (2014)'); d.set(xlim=(4, 100), ylim=(5e-5, 1.5e-2), xlabel='length of the gate $t$ (ns)', ylabel='gate error $r$'); d.legend(loc='upper left')
# (e) problem 8: two detectors, one gate error
z = np.array(R['bench']['points']); x = np.linspace(0, 2050, 300); F = .625 ** (1 / 300)
for j, s, col, mk, l in ((1, .48, G, 'o', 'good detector'), (2, .40, B, 's', 'worse detector')): e.plot(x, .5 + s * F ** x, '-', c=col, lw=1.1); e.plot(z[:, 0], z[:, j], mk, c=col, **dots, label=l)
e.axhline(.5, c=O, lw=1, ls='--'); e.set(xlim=(-40, 2060), ylim=(.42, 1.12), xlabel='number of gates $m$', ylabel='correct outcomes $P(m)$'); e.legend(loc='upper right')
# (f) problem 10: the error against the lifetimes
z = np.array(R['budget']['curve']); x = np.linspace(1, 6, 200); g.plot(x, 30.8 / x + 25.2, '-', c=K); g.plot(z[:, 0], z[:, 1], 'o', c=O, **dots, label='longer lifetimes only'); g.plot(x, 30.8 / x, '-', c=K); g.plot(z[:, 0], z[:, 2], 's', c=B, **dots, label='and perfect control'); g.axhline(10, c=G, lw=1, ls='--', label='one in a thousand'); g.set(xlim=(.9, 6), ylim=(0, 88), xlabel='lifetimes, compared with 2014', ylabel='error in 10 000 gates'); g.legend(loc='upper right')
for q, l, u, w in zip(A.ravel(), 'abcdef', (.90, .90, .04, .90, .04, .04), (.06, .06, .90, .06, .90, .90)): q.text(u, w, f'({l})', transform=q.transAxes, va='bottom', ha='left', fontsize=11.5)
for x in ('pdf', 'png'): f.savefig(f'{OUT}/answers.{x}', dpi=250)
