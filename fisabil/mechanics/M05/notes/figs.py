"""figs.py: the data figures of the notes of Lecture 5, drawn from the files that the simulation writes.
   python figs.py OUTDIR          (reads force.json in OUTDIR)
Symbols are those of the notes: theta, v_0, R, m, g, N (the multiplier lambda), alpha, mu, x, y, omega. Lines are formulas, points are simulations."""
import json, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
OUT = sys.argv[1]; D = json.load(open(f'{OUT}/force.json')); B, O, G, K, P = '#0b5fa5', '#c4470f', '#17845a', '#222222', '#7a4fb5'
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True,
                     'ytick.right': True, 'xtick.minor.visible': True, 'ytick.minor.visible': True, 'xtick.major.size': 5, 'ytick.major.size': 5, 'xtick.minor.size': 2.5, 'ytick.minor.size': 2.5, 'legend.frameon': False, 'legend.fontsize': 9.5,
                     'legend.handlelength': 1.8, 'lines.linewidth': 1.5, 'lines.markersize': 4.2, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})


def frame(n, height, share=True, side='left', **k):
    f, a = plt.subplots(n, 1, figsize=(4.6, height), sharex=share, squeeze=False, **k); a = a[:, 0]
    for i, x in enumerate(a if n > 1 else []): x.text(.975 if side[i:i + 1] == 'r' else .018, .955, f'({"abc"[i]})', transform=x.transAxes, va='top', ha='right' if side[i:i + 1] == 'r' else 'left', fontsize=11.5)
    return f, a


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


DG, g = 180 / np.pi, 10.

# 1. the skier: force of the surface, angle of leaving
S = D['skier']; a = np.linspace(0, 65, 300); f, (p, q) = frame(2, 6.2, share=False, side='rr'); f.subplots_adjust(hspace=.32); law = 3 * np.cos(a / DG) - 2
p.plot(a[law > 0], law[law > 0], c=B, label=r'$\lambda/mg=3\cos\theta-2$'); p.plot(a[law <= 0], law[law <= 0], c=B, ls=':', lw=1.1); p.plot(np.degrees(S['th'])[::2], S['N'][::2], 'o', c=K, mfc='w', label="Newton's law"); p.axhline(0, c=K, lw=.7); p.set(xlim=(0, 60), ylim=(-.5, 1.1), xlabel=r'$\theta$ (degrees)', ylabel=r'force of the surface / $mg$'); p.legend(loc='lower left')
v = np.linspace(0, 10, 300); q.plot(v, np.degrees(np.arccos(np.minimum(1, 2 / 3 + v ** 2 / (3 * g * 10)))), c=B, label='formula'); q.plot(S['v0'], S['leave'], 'o', c=K, mfc='w', label="Newton's law"); q.set(xlim=(0, 10), ylim=(0, 60), xlabel='$v_0$ (m/s)', ylabel=r'angle of leaving $\theta$ (degrees)'); q.legend(loc='lower left'); f.align_ylabels(); save(f, 'skier')

# 2. friction that is needed and friction that the surface can give
S = D['slip']; a = np.linspace(0, 65, 300); mu = .3; f, (p,) = frame(1, 3.5); p.plot(a, 2 / 7 * np.sin(a / DG), c=O, label='needed for rolling'); p.plot(a, mu * np.cos(a / DG), c=G, ls='--', label=r'largest possible, $\mu\cos\alpha$'); p.plot(S['al'], np.array(S['F']) / g, 'o', c=K, mfc='w', label='program')
p.axvline(np.degrees(np.arctan(3.5 * mu)), c=K, lw=.8, ls=':'); p.set(xlim=(0, 65), ylim=(0, .36), xlabel=r'$\alpha$ (degrees)', ylabel=r'friction / $mg$'); p.legend(loc='upper left', ncol=2, columnspacing=1.1); save(f, 'slip')

# 3. the path of the skate; x points down the slope
S = D['blade']; P = np.array(S['p']); h = S['h']; u = np.linspace(0, 2 * np.pi * 2, 600); f, (p,) = frame(1, 2.5); p.plot(h * (u - .5 * np.sin(2 * u)), h * np.sin(u) ** 2, c=B, label='cycloid'); p.plot(P[::9, 1], P[::9, 0], 'o', c=K, mfc='w', label='program'); p.axhline(0, c=K, lw=.7, ls='--')
p.set(xlim=(-.05, 2.8), ylim=(.42, -.17), xlabel='$y$ (m)', ylabel='$x$ (m), down the slope'); p.legend(loc='upper center', ncol=2); save(f, 'blade')
