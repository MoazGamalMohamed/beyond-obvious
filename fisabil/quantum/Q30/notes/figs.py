"""figs.py: the data figures of the notes of Lecture 30, drawn from the file that sim/advantage.py writes.
   python figs.py advantage.json OUTDIR
Symbols are those of the notes: x = N p (probability of a string over the mean), t (threshold of x), d (cycles), n (qubits), G (two-qubit gates), e (error of a two-qubit gate), F (score), M (strings read), f (fraction of the paths).
Points: program. Lines: theory (exp(-t), 2, (1-e)^G, sqrt((1+2F-F^2)/M), doubling with every qubit, fidelity = f). The figure of the replies holds published numbers: Nature 574, 505 (2019); PRL 129, 090502 (2022); NSR 12, nwae317 (2025)."""
import json, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
D, OUT = json.load(open(sys.argv[1])), sys.argv[2]; K = '#222222'; 
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True,
                     'ytick.right': True, 'xtick.minor.visible': True, 'ytick.minor.visible': True, 'xtick.major.size': 5, 'ytick.major.size': 5, 'xtick.minor.size': 2.5, 'ytick.minor.size': 2.5, 'legend.frameon': False, 'legend.fontsize': 9.5,
                     'legend.handlelength': 1.8, 'lines.linewidth': 1.2, 'lines.markersize': 4.6, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


def two(): f, x = plt.subplots(2, 1, figsize=(4.7, 6.6)); f.subplots_adjust(hspace=.32); return f, *x


def letter(x, t, X=.018, Y=.955): x.text(X, Y, f'({t})', transform=x.transAxes, va='top', ha='left', fontsize=11.5, color=K)



RED, BLU, GRN, ORA = '#c4470f', '#0b5fa5', '#17845a', '#8a6d00'; V = lambda q: np.array(q, float)

# 1 speckle: how the probabilities spread, how many cycles it takes
f, a, b = two(); S = D['speckle']; w = V(S['tail']); u = np.linspace(0, 10.5, 50); a.plot(u, np.exp(-u), '-', color=BLU, label=r'$e^{-t}$'); a.plot(w[:, 0], w[:, 1], 'o', color=RED, label=r'program, $n=16$'); a.set(yscale='log', xlabel=r'threshold, $t$', ylabel=r'fraction of the strings with $x>t$', xlim=(-.3, 10.5), ylim=(1e-5, 2)); a.legend(loc='upper right'); letter(a, 'a', Y=.12)
for k, c, m in (('6', K, 'o'), ('9', GRN, '^'), ('12', BLU, 's'), ('16', RED, 'D')): w = V(D['depth'][k]); b.plot(w[:, 0], w[:, 1], m + '-', color=c, lw=.9, label=rf'$n={k}$')
b.axhline(2, ls='--', color='#777777', lw=1); b.set(yscale='log', xlabel=r'cycles, $d$', ylabel=r'mean of $x^2$', xlim=(-.5, 16.5), ylim=(.8, 50)); b.set_yticks([1, 2, 5, 10, 20, 50], ['1', '2', '5', '10', '20', '50']); b.set_xticks([0, 4, 8, 12, 16]); b.legend(loc='upper right', ncol=2); letter(b, 'b', X=.94, Y=.12); save(f, 'speckle')

# 2 the score: with the gates, with the number of strings
f, a, b = two()
for k, c in (('0.003', GRN), ('0.01', BLU), ('0.03', RED)): w = V(D['noise'][k]); u = np.linspace(0, 108, 60); a.plot(u, (1 - float(k)) ** u, '-', color=c, lw=1, label=rf'$e={k}$'); a.plot(w[:, 1], w[:, 2], 'o', mfc='none', color=c, ms=8); a.plot(w[:, 1], w[:, 3], '.', color=c, ms=6)
a.set(yscale='log', xlabel=r'two-qubit gates, $G$', ylabel=r'fidelity (rings), score $F$ (dots)', xlim=(0, 108), ylim=(.02, 1.3)); a.set_yticks([.02, .05, .1, .2, .5, 1], ['0.02', '0.05', '0.1', '0.2', '0.5', '1']); a.legend(loc='lower left', bbox_to_anchor=(.08, 0)); letter(a, 'a', Y=.12)
w = V(D['shots']['rows']); F = D['shots']['F']; u = np.array([50, 2e5]); b.plot(u, np.sqrt((1 + 2 * F - F * F) / u), '-', color=BLU, label=r'$\sqrt{(1+2F-F^2)/M}$'); b.plot(w[:, 0], w[:, 2], 'o', color=RED, label=r'program, $F=0.05$'); b.set(xscale='log', yscale='log', xlabel=r'strings read, $M$', ylabel=r'spread of the score', xlim=(50, 2e5), ylim=(2e-3, .3)); b.legend(loc='upper right'); letter(b, 'b', Y=.12); save(f, 'score')

# 3 the rival: the whole table, a part of the paths
f, a, b = two(); w = V(D['wall']); u = np.linspace(13.6, 22.4, 20); r = np.exp(np.mean(np.log(w[3:, 1]) - np.log(2) * w[3:, 0])); a.plot(u, r * 2 ** u, '--', color=BLU, label=r'$\propto 2^n$'); a.plot(w[:, 0], w[:, 1], 'o', color=RED, label='program'); a.set(yscale='log', xlabel=r'number of qubits, $n$', ylabel='time of one cycle (s)', xlim=(13.5, 22.5), ylim=(1e-3, 3)); a.xaxis.set_minor_locator(matplotlib.ticker.NullLocator()); a.legend(loc='lower right'); letter(a, 'a')
w = V(D['cut']['rows']); u = np.array([2e-3, 1.5]); b.plot(u, u, '-', color=BLU, label=r'fidelity $=f$'); b.plot(w[:, 0], w[:, 1], 'o', color=RED, label=r'program, $n=12$, $K=9$'); b.set(xscale='log', yscale='log', xlabel=r'fraction of the paths, $f$', ylabel='fidelity', xlim=(2e-3, 1.5), ylim=(2e-3, 1.5)); b.legend(loc='lower right'); letter(b, 'b'); save(f, 'rival')

# 4 the replies (published numbers)
f, a = plt.subplots(figsize=(5.2, 3.7)); R = [(2019.8, 3.156e11), (2021.85, 54000), (2024.5, 86.4)]; a.axhline(200, ls='--', color=BLU, lw=1.1); a.text(2018.7, 290, 'quantum chip, 200 s', color=BLU, fontsize=9.5); a.plot(*zip(*R), '-', color='#999999', lw=.9); a.plot(*R[0], 's', color=ORA, ms=6, label='estimate, not carried out'); a.plot(*zip(*R[1:]), 'o', color=RED, ms=6, label='calculation, carried out')
for (x, y), s in zip(R, ('10 000 years', '15 hours, 512 GPUs', '86.4 s, 1432 GPUs')): a.annotate(s, (x, y), xytext=(8, 5) if y > 200 else (-6, -14), textcoords='offset points', fontsize=9.5, color=K, ha='left' if y > 200 else 'right')
a.set(yscale='log', xlabel='year', ylabel='time for the same job (s)', xlim=(2018.5, 2025.5), ylim=(1, 1e13)); a.xaxis.set_minor_locator(matplotlib.ticker.NullLocator()); a.legend(loc='upper right'); save(f, 'replies')
