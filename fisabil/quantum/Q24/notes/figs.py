"""figs.py: the data figures of the notes of Lecture 24, drawn from the files that sim/code.py and sim/rounds.py write.
   python figs.py code.json rounds.json measured.json OUTDIR
Symbols are those of the notes: p (probability that one qubit is flipped), p_L (probability that the stored state is lost), theta (angle of a rotation), q = sin^2(theta/2), n (number of qubits that hold the state), T (number of rounds). Points: programs or measurements. Lines: the theorems."""
import json, sys
from math import comb
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
D, R, M, OUT = *(json.load(open(f)) for f in sys.argv[1:4]), sys.argv[4]; B, O, V, P, K = '#0b5fa5', '#c4470f', '#17845a', '#6b3fa0', '#222222'
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True,
                     'ytick.right': True, 'xtick.minor.visible': True, 'ytick.minor.visible': True, 'xtick.major.size': 5, 'ytick.major.size': 5, 'xtick.minor.size': 2.5, 'ytick.minor.size': 2.5, 'legend.frameon': False, 'legend.fontsize': 9.5,
                     'legend.handlelength': 1.8, 'lines.linewidth': 1.4, 'lines.markersize': 4.6, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


def two(): f, x = plt.subplots(2, 1, figsize=(4.7, 6.4)); f.subplots_adjust(hspace=.32); return f, *x


def letter(x, t, X=.018, Y=.955): x.text(X, Y, f'({t})', transform=x.transAxes, va='top', ha='left', fontsize=11.5, color=K)


maj = lambda p, n=3: sum(comb(n, k) * p ** k * (1 - p) ** (n - k) for k in range((n + 1) // 2, n + 1)); odd = lambda p, n: (1 - (1 - 2 * p) ** n) / 2

# 1 random errors: bit flips, then phase flips
f, a, b = two(); w = np.array(D['flips']); u = np.linspace(0, .62, 200); a.plot(u, u, '--', color=K, lw=1, label=r'one qubit, $p$'); a.plot(u, maj(u), color=B, label=r'$3p^2-2p^3$'); a.plot(w[:, 0], w[:, 1], 'o', color=B, label='three qubits, program'); a.axvline(.5, color=K, lw=.7, ls=':')
a.set(xlabel=r'probability of a bit flip $p$', ylabel=r'state lost, $p_{\rm L}$', xlim=(0, .62), ylim=(0, .7)); a.legend(loc='upper left', bbox_to_anchor=(.06, 1)); letter(a, 'a'); print('bit flips: largest distance from the theorem', abs(w[:, 1] - maj(w[:, 0])).max())
w = np.array(D['phase']); u = np.linspace(0, .32, 200); b.plot(u, u, '--', color=K, lw=1); b.plot(u, odd(u, 3), color=O, label=r'$\frac{1}{2}[1-(1-2p)^3]$'); b.plot(w[:, 0], w[:, 1], 's', color=O, mfc='none', label=r'code against $X$'); b.plot(u, maj(u), color=B, label=r'$3p^2-2p^3$'); b.plot(w[:, 0], w[:, 2], 'o', color=B, label=r'code against $Z$')
b.set(xlabel=r'probability of a phase flip $p$', ylabel=r'state lost, $p_{\rm L}$', xlim=(0, .32), ylim=(0, .64)); b.legend(loc='upper left', bbox_to_anchor=(.06, 1)); letter(b, 'b'); print('phase flips', abs(w[:, 1] - odd(w[:, 0], 3)).max(), abs(w[:, 2] - maj(w[:, 0])).max()); save(f, 'loss')

# 2 rotations by any angle
f, a, b = two(); w = np.array(D['single']); u = np.linspace(0, 180, 200); S = lambda d: np.sin(np.radians(d) / 2) ** 2; a.plot(u, S(u), color=B, label=r'$\sin^2(\theta/2)$'); a.plot(w[:, 0], w[:, 1], 'o', color=B, label=r'result $s_1s_2=10$'); a.plot(w[:, 0], w[:, 2], 'D', color=V, label='state lost after the repair', clip_on=False, zorder=5)
a.set(xlabel=r'angle $\theta$ of one qubit (degrees)', ylabel='probability', xlim=(0, 180), ylim=(0, 1.02), xticks=range(0, 181, 30)); a.legend(loc='upper left', bbox_to_anchor=(.06, 1)); letter(a, 'a'); print('one qubit turned', abs(w[:, 1] - S(w[:, 0])).max(), w[:, 2].max())
w = np.array(D['angle']); u = np.linspace(5, 65, 200); b.semilogy(u, 2 * S(u) / 3, '--', color=K, label=r'one qubit, $\frac{2}{3}q$'); b.semilogy(w[:, 0], w[:, 2], 's', color=K, mfc='none'); b.semilogy(u, 2 * maj(S(u)) / 3, color=B, label=r'three qubits, $\frac{2}{3}(3q^2-2q^3)$'); b.semilogy(w[:, 0], w[:, 1], 'o', color=B)
b.set(xlabel=r'angle $\theta$ of every qubit (degrees)', ylabel='mean loss', xlim=(5, 65), ylim=(2e-5, 1)); b.legend(loc='lower right'); letter(b, 'b'); print('all three turned: relative', abs(w[:, 1] / (2 * maj(S(w[:, 0])) / 3) - 1).max(), abs(w[:, 2] / (2 * S(w[:, 0]) / 3) - 1).max()); save(f, 'angle')

# 3 round after round
f, a, b = two(); u = np.linspace(1, 33, 200); a.semilogy(u, odd(.02, u), '--', color=K, lw=1, label=r'one qubit, $\frac{1}{2}[1-(1-2p)^T]$')
for n, c, k in (('1', K, 's'), ('3', B, 'o'), ('5', O, '^'), ('9', V, 'D')): w = np.array([x for x in R['life'][n] if x[1] > 0]); a.semilogy(w[:, 0], w[:, 1], k + ('' if n == '1' else '-'), lw=.9, color=c, mfc='none' if n == '1' else c, label=None if n == '1' else f'$n={n}$')
a.set(xlabel=r'number of rounds $T$', ylabel=r'state lost, $p_{\rm L}$', xlim=(0, 33), ylim=(1e-8, 1)); a.legend(loc='lower right'); letter(a, 'a')
for n, c, k in (('3', B, 'o'), ('5', O, '^'), ('7', P, 's'), ('9', V, 'D')): w = np.array(R['scan'][n]); b.plot(w[:, 0], w[:, 1], k + '-', color=c, lw=.9, label=f'$n={n}$')
b.axvline(.103, color=K, lw=.9, ls=':'); b.set(xlabel=r'probability of an error in every step $p$', ylabel=r'state lost after $n$ rounds, $p_{\rm L}$', xlim=(0, .155), ylim=(0, .4), xticks=(0, .05, .1, .15)); b.legend(loc='upper left', bbox_to_anchor=(.06, 1)); letter(b, 'b'); save(f, 'rounds')

# 4 the chip of nine qubits
f, a = plt.subplots(figsize=(4.7, 3.1)); q = M['kelly']; m = [None, 100 * R['chip']['five'], 100 * R['chip']['nine']]; x = np.arange(3); a.bar(x - [0, .17, .17], q, .3, color='#b9c3c9', edgecolor=K, lw=.8, label='measured (2015)'); a.bar(x[1:] + .17, m[1:], .3, color=B, edgecolor=K, lw=.8, label='program')
a.set(ylabel='information lost after 8 rounds (%)', xlabel='number of qubits in the chain', xlim=(-.6, 2.6), ylim=(0, 24)); a.minorticks_off(); a.set_xticks(x, ['1', '5', '9']); a.legend(loc='upper right'); print('chip', q, m); save(f, 'chip')
