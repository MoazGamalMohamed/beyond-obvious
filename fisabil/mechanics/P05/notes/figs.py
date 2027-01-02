"""figs.py: the five data figures of the written solutions of problem session 5, drawn from the file that sim/city.py writes.
   python figs.py OUTDIR          (reads city.json in OUTDIR)
Symbols are those of the notes: f, R, N, A, theta, rho, eta. Lines are formulas or smooth results of a simulation, points are simulations."""
import json, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
OUT = sys.argv[1]; D = json.load(open(f'{OUT}/city.json')); B, O, G, K, P = '#0b5fa5', '#c4470f', '#17845a', '#222222', '#7a4fb5'
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True,
                     'ytick.right': True, 'xtick.minor.visible': True, 'ytick.minor.visible': True, 'xtick.major.size': 5, 'ytick.major.size': 5, 'xtick.minor.size': 2.5, 'ytick.minor.size': 2.5, 'legend.frameon': False, 'legend.fontsize': 9.5,
                     'legend.handlelength': 1.8, 'lines.linewidth': 1.5, 'lines.markersize': 4.2, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})


def frame(height=3.0): return plt.subplots(figsize=(4.6, height))
def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


# 1. the wave in the cup against the number of steps per second
S = D['coffee']; f, p = frame(); p.plot(S['steps'], S['amp'], c=B, label='largest wave after 14 steps'); p.axvline(S['f'][1] / 2, c=O, ls='--', lw=1, label='$f_0/2$'); p.axvline(S['f'][1], c=G, ls=':', lw=1.2, label='$f_0$')
p.set(xlim=(1, 4.5), ylim=(0, 95), xlabel='steps per second', ylabel='height of the wave (mm)'); p.legend(loc='upper left'); save(f, 'coffee')

# 2. the washing machine: how far the drum swings while the speed grows
S = D['wash']; f, p = frame(); x = np.array(S['f']); p.plot(x, S['x_mm'], c=B, label='simulation'); p.axhline(.5 * .25 / 70 * 1e3, c=O, ls='--', lw=1, label='$mr/M$'); p.set(xlim=(0, 20), ylim=(0, 10), xlabel='$f$ (turns per second)', ylabel='$A$ (mm)'); p.legend(); save(f, 'wash')

# 3. the earthquake: bend of buildings of 2 to 40 floors
S = D['quake']; f, p = frame(); p.plot(S['N'], S['hard'], 'o-', c=B, label='tone stays'); p.plot(S['N'], S['soft'], 's-', c=O, label='cracked building gets softer'); p.axvspan(6, 15, color='#999999', alpha=.18, lw=0, label='most damage in 1985'); p.set(xlim=(0, 41), ylim=(0, 5), xlabel='$N$ (floors)', ylabel='largest bend (% of the height)'); p.legend(); save(f, 'quake')

# 4. the lamp without a wire
S = D['lamp']; f, p = frame(); r = np.linspace(0, 10.5, 300); s = np.sqrt(1 + r * r); p.plot(r, (s - 1) / (s + 1), c=B, label=r'$(\sqrt{1+\rho^2}-1)/(\sqrt{1+\rho^2}+1)$'); p.plot(S['U'], S['eff'], 'o', c=K, label="Newton's law"); p.plot(S['U40'], .4, 's', c=O, ms=6, label='lamp of 2007'); p.set(xlim=(0, 10.5), ylim=(0, 1), xlabel=r'$\rho$', ylabel=r'$\eta$'); p.legend(loc='lower right'); save(f, 'lamp')

# 5. the mirror: motion of the mirror over motion of the ground
S = D['mirror']; f, p = frame(3.3); x = 10 ** np.array(S['f']); p.loglog(x, 10 ** np.array(S['H1']), c=G, label='one pendulum'); p.loglog(x, 10 ** np.array(S['H4']), c=B, label='four pendulums'); w = np.array([5, 20.]); p.loglog(w, 2.2e-7 * (w / 10) ** -8, c=O, ls='--', lw=1, label='$f^{-8}$'); p.axvline(10, c='#999999', lw=.8, ls=':'); p.set(xlim=(.1, 20), ylim=(1e-10, 1e3), xlabel='$f$ (Hz)', ylabel='mirror / ground'); p.legend(loc='lower left'); save(f, 'mirror')
