"""figs.py: the figures of the notes of Lecture 4, drawn from the files written by the programs in sim/ (slope, cell, learn).
   python figs.py SIMDIR OUTDIR
Symbols are those of the notes: h, theta, f, u, q, E. Lines are theory, points are simulation."""
import json, sys, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
SIM, OUT = sys.argv[1], sys.argv[2]; B, O, G, K, P = '#0b5fa5', '#c4470f', '#17845a', '#222222', '#7a4fa3'; J = lambda n: json.load(open(f'{SIM}/{n}.json')); S, C, L = J('slope'), J('cell'), J('learn')
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'legend.frameon': False, 'legend.fontsize': 9.5, 'lines.linewidth': 1.6, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
PT = dict(mfc='white', mew=1.2, ms=5, ls='none')


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


# ---- error: the computer's difference against the step h, for f = sin near w = 1; lines: cost of a large step, cost of rounding
e = np.array([r for r in S['error'] if r[0] > 1e-14]); f, a = plt.subplots(figsize=(4.2, 3.4)); h = np.logspace(-14, 0, 100); u = 2.0 ** -53
a.loglog(h, np.sin(1.005) * h / 2, c=O, lw=1.2); a.loglog(h, np.cos(1.005) * h ** 2 / 6, c=B, lw=1.2); a.loglog(h, u * np.sin(1.005) / h, c=K, lw=1.2, ls='--')
a.loglog(e[:, 0], e[:, 1], 'o', c=O, label='one-sided', **PT); a.loglog(e[:, 0], e[:, 2], 's', c=B, label='two-sided', **PT)
a.text(2e-5, 4e-4, r"$|f''|\,h/2$", color=O, ha='right'); a.text(4e-3, 2e-8, r"$|f'''|\,h^2/6$", color=B); a.text(2e-14, 6e-9, 'rounding\n' + r'$\varepsilon|f|/h$', color=K, ha='left', va='top', fontsize=10)
a.set(xlabel='step $h$', ylabel='error of the derivative', xlim=(1e-14, 2), ylim=(1e-13, 3)); a.legend(loc='upper center'); save(f, 'error')
# ---- around: the slope in every direction
m = np.array(S['around']); t0 = np.arctan2(4, 2); d = np.degrees(m[:, 0] - t0) % 360; o = np.argsort(d); x = np.linspace(0, 360, 200); f, a = plt.subplots(figsize=(4.2, 3.1)); a.axhline(0, c='#999999', lw=.8); a.plot(x, np.sqrt(20) * np.cos(np.radians(x)), c=B, label=r'$|\nabla f|\cos\theta$'); a.plot(d[o], m[o, 1], 'o', c=O, label='measured', **PT)
a.set(xlabel=r'angle $\theta$ from the gradient (degrees)', ylabel=r'slope $D_{\mathbf{u}}f$', xlim=(0, 360), ylim=(-5.4, 5.4), xticks=range(0, 361, 90)); a.legend(loc='upper center'); save(f, 'around')
# ---- drift: how fast the crowd climbs, against the strength q of the sense
d = np.array(C['drift']); f, a = plt.subplots(figsize=(4.2, 3.1)); a.plot(d[:, 0], d[:, 3], c=B, label='theory, weak sense'); a.errorbar(d[:, 0], d[:, 1], d[:, 2], fmt='o', c=O, label='4000 cells', mfc='white', mew=1.2, ms=5, capsize=2); a.set(xlabel='strength of the sense $q$', ylabel=r'drift towards the food ($\mu$m/s)', xlim=(-.03, 1.05), ylim=(-.2, 6.6)); a.legend(loc='upper left'); save(f, 'drift')
# ---- down: the error of the neuron, against the gradient and by chance
x, y = np.array(L['down']), np.array(L['blind']); f, a = plt.subplots(figsize=(4.2, 3.2))
for z, c, k, n in ((x, B, 'o', 'against the gradient'), (y, O, 's', 'random directions')): a.loglog(z[1:, 0], z[1:, 1], c=c, lw=1.4); i = [j for j in range(1, len(z)) if z[j, 0] in (1, 2, 5, 10, 20, 50, 100, 200, 500, 1000)]; a.loglog(z[i, 0], z[i, 1], k, c=c, label=n, **PT)
a.set(xlabel='steps', ylabel='error $E$', xlim=(.9, 1150), ylim=(.09, 1.3)); a.set_yticks([.1, .2, .5, 1], ['0.1', '0.2', '0.5', '1']); a.yaxis.set_minor_formatter(matplotlib.ticker.NullFormatter()); a.legend(loc='lower left'); save(f, 'down')
