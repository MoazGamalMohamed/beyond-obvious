"""figs.py: the data figures of the notes of Lecture 12, drawn from the files that sim/recipes.py, sim/bath.py and sim/twins.py write.
   python figs.py recipes.json bath.json twins.json OUTDIR
Symbols are those of the notes: r (Bloch vector of one half), gamma (angle of the pair cos(gamma)|00> + sin(gamma)|11>), c (coherence), n (number of spins around the qubit), g (coupling), S and S_2 (entropy in bits), L (number of sites of the part), P(m) (probability of m atoms on one site). Points: programs. Lines: the theorems."""
import json, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
Q, D, W, OUT = *(json.load(open(f)) for f in sys.argv[1:4]), sys.argv[4]; B, O, V, P, K = '#0b5fa5', '#c4470f', '#17845a', '#6b3fa0', '#222222'; BIT = np.log(2)
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True,
                     'ytick.right': True, 'xtick.minor.visible': True, 'ytick.minor.visible': True, 'xtick.major.size': 5, 'ytick.major.size': 5, 'xtick.minor.size': 2.5, 'ytick.minor.size': 2.5, 'legend.frameon': False, 'legend.fontsize': 9.5,
                     'legend.handlelength': 1.8, 'lines.linewidth': 1.5, 'lines.markersize': 4.6, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


def two(): f, x = plt.subplots(2, 1, figsize=(4.7, 6.4)); f.subplots_adjust(hspace=.32); return f, *x


def letter(x, t, X=.018, Y=.955): x.text(X, Y, f'({t})', transform=x.transAxes, va='top', ha='left', fontsize=11.5, color=K)


# 1. one half of a pair, and two copies of it
f, a, b = two(); g = np.array([h['g'] for h in Q['half']]); u = np.linspace(0, 45, 100); a.plot(u, np.cos(2 * np.radians(u)), '-', c=B, label=r'$r_z=\cos2\gamma$'); a.plot(g, [h['z']['z'] for h in Q['half']], 'o', c=B, label=r'$r_z$, second qubit measured along $z$')
a.plot(g, [h['x']['z'] for h in Q['half']], 's', mfc='none', c=O, ms=8, label=r'$r_z$, second qubit measured along $x$'); a.plot(g, [h['x']['x'] for h in Q['half']], '^', c=V, label=r'$r_x$'); a.axhline(0, c=V, lw=1)
a.set(xlim=(-2, 47), ylim=(-.12, 1.95), xlabel=r'$\gamma$ (degrees)', ylabel='average result of the first qubit'); a.legend(loc='upper left', bbox_to_anchor=(.07, 1.0)); letter(a, 'a')
t = np.array(Q['twins']); r = np.cos(2 * np.radians(t[:, 0])); u = np.linspace(0, 1, 100); b.plot(u, (1 + u ** 2) / 2, '-', c=P, label=r'$\mathrm{Tr}\,\rho^2=(1+|r|^2)/2$'); b.errorbar(r, 1 - 2 * t[:, 1], 2 * t[:, 2], fmt='o', c=P, label=r'$1-2P(\Psi^-)$, two copies, program')
b.set(xlim=(-.03, 1.03), ylim=(.46, 1.08), xlabel=r'$|r|$', ylabel=r'$\mathrm{Tr}\,\rho^2$'); b.legend(loc='upper left', bbox_to_anchor=(.07, 1.0)); letter(b, 'b'); save(f, 'half')

# 2. the coherence of a qubit among other spins
f, a, b = two(); t = np.array(D['t']); c = lambda L: np.hypot(*np.array(L)[:, :2].T); u = np.linspace(0, 6, 300); a.plot(u, abs(np.cos(D['g'][0] * u)), '-', c=P, label=r'$|\cos gt|$'); a.plot(t[::2], c(D['one'])[::2], 'o', c=P, label='1 spin, program'); a.plot(t, c(D['many']), '-s', c=O, ms=3.6, lw=1, label='9 spins, program')
a.set(xlim=(0, 6), ylim=(0, 1.65), xlabel=r'$t$ (units of $\hbar$/coupling)', ylabel=r'$2|c|$'); a.legend(loc='upper left', bbox_to_anchor=(.07, 1.0)); letter(a, 'a')
n = np.array(D['n']); k = (n[:, 0] @ n[:, 1]) / (n[:, 0] @ n[:, 0]); print('loss of ln(2|c|) for each spin: %.3f' % -k); b.plot([0, 8.5], [0, -8.5 * k], '-', c=K, lw=1.1, label=r'proportional to $n$'); b.plot(n[:, 0], -n[:, 1], 'o', c=O, label='average over random couplings, program')
b.set(xlim=(0, 8.5), ylim=(0, .68), xlabel=r'$n$', ylabel=r'$-\ln(2|c|)$ at $t=0.4$'); b.legend(loc='upper left', bbox_to_anchor=(.07, 1.0)); letter(b, 'b'); save(f, 'bath')

# 3. six atoms: entropy of the parts and of the whole
f, a, b = two(); t = np.array(W['t'])
for k, col in (('1', O), ('2', B), ('3', P), ('6', V)): a.plot(t, np.array(W['S2'][k]) / BIT, '-', c=col, label=f'$L={k}$')
a.set(xlim=(0, 20), ylim=(-.15, 5.8), xlabel=r'$t$ (ms)', ylabel=r'$S_2$ (bits)'); a.legend(loc='upper left', bbox_to_anchor=(.07, 1.0), ncol=4, columnspacing=1.1, handlelength=1.3); letter(a, 'a')
k = np.arange(7); b.plot(k, np.array([0, *W['size_hot']]) / BIT, '--s', c=O, label='hot body'); b.plot(k, np.array([0, *W['size']]) / BIT, '-o', c=V, label='isolated row, average over time'); b.set(xlim=(-.2, 6.2), ylim=(-.3, 9.8), xlabel=r'$L$', ylabel=r'$S_2$ (bits)', xticks=k); b.xaxis.set_minor_locator(matplotlib.ticker.NullLocator())
b.legend(loc='upper left', bbox_to_anchor=(.07, 1.0)); letter(b, 'b'); save(f, 'row')

# 4. atoms on one site; even and odd
f, a, b = two(); m = np.arange(7); w = .38; a.bar(m - w / 2, W['site'], w, color=V, label='isolated row, average over time'); a.bar(m + w / 2, W['hot'], w, color=O, label='hot body with the same energy'); a.plot(m, W['cold'], 'D', c=B, ms=4, label='lowest energy')
a.set(xlim=(-.6, 5.6), ylim=(0, .78), xlabel=r'$m$', ylabel=r'$P(m)$'); a.xaxis.set_minor_locator(matplotlib.ticker.NullLocator()); a.legend(loc='upper left', bbox_to_anchor=(.07, 1.0)); letter(a, 'a')
q = np.array(W['twins']); b.plot(q[:, 0], q[:, 4], '-', c=P, label=r'$\mathrm{Tr}\,\rho^2$, one site'); b.plot(q[:, 0], q[:, 1], 'o', c=P, label='even minus odd, one site'); b.plot(q[:, 0], q[:, 6], '-', c=V, label=r'$\mathrm{Tr}\,\rho^2$, whole row'); b.plot(q[:, 0], q[:, 3], 's', c=V, label='even minus odd, whole row')
b.set(xlim=(-.3, 12.3), ylim=(0, 2.15), xlabel=r'$t$ (ms)', ylabel='average'); b.legend(loc='upper left', bbox_to_anchor=(.07, 1.0)); letter(b, 'b'); save(f, 'atoms')
