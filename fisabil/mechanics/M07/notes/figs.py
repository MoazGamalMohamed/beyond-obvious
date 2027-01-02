"""figs.py: the data figures of the notes of Lecture 7, drawn from the files that the simulation writes.
   python figs.py OUTDIR          (reads energy.json in OUTDIR)
Symbols are those of the notes: x, E, H, W, T, U, gamma, t. Every line comes from a program that knows forces and Newton's law only."""
import json, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
OUT = sys.argv[1]; D = json.load(open(f'{OUT}/energy.json')); B, O, G, K, P = '#0b5fa5', '#c4470f', '#17845a', '#222222', '#7a4fb5'
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True,
                     'ytick.right': True, 'xtick.minor.visible': True, 'ytick.minor.visible': True, 'xtick.major.size': 5, 'ytick.major.size': 5, 'xtick.minor.size': 2.5, 'ytick.minor.size': 2.5, 'legend.frameon': False, 'legend.fontsize': 9.5,
                     'legend.handlelength': 1.8, 'lines.linewidth': 1.5, 'lines.markersize': 4.2, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})


def frame(n, height, share=True, side='left', **k):
    f, a = plt.subplots(n, 1, figsize=(4.6, height), sharex=share, squeeze=False, **k); a = a[:, 0]
    for i, x in enumerate(a if n > 1 else []): x.text(.975 if side[i:i + 1] == 'r' else .018, .955, f'({"abc"[i]})', transform=x.transAxes, va='top', ha='right' if side[i:i + 1] == 'r' else 'left', fontsize=11.5)
    return f, a


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


Y = '#b8860b'

# 1. the bead on the hoop that a motor turns
S = D['hoop']; t = np.array(S['t']); f, (p,) = frame(1, 3.5); p.plot(t, S['E'], c=O, lw=2.6, label='energy $E$'); p.plot(t, np.array(S['W']) + S['E'][0], c=K, ls='--', lw=1.1, label='$W$ + first energy'); p.plot(t, S['H'], c=Y, lw=2, label='$H$'); p.set(xlim=(0, 2), ylim=(-4, 32), xlabel='$t$ (s)', ylabel='energy (mJ)'); p.legend(loc='upper center', ncol=3, columnspacing=1.1); save(f, 'hoop')

# 2. Voyager 2 at Jupiter: the record of NASA and the program
S = D['voyager']; f, (p,) = frame(1, 3.6); p.plot(S['day'], S['sun'], c=B, label='seen from the Sun'); p.plot(S['day'], S['jup'], c=O, ls='--', label='seen from Jupiter'); p.plot(S['simday'][::16], S['sim'][::16], 'o', c=K, mfc='none', ms=4.5, label="program, Newton's law"); p.set(xlim=(-60, 60), ylim=(0, 30), xlabel='days from the closest point', ylabel='speed (km/s)'); p.legend(loc='upper left'); save(f, 'voyager')

# 3. friction, 400 small oscillators, 6 small oscillators
S = D['damp']; t = np.array(S['t']); f, (p, q, r) = frame(3, 7.4, side='rrr'); f.subplots_adjust(hspace=.09); p.plot(t, S['x'], c=O, lw=2.8, label=r'friction $-\gamma v$'); p.plot(t, S['xb'], c=K, lw=1, ls='--', label='400 small masses, no friction'); p.set(ylim=(-1.15, 1.75), ylabel='$x$ (m)'); p.legend(loc='upper center', ncol=1)
q.plot(t, S['Eb'], c=O, label='large mass'); q.plot(t, S['Eo'], c=B, ls='--', label='small masses'); q.plot(t, np.array(S['Eb']) + S['Eo'], c=K, lw=2, label='sum'); q.set(ylim=(0, .64), ylabel='energy (J)'); q.legend(loc='center right'); r.plot(t, S['Ef'], c=O, label='large mass, with 6 small masses'); r.set(xlim=(0, 80), ylim=(0, .64), xlabel='$t$ (s)', ylabel='energy (J)'); r.legend(loc='upper center'); f.align_ylabels(); save(f, 'damp')

# 4. the satellite that comes down
S = D['sat']['quiet']; z = 210 - np.array(S['alt']); f, (p,) = frame(1, 3.5); p.plot(z, -np.array(S['U']), c=P, label='loss of potential energy $U$'); p.plot(z, S['T'], c=O, lw=2.6, label='gain of kinetic energy $T$'); p.plot(z, S['Q'], c=K, ls='--', lw=1.1, label='heat'); p.set(xlim=(0, 90), ylim=(0, 240), xlabel='way down from 210 km (km)', ylabel='energy (MJ)'); p.legend(loc='upper left'); save(f, 'sat')
