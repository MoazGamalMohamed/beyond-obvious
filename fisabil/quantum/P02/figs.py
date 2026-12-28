"""figs.py check.json OUTDIR: one figure with six of the ten tests: the formula of our solution as a line, the program of sim/check.py as points.
Symbols are those of the video: C, E_x, E_z, phi, N, t, P, theta, E, delta, S."""
import json, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
R, OUT = json.load(open(sys.argv[1])), sys.argv[2]; B, O, G, V, K = '#0b5fa5', '#c4470f', '#17845a', '#6b3fa0', '#222222'
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'xtick.major.size': 5, 'ytick.major.size': 5, 'legend.frameon': False, 'legend.fontsize': 9.5, 'legend.handlelength': 1.7, 'lines.linewidth': 1.4, 'lines.markersize': 4.6, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
f, A = plt.subplots(3, 2, figsize=(7.4, 8.6)); f.subplots_adjust(wspace=.30, hspace=.30); (a, b), (c, d), (e, g) = A; dots = dict(ls='none', mfc='none', mew=1.2)
# (a) problem 2: the witness reads the amount of entanglement
x, y = np.array(R['witness']['curve']).T; a.plot([0, 1], [1, 2], '-', c=K, label=r'$1+C$'); a.plot(x, y, 'o', c=B, **dots, label='outcomes drawn by lot'); a.axhline(1, c=O, lw=1, ls='--', label='limit without entanglement'); a.set(xlim=(0, 1.02), ylim=(.9, 2.72), yticks=(1, 1.5, 2), xlabel='$C$', ylabel='$E_z+E_x$'); a.legend(loc='upper right')
# (b) problem 4: the fringe with accidental pairs, the whole setup and the setup that loses half of the real pairs
q = R['chance']; u = np.linspace(0, 360, 300); acc = 2 * 39500 ** 2 * .55e-9 * 30 / 2
for k, N, col, m, l in (('all', 215, B, 'o', 'first experiment'), ('half', 107.5, G, 's', 'half of the real pairs')): b.plot(u, N * (1 + .955 * np.cos(np.radians(u))) + acc, '-', c=K, label='formula' if k == 'all' else None); b.plot(np.degrees(q['phase']), q['fringe'][k], m, c=col, **dots, label=l)
b.axhline(acc, c=O, lw=1, ls='--', label='accidental pairs'); b.set(xlim=(0, 360), ylim=(0, 690), xticks=(0, 90, 180, 270, 360), yticks=(0, 200, 400), xlabel=r'$\varphi$ (degrees)', ylabel='pairs in 30 s'); b.legend(loc='upper right', ncol=1)
# (c) problem 5: the second qubit during the slow pulse
F = np.array(R['gate']['film_slow']); t = np.linspace(0, 3 ** .5 / 2, 300); O1 = 1 / 3 ** .5; c.plot(1e3 * t, np.sin(np.pi * O1 * t) ** 2, '-', c=K, label='formula'); c.plot(1e3 * t, (O1 ** 2 / (O1 ** 2 + 1)) * np.sin(np.pi * np.hypot(O1, 1) * t) ** 2, '-', c=K); j = np.linspace(0, len(F) - 1, 18).astype(int)
c.plot(1e3 * F[j, 0], F[j, 2], 'o', c=B, **dots, label='first qubit 1'); c.plot(1e3 * F[j, 0], F[j, 1], 's', c=O, **dots, label='first qubit 0'); c.set(xlim=(0, 880), ylim=(-.03, 1.55), yticks=(0, .5, 1), xlabel='$t$ (ns)', ylabel='$P$(second has flipped)'); c.legend(loc='upper left', bbox_to_anchor=(.09, 1.0))
# (d) problem 7: the two lists of the quantum eraser
r = R['eraser']; h = np.degrees(r['phase']); d.plot(u, .5 + .5 * np.cos(np.radians(u)), '-', c=K, label='formula'); d.plot(u, .5 - .5 * np.cos(np.radians(u)), '-', c=K); d.axhline(.5, c=K, lw=1.4)
for k, col, m, l in (('yes', B, 'o', 'list 0'), ('no', O, 's', 'list 1'), ('all', G, '^', 'all outcomes')): d.plot(h, r[k], m, c=col, ms=4, **dots, label=l)
d.set(xlim=(0, 360), ylim=(-.03, 1.55), xticks=(0, 90, 180, 270, 360), yticks=(0, .5, 1), xlabel=r'$\varphi$ (degrees)', ylabel='$P$(outcomes agree)'); d.legend(loc='upper right', ncol=2, columnspacing=1.)
# (e) problem 8: the straight line of the cheating device and the cosine of the Bell pair
v = np.linspace(0, 180, 200); e.plot(v, 1 - v / 90, '-', c=K, label=r'$1-2\theta/180^\circ$'); e.plot(v, np.cos(np.radians(v)), '--', c=G, label=r'Bell pair: $\cos\theta$'); e.plot(R['line']['theta'], R['line']['E'], 'o', c=B, **dots, label='cheating device'); e.set(xlim=(0, 180), ylim=(-1.05, 1.9), xticks=(0, 45, 90, 135, 180), yticks=(-1, 0, 1), xlabel=r'$\theta$ (degrees)', ylabel='$E$'); e.legend(loc='upper right')
# (f) problem 9: S when both directions of one station are wrong by the angle delta
w = np.linspace(-45, 45, 200); s = np.array(R['trials']['S']); g.plot(w, 2 * 2 ** .5 * np.cos(np.radians(w)), '-', c=K, label=r'$2\sqrt{2}\,\cos\delta$'); g.plot(*s.T, 'o', c=B, **dots, label='outcomes drawn by lot'); g.axhline(2, c=O, lw=1, ls='--', label='limit of the cards'); g.set(xlim=(-47, 47), ylim=(1.85, 3.5), xticks=(-45, 0, 45), yticks=(2, 2.5, 3), xlabel=r'$\delta$ (degrees)', ylabel='$S$'); g.legend(loc='upper right')
for q, l in zip(A.ravel(), 'abcdef'): q.text(.02, .965, f'({l})', transform=q.transAxes, va='top', ha='left', fontsize=11.5)
for x in ('pdf', 'png'): f.savefig(f'{OUT}/answers.{x}', dpi=250)
