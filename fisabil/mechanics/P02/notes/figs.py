"""figs.py: the four data figures of the written solutions of problem session 2, drawn from the file that sim/workshop.py writes.
   python figs.py OUTDIR          (reads workshop.json in OUTDIR)
Symbols are those of the notes: t, x, a, Omega, theta, N, alpha, s, d, rho. Lines are formulas, points are simulations."""
import json, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from scipy.optimize import brentq
OUT = sys.argv[1]; D = json.load(open(f'{OUT}/workshop.json')); B, O, G, K, P = '#0b5fa5', '#c4470f', '#17845a', '#222222', '#7a4fb5'; g = 10.
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True,
                     'ytick.right': True, 'xtick.minor.visible': True, 'ytick.minor.visible': True, 'xtick.major.size': 5, 'ytick.major.size': 5, 'xtick.minor.size': 2.5, 'ytick.minor.size': 2.5, 'legend.frameon': False, 'legend.fontsize': 9.5,
                     'legend.handlelength': 1.8, 'lines.linewidth': 1.5, 'lines.markersize': 4.2, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})


def frame(height=3.3): return plt.subplots(figsize=(4.6, height))
def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


# 1. the turning wire: three beads for three speeds
f, p = frame()
for k, c, n in (('fast', O, r'$\Omega=1.1\,\sqrt{g/a}$'), ('same', G, r'$\Omega=\sqrt{g/a}$'), ('slow', B, r'$\Omega=0.9\,\sqrt{g/a}$')):
    t, x = np.array(D['bucket'][k]['t']), np.array(D['bucket'][k]['x'])
    for i in range(3): p.plot(t, x[:, i] if x.shape[0] == len(t) else x[i], c=c, label=n if i == 0 else None)
p.set(xlim=(0, None), ylim=(-.9, 2.4), xlabel='$t$ (s)', ylabel='$x$ (m)'); p.legend(loc='upper left'); save(f, 'bucket')

# 2. the chairs: with the arm and without it
C = D['chairs']; d, l = 3., 4.; f, p = frame(3.5); u = np.linspace(.01, 2.2, 400); th = lambda O_, d: brentq(lambda y: np.tan(y) - O_ ** 2 * (d + l * np.sin(y)) / g, 1e-9 if d else 1e-4, np.pi / 2 - 1e-9)
p.plot(u, [np.degrees(th(v, d)) for v in u], c=G, label='$d=3$ m'); w = np.linspace(C['Oc'], 2.2, 300); p.plot(np.r_[0, w], np.r_[0, np.degrees(np.arccos(np.clip(g / l / w ** 2, -1, 1)))], c=B, label='$d=0$')
p.plot(C['O'], C['arm'], 'o', c=K, label="Newton's law"); p.plot(C['O'], C['bare'], 'o', c=K, mfc='w'); p.set(xlim=(0, 2.25), ylim=(0, 90), xlabel=r'$\Omega$ (rad/s)', ylabel=r'$\theta$ (deg)'); p.legend(loc='upper left'); save(f, 'chairs')

# 3. the ladder: the force of the wall
L = D['ladder']; a = np.linspace(20, 90, 400); c0, c, s = np.cos(np.radians(20)), np.cos(np.radians(a)), np.sin(np.radians(a)); F = .75 * s * (3 * c - 2 * c0); e = np.degrees(np.arccos(2 / 3 * c0)); f, p = frame()
p.plot(a[a <= e], F[a <= e], c=O, label=r'$\lambda/mg=\frac{3}{4}\,\sin\theta\,(3\cos\theta-2\cos\theta_0)$'); p.plot(L['deg'], np.maximum(L['N'], 0), 'o', c=K, label="Newton's law, wall pushes only"); p.axvline(e, c='#999999', lw=.8, ls='--')
p.set(xlim=(19, 78), ylim=(-.01, .42), xlabel=r'$\theta$ (deg)', ylabel=r'$\lambda/mg$'); p.legend(loc='upper right'); save(f, 'ladder')

# 4. the truck: the move to the side against the room
Q = D['park']; x = np.linspace(0, 4, 200); f, p = frame(); p.plot(x, x * x / 20, c=B, label=r'$s=d^{\,2}/4\rho$'); p.plot(x, 10 * (1 - np.sqrt(1 - x * x / 100)), c=O, ls='--', label=r'$s=2\rho\,(1-\cos\beta)$'); p.plot(Q['room'], Q['gain'], 'o', c=K, label='small steps of the truck'); p.set(xlim=(0, 4), ylim=(0, .9), xlabel='$d$ (m)', ylabel='$s$ (m)'); p.legend(loc='upper left'); save(f, 'truck'); print('four figures written')
