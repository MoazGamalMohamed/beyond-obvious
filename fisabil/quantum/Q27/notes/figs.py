"""figs.py: the data figures of the notes of Lecture 27, drawn from the file that sim/threshold.py writes.
   python figs.py threshold.json OUTDIR
Symbols are those of the notes: d (side of the board = distance of the code), n (qubits in a chain), p (probability of an error), p_L (probability that the state is lost), eps_d (error of the logical qubit in one round), p_th (threshold), Lambda = eps_d / eps_(d+2).
Points: program. Dashed lines: the bound d 3^(n-1), the bounds 1/36 and 1/100 of the proofs, and the rule eps_d = a (p / p_th)^((d+1)/2) with p_th = 0.010 and one a = 0.0165 for all boards."""
import json, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
D, OUT = json.load(open(sys.argv[1])), sys.argv[2]; K = '#222222'; PT, A = .010, .0165
C = {'3': ('#c4470f', 'o'), '5': ('#0b5fa5', 's'), '7': ('#17845a', '^'), '9': ('#8a6d00', 'D'), '11': ('#6b3fa0', 'v'), '13': ('#b03a78', '<'), '17': ('#222222', 'P')}
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True,
                     'ytick.right': True, 'xtick.minor.visible': True, 'ytick.minor.visible': True, 'xtick.major.size': 5, 'ytick.major.size': 5, 'xtick.minor.size': 2.5, 'ytick.minor.size': 2.5, 'legend.frameon': False, 'legend.fontsize': 9.5,
                     'legend.handlelength': 1.8, 'lines.linewidth': 1.2, 'lines.markersize': 4.6, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


def two(): f, x = plt.subplots(2, 1, figsize=(4.7, 6.6)); f.subplots_adjust(hspace=.32); return f, *x


def letter(x, t, X=.018, Y=.955): x.text(X, Y, f'({t})', transform=x.transAxes, va='top', ha='left', fontsize=11.5, color=K)


err = lambda w: np.sqrt(np.maximum(w[:, 1] * (1 - w[:, 1]), 1 / w[:, 2]) / w[:, 2])

# 1 the number of chains against the bound; the loss against the side of the board
f, a, b = two()
for d in ('3', '5', '7'):
    c, m = C[d]; w = np.array(D['chains'][d]); u = np.array([w[0, 0], w[-1, 0]]); a.plot(u, w[[0, -1], 2], '--', color=c); a.plot(w[:, 0], w[:, 1], m, color=c, label=rf'$d={d}$')
a.plot([], [], '--', color='#777777', label=r'$d\,3^{\,n-1}$'); a.set(yscale='log', xlabel=r'qubits in the chain, $n$', ylabel='number of chains', xlim=(2, 16), ylim=(.5, 3e8)); a.set_xticks([3, 5, 7, 9, 11, 13, 15]); a.xaxis.set_minor_locator(matplotlib.ticker.NullLocator()); a.legend(loc='upper left', bbox_to_anchor=(.08, 1), ncol=2); letter(a, 'a')
S = ['3', '5', '9', '13', '17']
for p, c, m in ((.06, '#0b5fa5', 's'), (.08, '#17845a', '^'), (.1, '#222222', 'D'), (.12, '#c4470f', 'o')):
    v = np.array([next([int(d), r[1], r[2]] for r in D['perfect'][d] if abs(r[0] - p) < 1e-9) for d in S]); b.errorbar(v[:, 0], v[:, 1], err(v), fmt=m + '-', color=c, lw=.9, label=rf'$p={p:.2f}$')
b.set(yscale='log', xlabel=r'side of the board, $d$', ylabel=r'state lost, $p_{\rm L}$', xlim=(1.5, 18.5), ylim=(2e-3, .6)); b.set_xticks([3, 5, 9, 13, 17]); b.xaxis.set_minor_locator(matplotlib.ticker.NullLocator()); b.legend(loc='lower left', bbox_to_anchor=(0, 0)); letter(b, 'b'); save(f, 'chains')

# 2 the crossings
f, a, b = two()
for x, part, S, th, t, X, Y in ((a, 'perfect', ('3', '5', '9', '17'), 1 / 36, 'a', .15, .4), (b, 'rounds', ('3', '5', '7', '11'), 1 / 100, 'b', .0425, .34)):
    for d in S: c, m = C[d]; w = np.array(D[part][d]); x.errorbar(w[:, 0], w[:, 1], err(w), fmt=m + '-', color=c, lw=.9, label=rf'$d={d}$')
    x.axvline(th, ls='--', color='#777777', lw=1.1); x.text(th * 1.06, Y * .97, r'$1/36$' if t == 'a' else r'$1/100$', va='top', color='#555555'); x.set(xlabel=r'probability of a flip, $p$' if t == 'a' else r'probability of a flip and of a wrong readout, $p$', ylabel=r'state lost, $p_{\rm L}$', xlim=(0, X), ylim=(0, Y)); x.legend(loc='upper left', bbox_to_anchor=(.33, 1)); letter(x, t)
a.set_xticks([0, .05, .1, .15], ['0', '0.05', '0.10', '0.15']); b.set_xticks([0, .01, .02, .03, .04], ['0', '0.01', '0.02', '0.03', '0.04']); save(f, 'crossings')

# 3 every gate fails: the rule and the factor
f, a, b = two(); u = np.linspace(.0018, .0125, 60); E = {d: np.array(D['circuit'][d]) for d in ('3', '5', '7', '9')}
for d, w in E.items():
    c, m = C[d]; R = 2 * int(d); s = np.sqrt(np.maximum(w[:, 1], 1 / w[:, 2]) / w[:, 2]) / R; a.plot(u, A * (u / PT) ** ((int(d) + 1) / 2), '--', color=c, lw=1.1); a.errorbar(w[:, 0], w[:, 3], s, fmt=m, color=c, label=rf'$d={d}$')
a.set(xscale='log', yscale='log', xlabel=r'error of one gate, $p$', ylabel=r'logical error in one round, $\varepsilon_d$', xlim=(.0018, .0135), ylim=(3e-6, .06)); a.set_xticks([.002, .005, .01], ['0.002', '0.005', '0.010']); a.xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter()); a.legend(loc='lower right'); letter(a, 'a')
b.plot(u, PT / u, '--', color='#777777', label=r'$p_{\rm th}/p$')
for lo, hi in (('3', '5'), ('5', '7'), ('7', '9')):
    c, m = C[lo]; x, y = E[lo], E[hi]; g = x[:, 0] > .0025; q = x[g, 3] / y[g, 3]; s = q * np.sqrt(1 / (x[g, 1] * x[g, 2]) + 1 / (y[g, 1] * y[g, 2])); b.errorbar(x[g, 0], q, s, fmt=m, color=c, label=rf'$\varepsilon_{lo}/\varepsilon_{hi}$')
b.axhline(1, color=K, lw=.6); b.set(xlabel=r'error of one gate, $p$', ylabel=r'suppression factor, $\Lambda$', xlim=(.0025, .0125), ylim=(0, 4.4)); b.set_xticks([.004, .006, .008, .01, .012], ['0.004', '0.006', '0.008', '0.010', '0.012']); b.legend(loc='upper right'); letter(b, 'b', Y=.12); save(f, 'circuit')
