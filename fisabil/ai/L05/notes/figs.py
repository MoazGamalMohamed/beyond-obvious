"""figs.py: the figures of the notes of Lecture 5, drawn from the files written by the programs in sim/ (lorenz, learn).
   python figs.py SIMDIR OUTDIR
Symbols are those of the notes: n, z, t, delta, k. Lines are theory or our program, points are the paper or measurement."""
import json, sys, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
SIM, OUT = sys.argv[1], sys.argv[2]; B, O, G, K = '#0b5fa5', '#c4470f', '#17845a', '#222222'; J = lambda n: json.load(open(f'{SIM}/{n}.json')); L, N = J('lorenz'), J('learn')
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'legend.frameon': False, 'legend.fontsize': 9.5, 'lines.linewidth': 1.6, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
PT = dict(mfc='white', mew=1.2, ms=5, ls='none')


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


# ---- table: 10 z of our program (line) and of the table printed in 1963 (points)
T, S = np.array(L['table1']), np.array(L['S']); f, a = plt.subplots(figsize=(4.4, 3.2)); a.plot(np.arange(161), 10 * S[:161, 2], c=B, label='our program'); a.plot(T[:, 0], T[:, 3], 'o', c=O, label='Table 1 of 1963', **PT)
a.annotate('$n=105$:\n297 printed,\n287 computed', (105, 299), (92, 400), ha='center', fontsize=9.5, arrowprops=dict(arrowstyle='->', lw=.9)); a.set(xlabel='step $n$', ylabel='$10\\,z$', xlim=(0, 160), ylim=(0, 520)); a.legend(loc='lower right'); save(f, 'table')
# ---- grow: a small difference in the weather of three numbers: one pair, and the mean logarithm of 2000 pairs
D = np.array(L['D']); m = np.array(L['L']); f, a = plt.subplots(figsize=(4.4, 3.2)); t = np.arange(len(D)) * .01; a.semilogy(t, D, c=O, lw=1, label='typed with three decimals'); u = np.arange(0, 13, .1); a.semilogy(u, D[0] * np.exp(.906 * u), c=K, ls='--', label=r'$\delta_0\,\exp(0.906\,t)$')
tm = np.arange(len(m)) * .1; k = slice(0, 151, 10); a.semilogy(tm[k], 10 ** (m[k] - m[0]) * D[0], 's', c=B, label='mean of 2000 pairs', **PT); a.set(xlabel='time $t$', ylabel=r'difference $\delta$', xlim=(0, 16), ylim=(1e-4, 1e4)); a.legend(loc='upper left'); save(f, 'grow')
# ---- digits: time until two runs are apart against the number of decimals that were kept
H = np.array(L['H']); g = np.arange(1, 13); f, a = plt.subplots(figsize=(4.2, 3.1)); c = np.mean(H - np.log(10) / .906 * g); a.plot(g, c + np.log(10) / .906 * g, c=B, label=r'slope $\ln 10/0.906=2.54$'); a.plot(g, H, 'o', c=O, label='median of 2000 runs', **PT); a.set(xlabel='decimals kept $g$', ylabel='time until the runs part $t_{*}$', xlim=(0, 13), ylim=(0, 36)); a.legend(loc='upper left'); save(f, 'digits')
# ---- die: the same accident in the training of a neuron
f, a = plt.subplots(figsize=(4.4, 3.2)); x = np.arange(301)
for q, c, n in (('1', O, 'one decimal'), ('2', B, 'two decimals'), ('3', G, 'three decimals')): a.semilogy(x, N[q]['d'], c=c, label=n)
a.set(xlabel='steps after the accident $k$', ylabel=r'distance of the weights $|\mathbf{d}|$', xlim=(0, 300), ylim=(2e-3, 3)); a.legend(loc='upper right', ncol=1); save(f, 'die')
