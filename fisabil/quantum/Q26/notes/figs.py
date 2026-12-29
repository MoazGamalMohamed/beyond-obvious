"""figs.py: the data figures of the notes of Lecture 26, drawn from the file that sim/surface.py writes.
   python figs.py surface.json OUTDIR
Symbols are those of the notes: d (side of the board = distance of the code), p (probability that one qubit flips), q (probability that one readout is wrong), p_L (probability that the stored state is lost). Points: program. Dashed lines: the first term c_d p^((d+1)/2) of the theorem, with c_d counted by the program without chance."""
import json, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
D, OUT = json.load(open(sys.argv[1])), sys.argv[2]; C = {'3': ('#c4470f', 'o'), '5': ('#0b5fa5', 's'), '7': ('#17845a', '^')}; K = '#222222'
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True,
                     'ytick.right': True, 'xtick.minor.visible': True, 'ytick.minor.visible': True, 'xtick.major.size': 5, 'ytick.major.size': 5, 'xtick.minor.size': 2.5, 'ytick.minor.size': 2.5, 'legend.frameon': False, 'legend.fontsize': 9.5,
                     'legend.handlelength': 1.8, 'lines.linewidth': 1.2, 'lines.markersize': 4.8, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


def two(): f, x = plt.subplots(2, 1, figsize=(4.7, 6.4)); f.subplots_adjust(hspace=.32); return f, *x


def letter(x, t, X=.018, Y=.955): x.text(X, Y, f'({t})', transform=x.transAxes, va='top', ha='left', fontsize=11.5, color=K)


# 1 perfect readout: small p against the theorem, and the crossing
f, a, b = two(); u = np.logspace(-2.1, -1.1, 60)
for d, (c, m) in C.items():
    w = np.array(D['flips'][d]); n = D['count'][d]; k = n['flips']; err = np.sqrt(w[:, 1] / w[:, 2]); a.plot(u, n['lost'] * u ** k, '--', color=c, lw=1.1); a.errorbar(w[:, 0], w[:, 1], err, fmt=m, color=c, label=rf'$d={d}$, line ${n["lost"]}\,p^{k}$', capsize=0)
    b.errorbar(w[:, 0], w[:, 1], err, fmt=m + '-', color=c, lw=.9, label=rf'$d={d}$'); print(d, 'program / first term at p = .01, .02:', w[:2, 1] / (n['lost'] * w[:2, 0] ** k), '+-', err[:2] / (n['lost'] * w[:2, 0] ** k))
a.set(xscale='log', yscale='log', xlabel=r'probability that a qubit flips, $p$', ylabel=r'state lost, $p_{\rm L}$', xlim=(.008, .16), ylim=(2e-5, .5)); a.legend(loc='lower right'); letter(a, 'a')
b.set(xlabel=r'probability that a qubit flips, $p$', ylabel=r'state lost, $p_{\rm L}$', xlim=(0, .15), ylim=(0, .28)); b.set_xticks([0, .05, .1, .15], ['0', '0.05', '0.10', '0.15']); b.legend(loc='lower right'); letter(b, 'b'); save(f, 'flips')

# 2 the readout is wrong too, ten rounds
f, a, b = two()
for x, i, t in ((a, 1, 'a'), (b, 2, 'b')):
    for d, (c, m) in C.items(): w = np.array(D['lies'][d]); g = w[:, i] > 0; x.errorbar(w[g, 0], w[g, i], np.sqrt(w[g, i] / 5000), fmt=m + '-', color=c, lw=.9, label=rf'$d={d}$')
    x.set(yscale='log', xlabel=r'probability of a flip and of a wrong readout, $p=q$', ylabel=r'state lost after ten rounds, $p_{\rm L}$', xlim=(0, .0425), ylim=(1e-4, 1)); x.legend(loc='lower right', title='each round alone' if i == 1 else 'all rounds compared', title_fontsize=9.5); letter(x, t)
save(f, 'rounds')
