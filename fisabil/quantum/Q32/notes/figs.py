"""figs.py: the data figures of the notes of Lecture 32, drawn from the file that sim/questions.py writes.
   python figs.py questions.json OUTDIR
Symbols are those of the notes: d (copies), p (error of a copy), g (chance of an event), r (copies that an event reaches), P_d (error of the majority), E (fraction of lost qubits), ell (waves), s (score).
Points and bars: program. Lines: theory (exact binomial sums; largest eigenvalue of the matrix A)."""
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

from math import comb

# 1 events that hit many copies; lost qubits
B = D['bursts']; p, g, near = B['p'], B['g'], B['near']; bino = lambda n, k, q: comb(n, k) * q ** k * (1 - q) ** (n - k)
maj = lambda d: sum(bino(d, j, p) for j in range(d // 2 + 1, d + 1)); hit = lambda d, r: sum(bino(r, i, .5) * bino(d - r, j, p) for i in range(r + 1) for j in range(d - r + 1) if i + j > d / 2)
f, a, b = two(); u = range(1, 42, 2); T = {'none': [maj(d) for d in u], 'near': [(1 - g) * maj(d) + g * hit(d, min(d, near)) for d in u], 'all': [(1 - g) * maj(d) + g / 2 for d in u]}
for k, c, m, s in (('none', GRN, 's', 'no event'), ('near', BLU, 'o', r'event on $r=9$ copies'), ('all', RED, 'D', 'event on every copy')):
    w = V(B['rows'][k]); w = w[w[:, 1] > 0]; a.plot(u, T[k], '-', color=c); a.plot(w[:, 0], w[:, 1], m, color=c, ms=5, label=s)
a.axhline(g / 2, ls='--', color='#777777', lw=1); a.text(41, 3e-4, r'$g/2$', ha='right', va='top', fontsize=10, color='#555555')
a.set(yscale='log', xlabel=r'number of copies, $d$', ylabel=r'error of the majority, $P_d$', xlim=(0, 42), ylim=(1e-9, 1)); a.legend(loc='upper right', ncol=1); letter(a, 'a', Y=.12)
L = D['losses']
for k, c, m, s in (('board4', ORA, 's', '12 boards, 192 qubits'), ('bicycle', BLU, 'o', 'one code, 144 qubits')): b.plot(L['E'], L[k], '-', marker=m, color=c, label=s)
b.set(xlabel=r'fraction of lost qubits, $E$', ylabel='chance that a logical qubit is lost', xlim=(.08, .52), ylim=(-.03, 1.4)); b.legend(loc='upper right'); letter(b, 'b'); save(f, 'floor')

# 2 interference: mean score and distribution
W = D['waves']; q, m, r = W['p'], W['m'], W['r']; l = 0
def mean(l): k = np.arange(l + 1); o = np.sqrt(k[1:] * (m - k[1:] + 1)); return m * r / q + np.sqrt(r * (q - r)) / q * np.linalg.eigvalsh(np.diag(k * (q - 2 * r) / np.sqrt(r * (q - r))) + np.diag(o, 1) + np.diag(o, -1))[-1]
f, a, b = two(); w = W['rows']; a.plot(range(4), [mean(l) for l in range(4)], '-', color=BLU, label='theory'); a.plot([v[0] for v in w], [v[1] for v in w], 'o', color=RED, label='program'); a.axhline(W['ordinary'], ls='--', color=ORA, lw=1.2, label='ordinary method')
a.set(xlabel=r'largest number of waves, $\ell$', ylabel=r'mean score, $\langle s\rangle$', xlim=(-.2, 3.2), ylim=(4, 9)); a.set_xticks(range(4)); a.legend(loc='lower right'); letter(a, 'a')
h = np.array(W['random'][1], float); b.bar(np.arange(11) - .2, h / h.sum(), .4, color='#9aa5ad', label='random choice'); b.bar(np.arange(11) + .2, w[3][2], .4, color=GRN, label=r'measured, $\ell=3$')
b.set(xlabel=r'score, $s$', ylabel='probability', xlim=(-.6, 10.6), ylim=(0, .5)); b.set_xticks(range(0, 11, 2)); b.legend(loc='upper left', bbox_to_anchor=(.08, 1)); letter(b, 'b'); save(f, 'dqi')
