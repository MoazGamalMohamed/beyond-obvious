"""figs.py: the figures of the notes of Lecture 9, drawn from the files written by flights.py, losses.py and digits.py.
   python figs.py SIMDIR OUTDIR
Symbols are those of the notes: T, y, p, s, L. Circles are data or counts, lines are formulas."""
import json, sys, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
SIM, OUT = sys.argv[1], sys.argv[2]; B, O, G, V = '#0b5fa5', '#c4470f', '#17845a', '#7a4fa3'; J = lambda n: json.load(open(f'{SIM}/{n}.json')); D, E, C = J('flights'), J('losses'), J('digits'); sig = lambda s: 1 / (1 + np.exp(-s))
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'legend.frameon': False, 'legend.fontsize': 9.5, 'lines.linewidth': 1.6, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
PT = dict(mfc='white', mew=1.2, ms=5.5)


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


# ---- flights: the 23 flights, the curve, all curves that the table allows, the straight line
f, a = plt.subplots(figsize=(4.8, 3.6)); t = np.linspace(-3, 30, 300); b = np.array(D['band']); w = D['newton']; T, y = np.array(D['T']), np.array(D['y'])
a.fill_between(b[:, 0], b[:, 1], b[:, 2], color=G, alpha=.2, lw=0, label='allowed by the table'); a.plot(t, sig(w['w'] * t + w['b']), c=G, label=r'$p=\sigma(wT+b)$'); a.plot(t, D['line']['w'] * t + D['line']['b'], '--', c=V, lw=1.1, label='least squares line')
n = {}
for x, k in zip(T, y): n[(x, k)] = n.get((x, k), -1) + 1; a.plot(x, k + (-.045 if k else .045) * n[(x, k)], 'o', c=O if k else B, **PT)
a.axvline(-.56, c='k', ls=':', lw=1.1); a.text(-.1, -.2, 'launch', fontsize=9.5); a.set(xlabel=r'joint temperature $T$ ($^\circ$C)', ylabel=r'damage $y$, probability $p$', xlim=(-3, 30), ylim=(-.3, 1.6)); a.legend(loc='upper right'); save(f, 'flights')
# ---- learning: the two losses from a start that is surely wrong
f, a = plt.subplots(figsize=(4.8, 3.4)); K = sorted((float(k), v['log'], v['square']) for k, v in E['stuck'].items()); K = np.array(K); s = np.linspace(-8.6, -1.6, 50); a.semilogy(s, np.exp(-s) / 2, '--', c=V, lw=1.1, label=r'$e^{-s_0}/2$'); a.semilogy(K[:, 0], K[:, 2], 'o', c=V, label='square', **PT); a.semilogy(K[:, 0], K[:, 1], 's', c=O, label=r'$-\ln p$', **PT)
a.set(xlabel=r'start $s_0$ (true answer $y=1$)', ylabel=r'steps until $p>0.9$', xlim=(-8.6, -1.6), ylim=(3, 4000)); a.legend(loc='upper right'); save(f, 'stuck')
# ---- calibration of the ten neurons on the 10000 new digits
f, a = plt.subplots(figsize=(3.9, 3.7)); c = np.array(C['cal']); e = np.sqrt(c[:, 4] * (1 - c[:, 4]) / c[:, 2]); a.plot([.3, 1], [.3, 1], '--', c='k', lw=1); a.errorbar(c[:, 3], c[:, 4], e, fmt='o', c=G, capsize=2.5, elinewidth=1, **PT); a.set(xlabel=r'largest probability $\hat p$', ylabel='fraction right', xlim=(.35, 1.03), ylim=(.35, 1.03)); save(f, 'cal')
