"""figs.py: the data figures of the notes of Lecture 31, drawn from the files that sim/surgery.py, sim/magic.py and sim/bill.py write.
   python figs.py surgery.json magic.json bill.json OUTDIR
Symbols are those of the notes: theta (rotation of every qubit), phi (rotation of the protected state), R (rounds), q (error of one readout), p (error of a state that goes in), p_out (error of the state that comes out).
Points: program. Lines: theory (2 theta^3, majority vote and product of four squares, the exact formula of the distillation, 35 p^3, (1 + 15 (1 - 2p)^8)/16). The map holds published estimates, each named in the table of the notes."""
import json, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
S, M, L, OUT = *(json.load(open(a)) for a in sys.argv[1:4]), sys.argv[4]; K = '#222222'; 
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True,
                     'ytick.right': True, 'xtick.minor.visible': True, 'ytick.minor.visible': True, 'xtick.major.size': 5, 'ytick.major.size': 5, 'xtick.minor.size': 2.5, 'ytick.minor.size': 2.5, 'legend.frameon': False, 'legend.fontsize': 9.5,
                     'legend.handlelength': 1.8, 'lines.linewidth': 1.2, 'lines.markersize': 4.6, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


def two(): f, x = plt.subplots(2, 1, figsize=(4.7, 6.6)); f.subplots_adjust(hspace=.32); return f, *x


def letter(x, t, X=.018, Y=.955): x.text(X, Y, f'({t})', transform=x.transAxes, va='top', ha='left', fontsize=11.5, color=K)



RED, BLU, GRN, ORA = '#c4470f', '#0b5fa5', '#17845a', '#8a6d00'; V = lambda q: np.array(q, float)

from math import comb
from matplotlib.ticker import NullFormatter

# 1 what the squares leave of a rotation; readouts that lie
f, a, b = two(); w = V(S['rotate']); u = np.geomspace(1.5, 60, 50); a.plot(u, np.degrees(2 * np.radians(u) ** 3), '-', color=BLU, label=r'$2\,\theta^3$'); a.plot(w[:, 0], w[:, 1], 'o', color=RED, label='program'); a.plot(u, u, '--', color='#777777', lw=1, label=r'no squares: $\theta$')
a.set(xscale='log', yscale='log', xlabel=r'rotation of every qubit, $\theta$ (degrees)', ylabel=r'protected state, $|\varphi|$ (degrees)', xlim=(1.5, 60), ylim=(1e-3, 300)); a.set_xticks([2, 5, 10, 20, 50], ['2', '5', '10', '20', '50']); a.xaxis.set_minor_formatter(NullFormatter()); a.legend(loc='lower right'); letter(a, 'a')
w = V(S['rounds']); w = w[w[:, 1] > 0]; q = .01; e = lambda R: sum(comb(R, k) * q ** k * (1 - q) ** (R - k) for k in range((R + 1) // 2, R + 1)); u = [1, 3, 5, 7, 9]; b.plot(u, [(1 - (1 - 2 * e(R)) ** 4) / 2 for R in u], '-', color=BLU, label=r'majority of $R$, product of 4'); b.errorbar(w[:, 0], w[:, 1], np.sqrt(w[:, 1] / 1e6), fmt='o', color=RED, capsize=2.5, lw=1, label=r'program, $q=0.01$')
b.set(yscale='log', xlabel=r'rounds, $R$', ylabel=r'error of $\bar X_1\bar X_2$', xlim=(.5, 9.5), ylim=(1e-8, .3)); b.set_xticks(u); b.xaxis.set_minor_locator(matplotlib.ticker.NullLocator()); b.legend(loc='upper right'); letter(b, 'b', Y=.12); save(f, 'rotate')

# 2 distillation: error and acceptance
f, a, b = two(); w = V(M['distil']['curve']); u = np.geomspace(6e-4, .2, 80); s = 1 - 2 * u; a.plot(u, (1 - 15 * s ** 7 + 15 * s ** 8 - s ** 15) / (2 * (1 + 15 * s ** 8)), '-', color=BLU, label='theory'); a.plot(u, 35 * u ** 3, '--', color=GRN, label=r'$35\,p^3$'); a.plot(u, u, ':', color='#777777', label=r'$p$, no distillation'); a.plot(w[:, 0], w[:, 1], 'o', color=RED, label='program')
a.set(xscale='log', yscale='log', xlabel=r'error of a state that goes in, $p$', ylabel=r'error of the state that comes out, $p_{\rm out}$', xlim=(6e-4, .2), ylim=(5e-9, 1)); a.legend(loc='lower right'); letter(a, 'a')
b.plot(u, (1 + 15 * s ** 8) / 16, '-', color=BLU, label=r'$\left[1+15(1-2p)^8\right]/16$'); b.plot(w[:, 0], w[:, 2], 'o', color=RED, label='program'); b.set(xscale='log', xlabel=r'error of a state that goes in, $p$', ylabel='fraction accepted', xlim=(6e-4, .2), ylim=(0, 1.08)); b.legend(loc='lower left'); letter(b, 'b', X=.92); save(f, 'distil')

# 3 the map (published estimates)
f, a = plt.subplots(figsize=(5.4, 4.2)); u = np.geomspace(3, 6000, 3); [a.plot(u, k / u, '-', color='#b5b5b5', lw=.9) for k in (1e6, 1e7, 1e8, 1e9)]; P = L['papers']
for k, c, m, s, (x, y), ha in (('2019', ORA, 's', '2019', (8, 2), 'left'), ('2025', BLU, 'o', '2025', (8, 2), 'left'), ('2026a', GRN, 'D', '2026, long links', (-14, -14), 'center'), ('2026b', GRN, 'D', '2026, long links', (8, 3), 'left'), ('2026c', '#6a3fb0', '^', '2026, atoms', (4, 8), 'center'), ('2026d', RED, 'v', '2026, cat qubits', (12, 8), 'center')):
    v = P[k]; a.plot(v[1], v[0], m, color=c, ms=6.5); a.annotate(s, (v[1], v[0]), xytext=(x, y), textcoords='offset points', fontsize=9.5, color=c, ha=ha)
a.text(3.4, 1.35e8 / 3.4, r'$10^8$ qubit hours', color='#777777', fontsize=8.5, rotation=0); a.text(3.4, 1.35e6 / 3.4, r'$10^6$', color='#777777', fontsize=8.5)
a.set(xscale='log', yscale='log', xlabel='time (hours)', ylabel='number of physical qubits', xlim=(3, 6000), ylim=(6e3, 1e8)); save(f, 'map')
