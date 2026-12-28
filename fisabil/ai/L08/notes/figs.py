"""figs.py: the figures of the notes of Lecture 8, drawn from the files written by descent.py and edge.py.
   python figs.py SIMDIR OUTDIR
Symbols are those of the notes: w, b, eta, kappa, lambda_max. Circles are runs, dashed lines are formulas."""
import json, sys, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
SIM, OUT = sys.argv[1], sys.argv[2]; B, O, G, V = '#0b5fa5', '#c4470f', '#17845a', '#7a4fa3'; J = lambda n: json.load(open(f'{SIM}/{n}.json')); D, E = J('descent'), J('edge')
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'legend.frameon': False, 'legend.fontsize': 9.5, 'lines.linewidth': 1.6, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
PT = dict(mfc='white', mew=1.2, ms=5.5)


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


# ---- map: Hubble's loss and the two walkers
f, a = plt.subplots(figsize=(4.6, 3.9)); H, m = np.array(D['Mpc']['H']), np.array(D['Mpc']['best']); x, y = np.meshgrid(np.linspace(-700, 1600, 300), np.linspace(-1000, 900, 300)); d = np.stack([x - m[0], y - m[1]], -1)
a.contour(x, y, .5 * np.einsum('...i,ij,...j', d, H, d), levels=np.array([.02, .1, .25, .5, .9, 1.5, 2.5, 4]) * 1e6, colors='#9aa7ad', linewidths=.8)
for e, c in (('0.5', O), ('0.49', B)): p = np.array(D['eta_' + e]['path'])[:41]; a.plot(p[:, 0], p[:, 1], '-', c=c, lw=1, label=rf'$\eta={float(e):.2f}$')
a.plot(0, 0, 'o', c='k', label='start', **PT); a.plot(*m, 's', c=G, ms=7, label=r'bottom $\mathbf{w}^*$', zorder=5); a.set(xlabel='weight $w$ (km/s per Mpc)', ylabel='bias $b$ (km/s)', xlim=(-700, 1600), ylim=(-1000, 900)); a.legend(loc='upper right', frameon=True, framealpha=1, edgecolor='none'); save(f, 'map')
# ---- ball: steps against the condition number
f, a = plt.subplots(figsize=(4.6, 3.4)); K = np.array(D['ball']); k = np.logspace(.9, 3.6, 50); a.loglog(k, k * np.log(1000) / 2, '--', c=B, lw=1.1); a.loglog(k, k ** .5 * np.log(1000) / 2, '--', c=O, lw=1.1); a.loglog(K[:, 0], K[:, 1], 'o', c=B, label='gradient descent', **PT); a.loglog(K[:, 0], K[:, 2], 'o', c=O, label='with momentum', **PT)
a.set(xlabel=r'condition number $\kappa$', ylabel='steps', xlim=(8, 4000), ylim=(6, 2e4)); a.legend(loc='upper left'); save(f, 'ball')
# ---- edge: the largest curvature of a learning network
f, a = plt.subplots(figsize=(4.8, 3.6))
for (e, r), c in zip(E['runs'].items(), (G, B, O)): a.plot(np.arange(len(r['S'])) * E['every'], r['S'], c=c, lw=1.2, label=rf'$\eta={e}$'); a.axhline(2 / float(e), c=c, ls='--', lw=1)
a.set(xlabel='step', ylabel=r'largest curvature $\lambda_{\max}$', xlim=(0, 6000), ylim=(0, 12.5)); a.legend(loc='upper right', ncol=3, columnspacing=1.2, handlelength=1.5); save(f, 'edge')
