"""figs.py: the eight data figures of the written solutions of problem session 6, drawn from the file that sim/hospital.py writes.
   python figs.py OUTDIR          (reads hospital.json in OUTDIR)
Symbols are those of the notes: v, V_0, L, f, mu, c, Z, omega, u_n. Lines are formulas or smooth results of a simulation, points are simulations."""
import json, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
OUT = sys.argv[1]; D = json.load(open(f'{OUT}/hospital.json')); B, O, G, K, P = '#0b5fa5', '#c4470f', '#17845a', '#222222', '#7a4fb5'
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True,
                     'ytick.right': True, 'xtick.minor.visible': True, 'ytick.minor.visible': True, 'xtick.major.size': 5, 'ytick.major.size': 5, 'xtick.minor.size': 2.5, 'ytick.minor.size': 2.5, 'legend.frameon': False, 'legend.fontsize': 9.5,
                     'legend.handlelength': 1.8, 'lines.linewidth': 1.5, 'lines.markersize': 4.2, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})


def frame(height=3.0, rows=1): return plt.subplots(rows, 1, figsize=(4.6, height))
def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


# 1. the pendulum on the saw: where it waits against the speed of the blade
S = D['saw']; f, p = frame(); v = np.linspace(.5, 4.1, 400); p.plot(v, np.degrees(np.arccos(np.clip(2 * 9.81 * .1 / v ** 2, 0, 1))), c=B, label=r'$\cos\theta=2gl/v^2$'); p.plot(S['v'], S['deg'], 'o', c=K, label="Newton's law"); p.axvline((2 * 9.81 * .1) ** .5, c=O, ls='--', lw=1, label=r'$v=\sqrt{2gl}$')
p.set(xlim=(.5, 4.1), ylim=(-4, 94), xlabel='$v$ (m/s)', ylabel=r'$\theta$ (degrees)'); p.legend(loc='lower right'); save(f, 'saw')

# 2. the scale for molecules: number of ions that leave while the voltage rises
S = D['ions']; f, p = frame(); b = np.array(S['bins']); w = b[1] - b[0]; p.bar(b[:-1] + w / 2, S['phe'], w, color=B, label='$m=166$'); p.bar(b[:-1] + w / 2, S['tyr'], w, color=O, label='$m=182$'); top = max(S['phe'] + S['tyr']); p.axvline(S['V'][0] * 182 / 166, c=K, ls='--', lw=1, label=r'$V_{166}\times182/166$')
p.set(xlim=(720, 900), ylim=(0, 1.35 * top), xlabel='$V_0$ (V)', ylabel='ions that leave'); p.legend(loc='upper left'); save(f, 'ions')

# 3. the row of lenses: a) the step from pair to pair, b) the width of the beam
S = D['beam']; f, (p, q) = frame(4.9, 2); x = np.linspace(0, 1, 300); p.plot(x, np.degrees(2 * np.arcsin(x)), c=B, label=r'$\sin(\mu/2)=L/2f$'); p.plot(S['s'][::3], S['mu'][::3], 'o', c=K, label='rays'); p.set(xlim=(0, 1.05), ylim=(0, 185), ylabel=r'$\mu$ (degrees)'); p.axvline(1, c=O, ls='--', lw=1); p.legend(loc='upper left'); p.text(.03, .5, 'a)', transform=p.transAxes)
x = np.linspace(.18, .98, 400); q.plot(x, np.sqrt((1 + x) / (1 - x)) / x, c=B, label=r'$\beta/L$, equation'); q.plot(S['sw'][::9], S['width'][::9], 'o', c=K, label='rays'); q.axvline((5 ** .5 - 1) / 2, c=G, ls=':', lw=1.3, label='$L/2f=0.62$'); q.axvline(1, c=O, ls='--', lw=1); q.set(xlim=(0, 1.05), ylim=(0, 17), xlabel='$L/2f$', ylabel=r'$\beta/L$'); q.legend(loc='upper left', ncol=3, columnspacing=1, handlelength=1.3); q.text(.03, .1, 'b)', transform=q.transAxes); f.align_ylabels(); save(f, 'beam')

# 4. the pulse at two places of the aorta
S = D['pulse']; f, p = frame(); t = np.array(S['t']) * 1e3; y, o = np.array(S['y']), np.array(S['o']); p.plot(t, y[:, 0], c=K, lw=1.1, label='near the heart'); p.plot(t, o[:, 1], c=O, label='0.5 m further, $c=11$ m/s'); p.plot(t, y[:, 1], c=B, label='0.5 m further, $c=6.2$ m/s'); p.set(xlim=(0, 280), ylim=(-.05, 1.55), xlabel='$t$ (ms)', ylabel='pressure / largest'); p.legend(loc='upper right'); save(f, 'pulse')

# 5. the share that turns back at a joint
S = D['gel']; f, p = frame(); z = np.logspace(-3, 3, 400); p.semilogx(z, ((1 - z) / (1 + z)) ** 2, c=B, label=r'$\left(\frac{Z_1-Z_2}{Z_1+Z_2}\right)^2$'); p.semilogx(S['Z'], S['R'], 'o', c=K, label="Newton's law"); p.set(xlim=(1e-3, 1e3), ylim=(-.03, 1.03), xlabel='$Z_2/Z_1$', ylabel='$R$'); p.legend(loc='lower left'); save(f, 'gel')

# 6. the coat of the crystal
S = D['coat']; f, p = frame(); p.plot(S['x'], S['bare'], c=O, label='no layer'); p.plot(S['x'], S['wrong'], c=P, label='$Z=3$'); p.plot(S['x'], S['R'], c=B, label=r'$Z=\sqrt{Z_1Z_2}$'); p.plot(S['x'], S['rule'], c=K, ls=':', lw=1.3, label='equation'); p.set(xlim=(.2, 2), ylim=(0, 1.3), xlabel='$f/f_{1/4}$', ylabel='$R$'); p.legend(loc='upper center', ncol=2); save(f, 'coat')

# 7. the quiet wall
S = D['wall']; f, p = frame(); n = np.arange(6); p.semilogy(n, .25 ** n, c=B, label='$4^{-n}$'); p.semilogy(n, S['amp'][:6], 'o', c=K, label=r'$\omega=1.25\times2\omega_0$'); p.semilogy(n, S['low'][:6], 's', c=G, label=r'$\omega=0.5\times2\omega_0$'); p.semilogy([1], [S['one']], 'D', c=O, label='five plates in one'); p.set(xlim=(-.2, 5.3), ylim=(4e-4, 3), xlabel='$n$ (plate)', ylabel='$|u_n/u_0|$'); p.legend(loc='lower left'); save(f, 'wall')

# 8. the strip in the ear: how far every place swings
S = D['ear']; f, p = frame(); C = ['#7a1f1f', O, '#c99700', G, B, P]
for k, e, c in zip(S['f'], S['env'], C): p.plot(S['x'], e, c=c, label='%g' % k)
p.set(xlim=(0, 35), ylim=(0, 1.55), xlabel='$x$ (mm from the entrance)', ylabel='swing / largest'); p.legend(title='$f$ (Hz)', title_fontsize=9.5, loc='upper center', ncol=3, fontsize=9); save(f, 'ear')
