"""figs.py: the data figures of the notes of Lecture 4, drawn from the files that the simulation writes.
   python figs.py OUTDIR          (reads hoop.json in OUTDIR)
Symbols are those of the notes: t, theta, Omega, Omega_c, omega, N, T, U, U_eff, m, g, R. Lines are formulas, points are simulations."""
import json, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
OUT = sys.argv[1]; D = json.load(open(f'{OUT}/hoop.json')); B, O, G, K, P = '#0b5fa5', '#c4470f', '#17845a', '#222222', '#7a4fb5'
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True,
                     'ytick.right': True, 'xtick.minor.visible': True, 'ytick.minor.visible': True, 'xtick.major.size': 5, 'ytick.major.size': 5, 'xtick.minor.size': 2.5, 'ytick.minor.size': 2.5, 'legend.frameon': False, 'legend.fontsize': 9.5,
                     'legend.handlelength': 1.8, 'lines.linewidth': 1.5, 'lines.markersize': 4.2, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})


def frame(n, height, share=True, side='left', **k):
    f, a = plt.subplots(n, 1, figsize=(4.6, height), sharex=share, squeeze=False, **k); a = a[:, 0]
    for i, x in enumerate(a if n > 1 else []): x.text(.975 if side[i:i + 1] == 'r' else .018, .955, f'({"abc"[i]})', transform=x.transAxes, va='top', ha='right' if side[i:i + 1] == 'r' else 'left', fontsize=11.5)
    return f, a


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


g, R, m, WC = D['g'], D['R'], D['m'], D['WC']; M = D['motion']; dt, W = M['t'], M['W']; law = lambda u: np.degrees(np.arccos(np.minimum(1, 1 / u ** 2)))

# 1. one motion: angle, force of the wire, energy and work
th, nw, FN, wk, dE = (np.array(M[k]) for k in ('eq', 'newton', 'N', 'work', 'dE')); n = min(len(th), len(nw), round(2 / dt)); t = np.arange(n) * dt; v = np.gradient(th, dt)[:n]; th = th[:n]
N1 = m * R * v ** 2 + m * W * W * R * np.sin(th) ** 2 + m * g * np.cos(th); N2 = 2 * m * W * R * v * np.cos(th); k = slice(40, None, 50)
f, (p, q, w) = frame(3, 7.6, side='lll'); f.subplots_adjust(hspace=.07)
p.plot(t, th, c=B, label='equation for the angle'); p.plot(t[k], nw[:n][k], 'o', c=K, mfc='w', label="Newton's law"); p.set(ylabel=r'$\theta$ (rad)', ylim=(0, 2.6)); p.legend(loc='upper right', ncol=2, columnspacing=1.1)
q.plot(t, np.hypot(N1, N2) / (m * g), c=O, label=r'$N/mg$, formula'); q.plot(t[k], FN[:n][k], 'o', c=K, mfc='w', label="Newton's law"); q.set(ylabel='force of the wire / $mg$', ylim=(0, 5.8)); q.legend(loc='upper right', ncol=2, columnspacing=1.1)
w.plot(t, dE[:n], c=G, lw=3.4, alpha=.45, label='change of $T+U$'); w.plot(t, wk[:n], c=K, lw=1.1, label='work of the wire'); w.set(xlim=(0, 2), ylim=(-2, 33), xlabel='$t$ (s)', ylabel='energy (mJ)'); w.legend(loc='upper right', ncol=2, columnspacing=1.1); f.align_ylabels(); save(f, 'motion')
gap = np.abs(np.hypot(N1, N2) / (m * g) - FN[:n])[5:-5].max(); print('force of the wire, formula and program: largest difference %.2f weights' % gap); assert gap < .1

# 2. the effective potential energy
a = np.linspace(-110, 110, 500); f, (p,) = frame(1, 3.6)
for u, c, ls in ((.6, B, '-'), (1., K, '--'), (1.25, G, '-.'), (1.5, O, '-')):
    U = lambda x: -np.cos(np.radians(x)) - .5 * u * u * np.sin(np.radians(x)) ** 2; p.plot(a, U(a), c=c, ls=ls, label=r'$\Omega=%g\,\Omega_c$' % u if u != 1 else r'$\Omega=\Omega_c$'); z = law(u) if u > 1 else 0.; p.plot([z, -z], [U(z), U(-z)], 'o', c=c)
p.set(xlim=(-110, 110), ylim=(-1.5, .7), xlabel=r'$\theta$ (degrees)', ylabel=r'$U_\mathrm{eff}/mgR$'); p.legend(loc='upper center', ncol=2); save(f, 'valley')

# 3. the fork
s = D['rest']; u = np.array(s['u']); x = 1 + 2 * np.linspace(0, 1, 400) ** 2; f, (p,) = frame(1, 3.8); p.plot([0, 1], [0, 0], c=B, label='stable, formula'); p.plot(x, law(x), c=B); p.plot(x, -law(x), c=B); p.plot([1, 3], [0, 0], c=O, ls='--', label='not stable'); p.plot(u, np.degrees(s['th']), 'o', c=K, mfc='w', label="Newton's law")
p.set(xlim=(0, 3), ylim=(-95, 95), xlabel=r'$\Omega/\Omega_c$', ylabel=r'angle of rest $\theta$ (degrees)'); p.set_yticks([-90, -45, 0, 45, 90]); p.legend(loc='upper left'); save(f, 'fork')

# 4. small oscillations
s = D['osc']; x = np.linspace(0, 1, 300); y = 1 + np.linspace(0, 1, 300) ** 2; f, (p,) = frame(1, 3.4); p.plot(x, np.sqrt(1 - x * x), c=B, label='formula'); p.plot(y, y * np.sqrt(1 - 1 / y ** 4), c=B); p.plot(s['u'], np.array(s['om']) / WC, 'o', c=K, mfc='w', label="Newton's law"); p.set(xlim=(0, 2), ylim=(0, 2), xlabel=r'$\Omega/\Omega_c$', ylabel=r'$\omega/\Omega_c$'); p.legend(loc='upper left'); save(f, 'slow'); print('four figures written')
