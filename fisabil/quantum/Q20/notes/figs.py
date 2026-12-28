"""figs.py: the data figures of the notes of Lecture 20, drawn from the files that sim/amplify.py, sim/walk.py and sim/maze.py write.
   python figs.py amplify.json walk.json maze.json OUTDIR
Symbols are those of the notes: k (steps), theta (angle of the start), p and P_k (probability of success), N (drawers), M (keys), T (tries), m (outcome), x (place), n (steps of the walk, or height of a tree), W (width), q (probability of losing the phase in one step), tau (time). Points: programs. Lines: the theorems."""
import json, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
A, Q, Z, OUT = *(json.load(open(f)) for f in sys.argv[1:4]), sys.argv[4]; B, O, V, P, K = '#0b5fa5', '#c4470f', '#17845a', '#6b3fa0', '#222222'
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True,
                     'ytick.right': True, 'xtick.minor.visible': True, 'ytick.minor.visible': True, 'xtick.major.size': 5, 'ytick.major.size': 5, 'xtick.minor.size': 2.5, 'ytick.minor.size': 2.5, 'legend.frameon': False, 'legend.fontsize': 9.5,
                     'legend.handlelength': 1.8, 'lines.linewidth': 1.4, 'lines.markersize': 4.6, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


def two(): f, x = plt.subplots(2, 1, figsize=(4.7, 6.4)); f.subplots_adjust(hspace=.32); return f, *x


def letter(x, t, X=.018, Y=.955): x.text(X, Y, f'({t})', transform=x.transAxes, va='top', ha='left', fontsize=11.5, color=K)


def integers(ax): ax.xaxis.set_minor_locator(matplotlib.ticker.NullLocator())


def law(p, k): return np.sin((2 * k + 1) * np.arcsin(np.sqrt(p))) ** 2


# 1 amplitude amplification of a random circuit: P_k for two sets of good outcomes; lines: the theorem
f, *ax = two()
for x, d, t, top in zip(ax, A['any'], 'ab', (24, 10)):
    y = np.array(d['P'][:top + 1]); k = np.arange(top + 1); u = np.linspace(0, top, 500); x.plot(u, law(d['a'], u), color=O, label='theorem'); x.plot(k, y, 'o', color=B, label='program'); integers(x); print('p', round(d['a'], 4), 'largest difference from the theorem', abs(y - law(d['a'], k)).max())
    x.set(xlabel=r'steps $k$', ylabel=r'$P_k$', xlim=(-.04 * top, 1.04 * top), ylim=(0, 1.32)); x.set_yticks([0, .2, .4, .6, .8, 1]); x.legend(loc='upper right', ncol=2); letter(x, t); x.text(.1, .955, rf'$p={d["a"]:.3g}$', transform=x.transAxes, va='top', fontsize=11)
save(f, 'amplify')

# 2 quantum counting: the outcomes with T = 64; the error against the number of tries
f, a, b = two(); C = A['count']; N, M, T = C['N'], C['M'], 2 ** C['t']; p = M / N; w = np.arcsin(np.sqrt(p)) / np.pi; F = lambda d: (np.sin(np.pi * T * d) / (T * np.sin(np.pi * d))) ** 2; m = np.arange(T); y = (F(m / T - w) + F(m / T + w)) / 2
print('counting: largest difference from the theorem', abs(y - np.array(C['P'])).max(), 'four highest', np.sort(C['P'])[-4:].sum()); a.plot(m, y, color=O, lw=1, label='theorem'); a.plot(m, C['P'], 'o', color=B, ms=3.8, label='program'); a.set(xlabel=r'outcome $m$', ylabel='probability', xlim=(-1.5, 64.5), ylim=(0, .31)); a.legend(loc='upper right', ncol=2); integers(a); letter(a, 'a')
E = np.array(A['error']); u = np.geomspace(6, 3000, 200); b.loglog(u, N * (2 * np.pi * np.sqrt(p * (1 - p)) / u + np.pi ** 2 / u ** 2), color=O, label=r'bound, $\propto 1/T$'); b.loglog(u, 1.31 * N * np.sqrt(p * (1 - p) / u), '--', color=K, label=r'sampling, $\propto 1/\sqrt{T}$')
b.loglog(E[:, 0], E[:, 1], 'o', color=B, label='quantum counting'); b.loglog(E[:, 0], E[:, 2], 's', mfc='none', mec=V, mew=1.3, ms=6, label='random drawers'); b.set(xlabel=r'tries $T$', ylabel='error in the number of keys', xlim=(6, 3000), ylim=(8e-2, 8e3)); b.legend(loc='upper right', ncol=2, fontsize=9, columnspacing=1.1); letter(b, 'b'); save(f, 'count')

# 3 the walk: the places after 100 steps; the width against the number of steps
f, a, b = two(); x = np.arange(-100, 101)[::2]; a.plot(x, np.array(Q['q100'])[::2], '-', color=B, lw=1.1, label='quantum'); a.plot(x, np.array(Q['r100'])[::2], '-', color=V, lw=1.1, label='random'); [a.axvline(s * 100 / np.sqrt(2), color=O, ls='--', lw=1.1, label=r'$\pm n/\sqrt{2}$' if s > 0 else None) for s in (-1, 1)]
a.set(xlabel=r'place $x$', ylabel='probability', xlim=(-100, 100), ylim=(0, .112)); a.legend(loc='upper right', ncol=3, columnspacing=1.1, fontsize=9); letter(a, 'a')
n = np.arange(0, 101, 5); u = np.linspace(0, 100, 200); c = np.sqrt(1 - 1 / np.sqrt(2)); b.plot(u, c * u, color=O, label=r'theorem, $0.541\,n$'); b.plot(u, np.sqrt(u), '--', color=K, label=r'theorem, $\sqrt{n}$')
for y, col, mk, t in ((Q['w'], B, 'o', r'$q=0$'), (Q['lost']['0.03'], P, '^', r'$q=0.03$'), (Q['lost']['0.1'], '#8a6d1f', 'D', r'$q=0.1$'), (Q['lost']['1.0'], V, 's', r'$q=1$')): b.plot(n, np.array(y)[n], mk, color=col, mfc=col if mk == 'o' else 'none', ms=4.4, label=t)
b.set(xlabel=r'steps $n$', ylabel=r'width $W$', xlim=(-2, 102), ylim=(0, 78)); b.legend(loc='upper left', bbox_to_anchor=(.07, 1), ncol=2, fontsize=9, columnspacing=1.1); letter(b, 'b'); print('width after 100', Q['w'][100], 'theorem', 100 * c); save(f, 'walk')

# 4 the maze: the exit against time for n = 8, every room (points) and the line of columns (line); the best probability against n beside random walkers
h = 8; H = np.diag([1.] * (2 * h + 1), 1); H[h, h + 1] = np.sqrt(2); H += H.T; e, v = np.linalg.eigh(H); L = lambda s: abs((v[-1] * v[0] * np.exp(-1j * e * s)).sum()) ** 2
f, a, b = two(); y = np.array(Z['exit8']); s = np.arange(len(y)) * .1; print('maze: largest difference from the line of columns', max(abs(L(r) - g) for r, g in zip(s, y))); u = np.linspace(0, s[-1], 300); a.plot(u, [L(r) for r in u], color=O, label='line of columns'); a.plot(s[::4], y[::4], 'o', color=B, label='all rooms')
a.set(xlabel=r'time $\tau$', ylabel='probability of the exit', xlim=(-.3, s[-1] + .3), ylim=(0, .72)); a.legend(loc='upper left', bbox_to_anchor=(.07, 1)); letter(a, 'a')
g = np.array(Z['peak']); r = np.array(Z['walker']); u = np.linspace(2, 12, 100); b.semilogy(u, 4 * u / (2 ** (u + 1) - 1), '--', color=K, label='bound for random walkers'); b.semilogy(g[:, 0], g[:, 2], 'o', color=B, label='quantum particle'); b.semilogy(r[:, 0], r[:, 1], 's', mfc='none', mec=V, mew=1.3, ms=6, label='random walkers'); assert (r[:, 1] <= 4 * r[:, 0] / (2 ** (r[:, 0] + 1) - 1)).all()
b.set(xlabel=r'height of a tree $n$', ylabel='probability of the exit', xlim=(1.5, 12.5), ylim=(1e-5, 60)); integers(b); b.legend(loc='upper right', fontsize=9, ncol=2, columnspacing=1); letter(b, 'b'); save(f, 'maze')
