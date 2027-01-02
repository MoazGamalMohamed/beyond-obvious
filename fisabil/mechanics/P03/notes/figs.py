"""figs.py: the four data figures of the written solutions of problem session 3, drawn from the file that sim/station.py writes.
   python figs.py OUTDIR          (reads station.json in OUTDIR)
Symbols are those of the notes: t, x, z, T, E, Phi. Lines are formulas, points are simulations."""
import json, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
OUT = sys.argv[1]; D = json.load(open(f'{OUT}/station.json')); B, O, G, K, P = '#0b5fa5', '#c4470f', '#17845a', '#222222', '#7a4fb5'
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True,
                     'ytick.right': True, 'xtick.minor.visible': True, 'ytick.minor.visible': True, 'xtick.major.size': 5, 'ytick.major.size': 5, 'xtick.minor.size': 2.5, 'ytick.minor.size': 2.5, 'legend.frameon': False, 'legend.fontsize': 9.5,
                     'legend.handlelength': 1.8, 'lines.linewidth': 1.5, 'lines.markersize': 4.2, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})


def frame(height=3.3): return plt.subplots(figsize=(4.6, height))
def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


# 1. the ball as it is seen from the station
S = D['toss']; f, p = frame(); a = np.linspace(0, 2 * np.pi, 400); n = 2 * np.pi / S['T']; p.plot(2 * (1 - np.cos(a)) / n / 1e3, -np.sin(a) / n / 1e3, c=B, label='Eq. (13)'); p.plot(np.array(S['x'])[::4] / 1e3, np.array(S['z'])[::4] / 1e3, 'o', c=K, label="Newton's law"); p.plot(0, 0, 's', c=O, ms=8, label='station')
p.set(xlim=(-.5, 4), ylim=(-1.1, 1.75), xlabel='$x$ (km), ahead', ylabel='$z$ (km), up'); p.legend(loc='upper right', ncol=1); save(f, 'toss')

# 2. the docking: three dampings
S = D['dock']; t = np.array(S['t']); f, p = frame()
for k, c, l in (('low', O, r'$\gamma=0.1\,\gamma_c$'), ('crit', G, r'$\gamma=\gamma_c$'), ('high', B, r'$\gamma=5\,\gamma_c$')): p.plot(t, S[k], c=c, label=l)
p.axhline(0, c='#999999', lw=.8); p.set(xlim=(0, 20), ylim=(-75, 100), xlabel='$t$ (s)', ylabel='$x$ (mm)'); p.legend(loc='upper right'); save(f, 'dock')

# 3. three hundred stars that lose energy
S = D['star']; f, p = frame(); p.plot(S['t'], S['T'], c=O, label='$T$'); p.plot(S['t'], S['E'], c=B, label='$E$'); p.plot(S['t'], -np.array(S['E']), c=K, ls='--', lw=1, label='$-E$'); p.axhline(0, c='#999999', lw=.8); p.set(xlim=(0, 60), ylim=(-2, 2), xlabel='time', ylabel='energy'); p.legend(loc='lower left'); save(f, 'star')

# 4. the gold ring: the share that comes out, against the flux
S = D['ring']; f, p = frame(3.0); p.plot(S['phi'], S['T'], c=B); [p.axvline(v, c='#999999', lw=.8, ls='--') for v in (1, 2)]; p.set(xlim=(0, 3), ylim=(0, 1.05), xlabel=r'$\Phi\,/\,(h/e)$', ylabel='transmitted share'); save(f, 'ring')
