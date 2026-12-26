"""figs.py: the figures of the notes of Lecture 11, drawn from the files written by folds.py, ring.py and digits.py.
   python figs.py SIMDIR OUTDIR
Symbols are those of the notes: x, f, g, n, h, M, x_1, x_2, N. Circles and squares are results of a run, lines are formulas or the network itself."""
import json, os, sys, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'sim')); from net import total
SIM, OUT = sys.argv[1], sys.argv[2]; B, O, G, V = '#0b5fa5', '#c4470f', '#17845a', '#7a4fa3'; J = lambda n: json.load(open(f'{SIM}/{n}.json')); F, R, D = J('folds'), J('ring'), J('digits')
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'legend.frameon': False, 'legend.fontsize': 9.5, 'lines.linewidth': 1.6, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
PT = dict(mfc='white', mew=1.2, ms=5.5)


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


# ---- built: sin(pi x) and the sums of 4 and 8 rectifiers
f, a = plt.subplots(figsize=(4.8, 3.4)); t = np.linspace(-1, 1, 1601); S = np.sin(np.pi * t)
def g(n): p, w = map(np.array, F['fit'][str(n)]); return p, (w * np.maximum(t[:, None] - p, 0)).sum(1)
a.plot(t, S, '--', c='k', lw=1.2, label=r'$f(x)=\sin\pi x$')
for n, c, m in ((4, O, 's'), (8, B, 'o')): p, y = g(n); a.plot(t, y, c=c, label=rf'$g(x),\ n={n}$'); a.plot(p, np.interp(p, t, y), m, c=c, **PT)
a.set(xlabel=r'$x$', ylabel=r'$f(x)$, $g(x)$', xlim=(-1.05, 1.05), ylim=(-1.25, 1.25)); a.legend(loc='upper left'); save(f, 'built')
# ---- law of the error
f, a = plt.subplots(figsize=(4.8, 3.4)); L = np.array(F['law']); n = np.geomspace(1.7, 160, 50); a.loglog(n, np.pi ** 2 * (2 / n) ** 2 / 8, c=O, label=r'$Mh^2/8$, $M=\pi^2$, $h=2/n$'); a.loglog(L[:, 0], L[:, 1], 'o', c=B, label='largest error', **PT)
a.set(xlabel=r'number of rectifiers $n$', ylabel=r'$\max_x|f(x)-g(x)|$', xlim=(1.7, 160), ylim=(1e-4, 3)); a.legend(loc='upper right'); save(f, 'law')
# ---- fence: the border of yes for 2, 3 and 8 rectifiers that learned
f, a = plt.subplots(figsize=(4.4, 4.3)); X, y = np.array(R['X']), np.array(R['y']); a.plot(*X[y == 1].T, 'o', c=G, label='yes', **{**PT, 'ms': 4}); a.plot(*X[y == 0].T, 'x', c='#777777', ms=4, mew=1, label='no'); u = np.linspace(-2.4, 2.4, 601); P = np.stack(np.meshgrid(u, u), -1).reshape(-1, 2)
for n, c, s in ((2, V, ':'), (3, O, '-'), (8, B, '-')): a.contour(u, u, total(np.array(R['nets'][str(n)]['th']), P, n).reshape(601, 601), [0], colors=c, linewidths=1.6, linestyles=s); a.plot([], [], s, c=c, label=rf'$n={n}$')
a.set(xlabel=r'$x_1$', ylabel=r'$x_2$', xlim=(-2.4, 2.4), ylim=(-2.4, 3.3), aspect='equal'); a.legend(loc='upper center', ncol=3); save(f, 'fence')
# ---- digits: random questions in the hidden layer
f, a = plt.subplots(figsize=(4.8, 3.4)); L = np.array(D['rows']); a.semilogx(L[1:, 0], 100 * L[1:, 2], 'o-', c=O, lw=1.1, label='new digits', **PT); a.semilogx(L[1:, 0], 100 * L[1:, 1], 's-', c=B, lw=1.1, label='digits it learned from', **PT); a.axhline(100 * L[0, 2], c='k', ls=':', lw=1.1); a.text(1100, 100 * L[0, 2] + .5, 'no hidden layer', fontsize=9.5)
a.set(xlabel=r'random questions in the hidden layer $N$', ylabel='error (%)', xlim=(22, 4500), ylim=(0, 29)); a.legend(loc='upper right'); save(f, 'digits')
