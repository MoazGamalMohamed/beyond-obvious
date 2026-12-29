"""figs.py: the data figures of the notes of Lecture 25, drawn from the file that sim/codes.py writes and from the published numbers in sim/measured.json.
   python figs.py codes.json measured.json OUTDIR
Symbols are those of the notes: p (probability that one qubit gets X, Y or Z), p_L (probability that the stored state is lost), gamma (probability that a qubit relaxes from 1 to 0). Points: program or measurement. Lines: the theorem on two errors."""
import json, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
D, M, OUT = json.load(open(sys.argv[1])), json.load(open(sys.argv[2])), sys.argv[3]; B, O, V, P, K = '#0b5fa5', '#c4470f', '#17845a', '#6b3fa0', '#222222'
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True,
                     'ytick.right': True, 'xtick.minor.visible': True, 'ytick.minor.visible': True, 'xtick.major.size': 5, 'ytick.major.size': 5, 'xtick.minor.size': 2.5, 'ytick.minor.size': 2.5, 'legend.frameon': False, 'legend.fontsize': 9.5,
                     'legend.handlelength': 1.8, 'lines.linewidth': 1.4, 'lines.markersize': 4.8, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


def two(): f, x = plt.subplots(2, 1, figsize=(4.7, 6.4)); f.subplots_adjust(hspace=.32); return f, *x


def letter(x, t, X=.018, Y=.955): x.text(X, Y, f'({t})', transform=x.transAxes, va='top', ha='left', fontsize=11.5, color=K)


# 1 the three codes, and a real process: relaxation
f, a, b = two(); u = np.logspace(-2.4, -.6, 100); a.loglog(u, u, '--', color=K, lw=1, label=r'one qubit, $p$')
for n, c, k, t in (('seven', O, '^', 'seven qubits'), ('nine', B, 'o', 'nine qubits'), ('five', V, 's', 'five qubits')):
    good, tot = D['pairs'][n]; c2 = (tot - good) / 9; w = np.array(D['noise'][n]); v = u[u < .09]; a.loglog(v, c2 * v ** 2, color=c, lw=1.1, label=rf'{t}, ${c2:.3g}\,p^2$'); a.loglog(w[:, 0], w[:, 1], k, color=c, mfc='none' if n != 'nine' else c); print(n, 'two errors give', c2, 'p^2; program / line at p = .01, .02:', w[1:3, 1] / (c2 * w[1:3, 0] ** 2))
a.set(xlabel=r'probability of an error in one qubit $p$', ylabel=r'state lost, $p_{\rm L}$', xlim=(.004, .25), ylim=(1e-4, .6)); a.legend(loc='lower right'); letter(a, 'a')
w = np.array(D['relax']); b.loglog(w[:, 0], w[:, 2], 's--', color=K, mfc='none', lw=.9, label='one qubit'); b.loglog(w[:, 0], w[:, 1], 'o-', color=B, lw=.9, label='nine qubits, with repair')
b.set(xlabel=r'probability to relax from 1 to 0, $\gamma$', ylabel='mean loss of the state', xlim=(.008, .25), ylim=(2e-4, .2)); b.legend(loc='lower right'); letter(b, 'b'); save(f, 'loss')

# 2 the ions
f, a, b = two(); i = np.arange(4); a.bar(i, M['wrong'], .55, color=[O, O, B, B], edgecolor=K, lw=.8); a.set(ylabel='helper outcome is wrong (%)', ylim=(0, 40), xlim=(-.6, 3.6)); a.set_xticks(i, ['12', '13', '10', '11']); a.set_xlabel('helper ion, in the order of measurement'); a.tick_params(axis='x', which='minor', bottom=False, top=False)
for j, v in enumerate(M['wrong']): a.text(j, v + 1, f'{v:g}', ha='center')
letter(a, 'a'); t = [600, 27, 78, 300]; b.bar(i, t, .55, color=[K, B, B, V], edgecolor=K, lw=.8, log=True); b.set(ylabel=r'time the superposition lasts (ms)', ylim=(8, 2500), xlim=(-.6, 3.6)); b.set_xticks(i, ['one ion', 'nine ions,\nno repair', 'nine ions,\nrepaired', 'nine ions,\nerrors thrown']); b.tick_params(axis='x', which='minor', bottom=False, top=False)
for j, v in enumerate(t): b.text(j, v * 1.15, f'{v}', ha='center')
letter(b, 'b'); save(f, 'ions')
