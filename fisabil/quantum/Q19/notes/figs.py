"""figs.py: the data figures of the notes of Lecture 19, drawn from the files that sim/grover.py, sim/limit.py and sim/cost.py write.
   python figs.py grover.json limit.json cost.json OUTDIR
Symbols are those of the notes: N (drawers), M (keys), k (steps), k* (best number of steps), theta (angle of the start), P_k (probability of success), d (distance of the two states), p (probability of an error on one qubit in one step), S (machines). Points: programs. Lines: the theorems."""
import json, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
G, L, C, OUT = *(json.load(open(f)) for f in sys.argv[1:4]), sys.argv[4]; B, O, V, P, K = '#0b5fa5', '#c4470f', '#17845a', '#6b3fa0', '#222222'
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True,
                     'ytick.right': True, 'xtick.minor.visible': True, 'ytick.minor.visible': True, 'xtick.major.size': 5, 'ytick.major.size': 5, 'xtick.minor.size': 2.5, 'ytick.minor.size': 2.5, 'legend.frameon': False, 'legend.fontsize': 9.5,
                     'legend.handlelength': 1.8, 'lines.linewidth': 1.4, 'lines.markersize': 4.6, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


def two(): f, x = plt.subplots(2, 1, figsize=(4.7, 6.4)); f.subplots_adjust(hspace=.32); return f, *x


def letter(x, t, X=.018, Y=.955): x.text(X, Y, f'({t})', transform=x.transAxes, va='top', ha='left', fontsize=11.5, color=K)


def integers(ax): ax.xaxis.set_minor_locator(matplotlib.ticker.NullLocator())


def law(N, k, M=1): return np.sin((2 * k + 1) * np.arcsin(np.sqrt(M / N))) ** 2


# 1 the rotation: P_k for N = 1024 (gate after gate) and the best number of steps against N/M; lines: the theorems
f, a, b = two(); y = np.array(G['p1024'][:61]); k = np.arange(61); u = np.linspace(0, 60, 400); print('N = 1024: largest difference from the theorem', abs(y - law(1024, k)).max())
a.plot(u, law(1024, u), color=O, label='theorem'); a.plot(k, y, 'o', color=B, ms=3.6, label='program'); a.set(xlabel=r'steps $k$', ylabel=r'$P_k$', xlim=(-1.5, 61.5), ylim=(0, 1.32)); a.set_yticks([0, .2, .4, .6, .8, 1]); a.legend(loc='upper right', ncol=2); letter(a, 'a')
r = np.geomspace(3.6, 1e5, 200); b.loglog(r, np.pi / 4 / np.arcsin(r ** -.5) - .5, color=O, label=r'theorem, $\frac{\pi}{4\theta}-\frac{1}{2}$'); z = [(float(N), v[0]) for N, v in G['best'].items()]; b.loglog(*zip(*z), 'o', color=B, label=r'program, $M=1$')
z = [(1024 / float(M), v[0]) for M, v in G['many'].items()]; b.loglog(*zip(*z), 's', mfc='none', mec=V, mew=1.3, ms=7, label=r'program, $N=1024$'); b.set(xlabel=r'$N/M$', ylabel=r'best number of steps $k^*$', xlim=(2.5, 1.6e5), ylim=(.6, 600)); b.legend(loc='upper left', bbox_to_anchor=(.07, 1)); letter(b, 'b'); save(f, 'rotation')

# 2 nothing is faster: the sum of the squares of the distances, Grover and random gates, under 4k^2; the free search for the best start and the best measurement with one use
f, a, b = two(); s = L['spread']; k = np.arange(len(s['grover'])); u = np.linspace(0, 12, 200); R = np.array(s['random'])
a.plot(u, 4 * u ** 2, color=O, label=r'bound $4k^2$'); a.plot(u, 4 * u, ':', color=K, label=r'$4k$'); a.axhline(2 * s['N'] - 2 * np.sqrt(s['N']), color=P, ls='--', lw=1.1); a.text(12.2, 116, 'needed for certainty', fontsize=9.5, color=P, ha='right'); a.plot(k, s['grover'], 'o', color=B, label="Grover's steps")
for i, q in enumerate(R): a.plot(k, q, 's', mfc='none', mec=V, ms=4.2, label='random gates' if i == 0 else None)
a.set(xlabel=r'uses $k$ of the black box', ylabel=r'$\sum_x (d_k^x)^2$', xlim=(-.4, 12.4), ylim=(0, 270)); integers(a); a.legend(loc='upper left', bbox_to_anchor=(.07, 1)); letter(a, 'a'); assert all((q <= 4 * k ** 2 + 1e-9).all() for q in (*R, np.array(s['grover'])))
for i, t in enumerate(L['trace8']): b.plot(np.arange(1, 11), t[:10], 'o-', color=[B, V, P, K, '#8a6d1f'][i], lw=.8, ms=4, label='free search, five starts' if i == 0 else None)
b.axhline(law(8, 1), color=O, label=r'theorem, $\sin^2(3\theta)$'); b.set(xlabel='round of the improvement', ylabel='best probability of success', xlim=(.5, 10.5), ylim=(.48, .84)); integers(b); b.legend(loc='lower right'); letter(b, 'b'); print('free search ends at', [max(L['one'][n]) for n in ('4', '8', '16')], 'theorem', [law(int(n), 1) for n in ('4', '8', '16')]); save(f, 'limit')

# 3 random errors with N = 64; the time of a key search against the number of machines
f, a, b = two(); u = np.linspace(0, 12, 300); a.plot(u, law(64, u), color=O, label='theorem, no errors')
for p, c, m in (('0.0', B, 'o'), ('0.01', V, 's'), ('0.03', P, '^')): y = G['noisy'][p]; a.plot(np.arange(13), y, m, color=c, ls='none' if p == '0.0' else '-', lw=.8, label=rf'program, $p={float(p):g}$')
a.set(xlabel=r'steps $k$', ylabel=r'$P_k$', xlim=(-.4, 12.4), ylim=(0, 1.62)); a.set_yticks([0, .2, .4, .6, .8, 1]); integers(a); a.legend(loc='upper right', ncol=2, fontsize=9, columnspacing=1.1); letter(a, 'a')
S = np.geomspace(1, 1e22, 100); b.loglog(S, C['years128'] / np.sqrt(S), color=B, label=r'quantum, $\propto 1/\sqrt{S}$'); b.loglog(S, C['classical128'] / S, color=O, label=r'ordinary, $\propto 1/S$'); b.axhline(10, color=K, ls='--', lw=1.1); b.plot(C['machines10'], 10, 'o', color=B, ms=6)
b.text(1.6, 14, '10 years', fontsize=9.5, va='bottom'); b.set(xlabel=r'number of machines $S$', ylabel='years for a key of 128 bits', xlim=(1, 1e22), ylim=(1e-2, 1e24)); b.legend(loc='upper right'); letter(b, 'b'); save(f, 'cost'); print('machines for ten years', C['machines10'], 'formula', np.pi ** 2 / 16 * 2. ** 128 * 1e-12 / (10 * 365.25 * 86400) ** 2)
