"""figs.py: the data figures of the notes of Lecture 6, drawn from the files that the simulation writes.
   python figs.py OUTDIR          (reads noether.json in OUTDIR)
Symbols are those of the notes: p, E, ell, c, C, a, t. Every line comes from a program that knows forces and Newton's law only."""
import json, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
OUT = sys.argv[1]; D = json.load(open(f'{OUT}/noether.json')); B, O, G, K, P = '#0b5fa5', '#c4470f', '#17845a', '#222222', '#7a4fb5'
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True,
                     'ytick.right': True, 'xtick.minor.visible': True, 'ytick.minor.visible': True, 'xtick.major.size': 5, 'ytick.major.size': 5, 'xtick.minor.size': 2.5, 'ytick.minor.size': 2.5, 'legend.frameon': False, 'legend.fontsize': 9.5,
                     'legend.handlelength': 1.8, 'lines.linewidth': 1.5, 'lines.markersize': 4.2, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})


def frame(n, height, share=True, side='left', **k):
    f, a = plt.subplots(n, 1, figsize=(4.6, height), sharex=share, squeeze=False, **k); a = a[:, 0]
    for i, x in enumerate(a if n > 1 else []): x.text(.975 if side[i:i + 1] == 'r' else .018, .955, f'({"abc"[i]})', transform=x.transAxes, va='top', ha='right' if side[i:i + 1] == 'r' else 'left', fontsize=11.5)
    return f, a


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


Y = '#b8860b'

# 1. two pucks and a spring that rubs inside: the sum of the momenta, the energy
S = D['pucks']; t = np.array(S['t']); f, (p, q) = frame(2, 5.2); f.subplots_adjust(hspace=.08); p.plot(t, S['p1'], c=O, label='$p_1$'); p.plot(t, S['p2'], c=B, ls='--', label='$p_2$'); p.plot(t, S['p'], c=K, lw=2, label='$p_1+p_2$'); p.set(ylim=(-.5, 2.5), ylabel='momentum (kg m/s)'); p.legend(loc='upper right', ncol=3, columnspacing=1.1)
q.plot(t, S['E'], c=G); q.set(xlim=(0, 8), ylim=(0, 1.5), xlabel='$t$ (s)', ylabel='energy $E$ (J)'); f.align_ylabels(); save(f, 'pucks')

# 2. the particle near the screw
S = D['screw']; t = np.array(S['t']); f, (p,) = frame(1, 3.6); p.plot(t, S['lz'], c=B, label=r'$\ell$'); p.plot(t, S['c'] * np.array(S['pz']), c=G, ls='--', label='$c\\,p_z$'); p.plot(t, S['C'], c=K, lw=2, label=r'$\ell+c\,p_z$'); p.set(xlim=(0, 18), ylim=(-.5, 1.9), xlabel='$t$', ylabel='angular momentum (units of the program)'); p.legend(loc='upper right', ncol=3, columnspacing=1.1); save(f, 'screw')

# 3. the small world: shares of the angular momentum, distance, energy
S = D['world']; t = np.array(S['t']); sm = lambda a, n=41: np.convolve(np.pad(a, n // 2, mode='edge'), np.ones(n) / n, 'valid'); z = t > 3; f, (p, q) = frame(2, 5.4, side='lr'); f.subplots_adjust(hspace=.08); p.plot(t, sm(S['spin']), c=B, label=r'planet, $\ell_1$'); p.plot(t, sm(S['orb']), c=O, ls='--', label=r'moon, $\ell_2$'); p.plot(t, S['sum'], c=K, lw=2, label=r'$\ell_1+\ell_2$'); p.set(ylim=(0, 1.45), ylabel='angular momentum'); p.legend(loc='upper right', ncol=3, columnspacing=1., handlelength=1.5)
q.plot(t, sm(S['r']) / sm(S['r'])[0], c=O, ls='--', label='distance $a$'); q.plot(t, np.array(S['E']) / S['E'][0], c=G, label='energy $E$'); q.set(xlim=(0, 60), ylim=(0, 1.9), xlabel='$t$ (months of the start)', ylabel='value / value at the start'); q.legend(loc='lower left', ncol=2); f.align_ylabels(); save(f, 'world')
