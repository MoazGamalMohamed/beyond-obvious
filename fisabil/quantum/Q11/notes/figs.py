"""figs.py: the data figures of the notes of Lecture 11, drawn from the files that sim/words.py, sim/angle.py, sim/kitaev.py and sim/anyop.py write.
   python figs.py words.json angle.json kitaev.json anyop.json OUTDIR
Symbols are those of the notes: t (number of T gates; in the repetitions every rotation has two), N(t) (number of rotations), epsilon (error: angle of the rotation that is left), d (angle of the two rotations of the commutator), Theta (angle of the commutator), M (number of gates). Points: programs. Lines: the theorems."""
import json, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
W_, G, C, A, OUT = *(json.load(open(f)) for f in sys.argv[1:5]), sys.argv[5]; B, O, V, P, K = '#0b5fa5', '#c4470f', '#17845a', '#6b3fa0', '#222222'
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True,
                     'ytick.right': True, 'xtick.minor.visible': True, 'ytick.minor.visible': True, 'xtick.major.size': 5, 'ytick.major.size': 5, 'xtick.minor.size': 2.5, 'ytick.minor.size': 2.5, 'legend.frameon': False, 'legend.fontsize': 9.5,
                     'legend.handlelength': 1.8, 'lines.linewidth': 1.5, 'lines.markersize': 4.6, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


def two(): f, x = plt.subplots(2, 1, figsize=(4.7, 6.4)); f.subplots_adjust(hspace=.32); return f, *x


def letter(x, t, X=.018, Y=.955): x.text(X, Y, f'({t})', transform=x.transAxes, va='top', ha='left', fontsize=11.5, color=K)


def least(e): return 3 * np.log2(1 / e) + np.log2(6 * np.pi / 72)


# 1. how many rotations, and how close they come
f, a, b = two(); t = np.arange(12); u = np.linspace(0, 11, 100); a.plot(u, 72 * 2 ** u - 48, '-', c=B, label=r'$N(t)=24\,(3\cdot2^t-2)$'); a.plot(t, W_['total'], 'o', c=B, label='rotations, program')
n = np.arange(len(W_['states'])); u = np.linspace(0, n[-1], 100); a.plot(u, 12 * 2 ** u - 6, '-', c=O, label=r'$12\cdot2^t-6$'); a.plot(n, W_['states'], 's', c=O, label=r'states from $|0\rangle$, program'); a.set(yscale='log', xlim=(-.5, 11.5), ylim=(3, 4e6), xlabel=r'$t$', ylabel='number'); a.legend(loc='upper left', bbox_to_anchor=(.07, 1.0)); letter(a, 'a')
t = np.array(W_['t']); u = np.linspace(-1, 23, 100); b.plot(t, W_['worst'], 's', c=O, label='largest of 400, program'); b.plot(t, W_['mean'], 'o', c=B, label='average of 400, program'); m = np.polyfit(t[6:], np.log2(W_['mean'])[6:], 1); print('T gates for half the error: %.2f' % (-1 / m[0]))
b.plot(u, 2 ** (np.mean(np.log2(W_['mean'])[6:] + t[6:] / 3) - u / 3), '-', c=B, lw=1.1, label=r'$\propto2^{-t/3}$'); b.plot(u, 2 ** (-(u - np.log2(6 * np.pi / 72)) / 3), '--', c=K, lw=1.1, label='smallest possible\nlargest error'); b.set(yscale='log', xlim=(-1, 22.5), ylim=(6e-5, 2.2), xlabel=r'$t$', ylabel=r'$\varepsilon$ (rad)'); b.legend(loc='lower left'); letter(b, 'b', X=.93); save(f, 'count')

# 2. the commutator
f, a, b = two(); d = np.array(C['d']); u = np.geomspace(.008, 2.4, 200); s = np.sin(u / 2) ** 2; ex = 2 * np.arccos(1 - 2 * s * s); a.plot(u, ex, '-', c=P, label=r'$\Theta$, theorem'); a.plot(u, u ** 2, ':', c=K, label=r'$d^2$'); a.plot(d, C['left'], 'o', c=P, label=r'$\Theta$, program')
e = np.array(C['e']); a.plot(e[:, 0], e[:, 2], 's', c=O, label='error of the commutator'); a.set(xscale='log', yscale='log', xlim=(.008, 2.4), ylim=(3e-6, 300), xlabel=r'$d$ (rad)', ylabel='angle (rad)'); a.legend(loc='upper left', bbox_to_anchor=(.07, 1.0)); letter(a, 'a')
L = np.array(C['level']); b.plot(L[:, 2], L[:, 1], '-o', c=P, label='commutators, program'); g = np.geomspace(1e-5, .6, 100); b.plot(least(g), g, '--', c=K, lw=1.1, label='smallest possible number'); b.plot(2 * np.array(G['N']), np.radians(G['gap']), 's', c=O, ms=3.6, label='repeating one rotation')
b.set(xscale='log', yscale='log', xlim=(3, 4e4), ylim=(3e-8, 20), xlabel=r'$t$', ylabel=r'$\varepsilon$ (rad)'); b.legend(loc='lower left'); letter(b, 'b', X=.93); save(f, 'commutator')

# 3. errors of many gates; CNOT gates for two qubits
f, a, b = two(); q = np.array(json.loads(A['add']) if isinstance(A['add'], str) else A['add']); u = np.geomspace(1, 1000, 100); e0 = q[0, 1]; a.plot(u, u * e0, '--', c=K, lw=1.1, label=r'sum of the errors, $M\varepsilon$'); a.plot(q[:, 0], q[:, 3], 's', c=O, label='largest of 2000, program'); a.plot(q[:, 0], q[:, 2], 'o', c=B, label='average of 2000, program')
a.plot(u, u ** .5 * e0, '-', c=B, lw=1.1, label=r'$\sqrt{M}\,\varepsilon$'); a.set(xscale='log', yscale='log', xlim=(.8, 1300), ylim=(6e-5, .4), xlabel=r'$M$', ylabel='error of the circuit (rad)'); a.legend(loc='upper left', bbox_to_anchor=(.07, 1.0)); letter(a, 'a')
for k, lo, hi in A['fewer']: b.plot([k, k], [lo, hi], '-s', c=O if k < 3 else V, lw=2.4, ms=6)
b.set(yscale='log', xlim=(-.6, 3.6), ylim=(1e-16, 50), xticks=range(4), xlabel='number of CNOT gates', ylabel='smallest distance found'); b.xaxis.set_minor_locator(matplotlib.ticker.NullLocator()); letter(b, 'b', X=.93); save(f, 'errors')
