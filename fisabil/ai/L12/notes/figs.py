"""figs.py: the figures of the notes of Lecture 12, drawn from the files written by digits.py, price.py and fade.py.
   python figs.py SIMDIR OUTDIR
Symbols are those of the notes: L, delta_l, l, n, sigma. Circles and squares are measured or computed, lines are formulas or guides."""
import json, sys, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
SIM, OUT = sys.argv[1], sys.argv[2]; B, O, G, V = '#0b5fa5', '#c4470f', '#17845a', '#7a4fa3'; J = lambda n: json.load(open(f'{SIM}/{n}.json')); D, P, F = J('digits'), J('price'), J('fade')
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'legend.frameon': False, 'legend.fontsize': 9.5, 'lines.linewidth': 1.6, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
PT = dict(mfc='white', mew=1.2, ms=5.5)


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


# ---- pairs: slope by the definition against slope by the walk back
f, a = plt.subplots(figsize=(4.3, 4.1)); Q = 100 * np.array(D['pairs']); r = 100 * D['pmax']; a.plot([-r, r], [-r, r], c=O, lw=1.1, label='equal'); a.plot(Q[:, 0], Q[:, 1], 'o', c=B, label='260 weights', **{**PT, 'ms': 4.5})
a.set(xlabel=r'slope by the definition ($10^{-2}$)', ylabel=r'slope by backpropagation ($10^{-2}$)', xlim=(-r, r), ylim=(-r, r), aspect='equal'); a.legend(loc='upper left'); save(f, 'pairs')
# ---- price of all slopes
f, a = plt.subplots(figsize=(4.8, 3.3)); a.semilogx([p['parameters'] for p in P], [p['ratio'] for p in P], 'o', c=B, label='measured', **PT); a.axhline(3, c=O, ls=':', lw=1.3); a.text(5.2e3, 3.12, 'multiplications counted: 3', fontsize=9.5)
a.set(xlabel=r'number of weights and biases', ylabel='time (loss and all slopes) / time (loss)', xlim=(4.5e3, 3e6), ylim=(0, 5)); a.yaxis.label.set_size(10); a.legend(loc='lower right'); save(f, 'price')
# ---- run
f, a = plt.subplots(figsize=(4.8, 3.3)); R = np.array(D['run']); a.loglog(R[1:, 0], 100 * R[1:, 1], c=B); a.set(xlabel='step', ylabel='error on new digits (%)', xlim=(1, 1000), ylim=(2, 100)); a.set_yticks([2, 5, 10, 20, 50, 100]); a.yaxis.set_major_formatter(matplotlib.ticker.ScalarFormatter()); a.yaxis.set_minor_formatter(matplotlib.ticker.NullFormatter()); save(f, 'run')
# ---- fade
f, a = plt.subplots(figsize=(4.8, 3.3)); l = np.arange(1, 11); a.semilogy(l, F['relu'][:10], 's-', c=V, lw=1.1, label='rectifier', **PT); a.semilogy(l, F['sigmoid'][:10], 'o-', c=B, lw=1.1, label=r'$\sigma$', **PT)
a.set(xlabel=r'layer $l$', ylabel=r'$|\mathbf{\delta}_l|\,/\,|\mathbf{\delta}_K|$', xlim=(.5, 10.5), ylim=(1e-7, 10)); a.set_xticks(range(1, 11)); a.xaxis.set_minor_locator(matplotlib.ticker.NullLocator()); a.legend(loc='lower right'); save(f, 'fade')
