"""figs.py: the figures of the notes of Lecture 10, drawn from the files written by curve.py and second.py.
   python figs.py SIMDIR OUTDIR
Symbols are those of the notes: x, v, d, n, N, sigma, lambda, L. Circles are data or counts, lines are formulas."""
import json, sys, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
SIM, OUT = sys.argv[1], sys.argv[2]; B, O, G, V = '#0b5fa5', '#c4470f', '#17845a', '#7a4fa3'; J = lambda n: json.load(open(f'{SIM}/{n}.json')); C, D = J('curve'), J('second')
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'legend.frameon': False, 'legend.fontsize': 9.5, 'lines.linewidth': 1.6, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
PT = dict(mfc='white', mew=1.2, ms=5.5)


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


# ---- fit: the twelve points, the hidden curve, 4 and 12 parameters, 12 parameters held by a spring
f, a = plt.subplots(figsize=(4.8, 3.6)); g = np.array(C['g'] + [1.])[:len(C['one']['4']['curve'])]; x, lam = np.array(C['x']), C['best']['lam']
from numpy.polynomial import legendre
P = lambda t, d: legendre.legvander(t, d - 1) * np.sqrt(2 * np.arange(d) + 1); t = np.linspace(-1, 1, 801); v = np.array(C['v']); X = P(x, 12); fit = lambda d: P(t, d) @ np.linalg.lstsq(P(x, d), v, rcond=None)[0]; held = P(t, 12) @ np.linalg.solve(X.T @ X / 12 + lam * np.eye(12), X.T @ v / 12)
a.plot(t, np.sin(np.pi * t), '--', c='k', lw=1.2, label=r'hidden curve $\sin\pi x$'); a.plot(t, fit(4), c=G, label=r'$d=4$'); a.plot(t, fit(12), c=O, lw=1.1, label=r'$d=12$'); a.plot(t, held, c=V, label=r'$d=12,\ \lambda=0.18$'); a.plot(x, v, 'o', c=B, label=r'points $v_i$', **PT)
a.set(xlabel=r'$x$', ylabel=r'$v$, $f(x)$', xlim=(-1.05, 1.05), ylim=(-2, 3.4)); a.legend(loc='upper center', ncol=2); save(f, 'fit')
# ---- price: loss on the points that were seen and on new ones, 20000 tables against the formulas
f, a = plt.subplots(figsize=(4.8, 3.6)); U = C['many']; d = np.array([u['d'] for u in U]); b = np.array([u['bias_exact'] for u in U]); s2, n = C['noise'] ** 2, C['n']; a.plot(d, b + s2 * (1 + d / n), c=O, label=r'$\mathrm{bias}^2+\sigma^2(1+d/n)$'); a.plot(d, b + s2 * (1 - d / n), c=B, label=r'$\mathrm{bias}^2+\sigma^2(1-d/n)$'); a.plot(d, [u['new'] for u in U], 's', c=O, label='new values', **PT); a.plot(d, [u['train'] for u in U], 'o', c=B, label='seen values', **PT); a.axhline(s2, c='k', ls=':', lw=1.1); a.text(1.2, s2 - .03, r'$\sigma^2$')
a.set(xlabel=r'number of parameters $d$', ylabel=r'mean loss', xlim=(.6, 12.4), ylim=(-.02, .6)); a.legend(loc='upper right'); save(f, 'price')
# ---- double descent
f, a = plt.subplots(figsize=(4.8, 3.4)); R = np.array(D['rows']); a.semilogx(R[:, 0], 100 * R[:, 2], 'o-', c=O, lw=1.1, label=r'minimum-norm solution, $\lambda=0$', **PT); a.semilogx(R[:, 0], 100 * R[:, 6], 's-', c=V, lw=1.1, label='with weight decay', **PT); a.axvline(D['n'], c='k', ls=':', lw=1.1); a.text(D['n'] * 1.08, 62, r'$N=n$')
a.set(xlabel=r'number of random questions $N$', ylabel=r'error on new digits (%)', xlim=(8, 25000), ylim=(0, 92)); a.legend(loc='upper left'); save(f, 'double')
