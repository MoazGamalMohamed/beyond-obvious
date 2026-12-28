"""figs.py: the figures of the notes of Lecture 6, drawn from the files written by the programs in sim/ (cost, roundoff, ball).
   python figs.py SIMDIR OUTDIR
Symbols are those of the notes: P, T_L, m, epsilon, v-bar, x, y. Lines are theory or connect our runs, points are runs."""
import json, sys, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
SIM, OUT = sys.argv[1], sys.argv[2]; B, O, G, K = '#0b5fa5', '#c4470f', '#17845a', '#222222'; J = lambda n: json.load(open(f'{SIM}/{n}.json')); C, R, H = np.array(J('cost')), np.array(J('roundoff')['rows']), J('ball')['hist']
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'legend.frameon': False, 'legend.fontsize': 9.5, 'lines.linewidth': 1.6, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
PT = dict(mfc='white', mew=1.2, ms=5.5)


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


# ---- cost: the time of all derivatives against the number of parameters
f, a = plt.subplots(figsize=(4.4, 3.4)); a.loglog(C[:, 0], C[:, 3], 's-', c=O, label=r'finite differences, $2P\,T_L$', **PT); a.loglog(C[:, 0], C[:, 2], 'o-', c=B, label='forward and backward pass', **PT); a.loglog(C[:, 0], C[:, 1], '^-', c=G, label=r'one run, $T_L$', **PT)
a.set(xlabel='number of parameters $P$', ylabel='time (s)', xlim=(5, 2e5), ylim=(1e-6, 1e5)); a.legend(loc='upper left'); save(f, 'cost')
# ---- round: predicted and true error of the last x, at five lengths of the run
f, a = plt.subplots(figsize=(4.4, 3.4)); m, p, t = R[:, 1], abs(R[:, 2]), abs(R[:, 3]); a.semilogy(m, t, 's', c=O, label='true error of the answer', mfc='white', mew=1.4, ms=10); a.semilogy(m, p, 'x', c=B, label=r'$|\sum_i\bar v_i\,\varepsilon_i|$', mew=1.8, ms=7)
a.set(xlabel='number of operations $m$', ylabel='error of the last $x$', xlim=(0, 45000), ylim=(1e-8, 1e-2)); a.legend(loc='upper left'); save(f, 'round')
# ---- ball: throws 1, 2, 3 and 8
f, a = plt.subplots(figsize=(4.6, 3.2))
for i, c, ls in ((0, O, '-'), (1, G, '--'), (2, '#7a4fa3', '-.'), (7, B, '-')): q = np.array(H[i]['path']); a.plot(q[:, 0], q[:, 1], c=c, ls=ls, label=f'throw {i + 1}')
a.plot([6], [1.05], 'o', c=K, ms=7, mfc='white', mew=1.6, label='ring'); a.set(xlabel='$x$ (m)', ylabel='$y$ (m)', xlim=(0, 7), ylim=(-2, 4.2)); a.legend(loc='upper left', ncol=2, columnspacing=1); save(f, 'ball')
