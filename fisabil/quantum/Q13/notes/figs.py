"""figs.py: the data figures of the notes of Lecture 13, drawn from the files that sim/liquid.py, sim/looks.py and sim/leftover.py write.
   python figs.py liquid.json looks.json leftover.json OUTDIR
Symbols are those of the notes: f1..f4 (the four functions of one bit), nu (frequency from the hydrogen line without coupling), r_z (Bloch vector of hydrogen), x (input), z (reading), n (bits of the input), N = 2^n, k (looks), w (inputs with the value 1), g(x) (what stays on the helper qubits). Points: programs. Lines: the theorems."""
import json, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
Q, D, W, OUT = *(json.load(open(f)) for f in sys.argv[1:4]), sys.argv[4]; B, O, V, P, K = '#0b5fa5', '#c4470f', '#17845a', '#6b3fa0', '#222222'
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True,
                     'ytick.right': True, 'xtick.minor.visible': True, 'ytick.minor.visible': True, 'xtick.major.size': 5, 'ytick.major.size': 5, 'xtick.minor.size': 2.5, 'ytick.minor.size': 2.5, 'legend.frameon': False, 'legend.fontsize': 9.5,
                     'legend.handlelength': 1.8, 'lines.linewidth': 1.5, 'lines.markersize': 4.6, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


def two(): f, x = plt.subplots(2, 1, figsize=(4.7, 6.4)); f.subplots_adjust(hspace=.32); return f, *x


def letter(x, t, X=.018, Y=.955): x.text(X, Y, f'({t})', transform=x.transAxes, va='top', ha='left', fontsize=11.5, color=K)


# 1. the liquid: the line of hydrogen for the four functions, and its Bloch vector on the way
f, a, b = two(); nu = np.array(Q['w']); COL = {'f1': B, 'f2': V, 'f3': O, 'f4': P}
for i, (k, c) in enumerate(COL.items()): y = np.array(Q['line'][k]); a.plot(nu, y + 2.6 * (3 - i), '-', c=c, lw=1.2); a.text(-290, 2.6 * (3 - i) + .22, f'$f_{k[1]}$: ' + ('constant' if i < 2 else 'balanced'), color=c, fontsize=10.5); a.axhline(2.6 * (3 - i), c=c, lw=.4)
a.axvline(Q['J'] / 2, c=K, ls=':', lw=1); a.text(Q['J'] / 2 + 8, 9.9, r'$J/2$', fontsize=10.5); a.set(xlim=(-300, 300), ylim=(-1.4, 11.2), xlabel=r'$\nu$ (Hz)', ylabel='hydrogen signal (shifted)', yticks=[]); letter(a, 'a')
for k in ('f1', 'f3'): q = np.array(Q['path'][k]); b.plot(q[:, 0] * 1e3, q[:, 3], '-', c=COL[k], label=f'$f_{k[1]}$')
b.set(xlim=(2.375, 2.455), ylim=(-1.12, 1.6), xlabel=r'$t$ (ms)', ylabel=r'$r_z$ of hydrogen'); b.legend(loc='upper left', bbox_to_anchor=(.07, 1.0), ncol=2); letter(b, 'b'); save(f, 'liquid')

# 2. one balanced function of four bits: its signs, and the probabilities of the readings
f, a, b = two(); F = np.array(D['example']['f']); x = np.arange(16); s = (-1.) ** F; name = [f'{k:04b}' for k in x]; up = s > 0
for m, c, l in ((up, B, r'$f(x)=0$'), (~up, O, r'$f(x)=1$')): a.vlines(x[m], 0, s[m], color=c, lw=2); a.plot(x[m], s[m], 'o', c=c, label=l)
a.axhline(0, c=K, lw=.8); a.set(xlim=(-.7, 15.7), ylim=(-1.3, 1.95), ylabel=r'$(-1)^{f(x)}$', yticks=[-1, 0, 1]); a.set_xlabel(r'$x$'); a.legend(loc='upper left', bbox_to_anchor=(.07, 1.0), ncol=2)
dot = np.array([[bin(i & j).count('1') % 2 for j in x] for i in x]); b.plot(x, ((-1.) ** dot @ s / 16) ** 2, 'o', mfc='none', c=P, ms=9, label=r'$|a_z|^2$, theorem'); b.plot(x, D['example']['P'], 'o', c=V, label='program')
b.set(xlim=(-.7, 15.7), ylim=(-.02, .37), xlabel=r'$z$', ylabel=r'$P(z)$'); b.legend(loc='upper left', bbox_to_anchor=(.07, 1.0), ncol=2)
for p, t in ((a, 'a'), (b, 'b')): p.set_xticks(x, name, rotation=90, fontsize=8.5); p.xaxis.set_minor_locator(matplotlib.ticker.NullLocator()); letter(p, t)
f.subplots_adjust(hspace=.42); save(f, 'signs')

# 3. how many looks?
f, a, b = two(); L = np.array(D['looks']); n = L[:, 0]; N = 2 ** n; a.semilogy(n, N / 2 + 1, '-', c=O); a.semilogy(n, L[:, 3], 's', c=O, label='ordinary, certain: $N/2+1$'); a.semilogy(n, 3 - 4 / (N + 2), '-', c=B); a.semilogy(n, L[:, 1], 'o', c=B, label='ordinary, balanced $f$: average'); a.semilogy(n, 0 * n + 1, 'D-', c=V, lw=1, label='quantum')
a.set(xlim=(.6, 10.4), ylim=(.6, 4e4), xlabel=r'$n$', ylabel='uses of the function'); a.xaxis.set_minor_locator(matplotlib.ticker.NullLocator()); a.set_xticks(n); a.legend(loc='upper left', bbox_to_anchor=(.07, 1.0)); letter(a, 'a')
q = np.array(D['wrong']); k = q[:, 0].astype(int); M = 1024; pk = [np.prod([(M / 2 - j) / (M - j) for j in range(1, i)]) for i in k]; b.semilogy(k, pk, '-', c=P, label=r'$P_k$, theorem'); b.semilogy(k, q[:, 1], 'o', c=P, label='program'); print('k = 11: program %.6f, theorem %.6f' % (q[10, 1], pk[10])); b.axhline(1e-3, c=K, ls=':', lw=1)
b.set(xlim=(.6, 12.4), ylim=(2e-4, 6), xlabel=r'$k$', ylabel='probability to be wrong', xticks=k); b.xaxis.set_minor_locator(matplotlib.ticker.NullLocator()); b.legend(loc='upper right'); letter(b, 'b'); save(f, 'looks')

# 4. functions without the promise, and boxes that leave something behind
f, a, b = two(); q = np.array(D['between']); u = np.linspace(0, 1, 200); a.plot(u, (1 - 2 * u) ** 2, '-', c=B, label=r'$(1-2w/N)^2$'); a.plot(q[:, 0], q[:, 1], 'o', c=B, label='program'); a.set(xlim=(-.03, 1.03), ylim=(-.05, 1.42), xlabel=r'$w/N$', ylabel=r'$P(0\ldots0)$'); a.legend(loc='upper left', bbox_to_anchor=(.07, 1.0), ncol=2); letter(a, 'a')
b.plot([0, 1], [0, 1], '-', c=K, lw=1)
for kind, m, c in (('constant', 'o', V), ('balanced', '^', O)):
    law = [sum((sum((-1) ** v for v, h in zip(F, g) if h == r) / len(F)) ** 2 for r in set(g)) for F, g in W['rest ' + kind]]; P0 = W[kind + ' left']; print(kind, 'largest difference between program and theorem %.0e, mean %.2f' % (max(abs(np.array(law) - P0)), np.mean(P0))); b.plot(law, P0, m, mfc='none', c=c, label=kind + r' $f$')
b.set(xlim=(-.03, 1.03), ylim=(-.05, 1.42), xlabel=r'$P(0\ldots0)$, theorem', ylabel=r'$P(0\ldots0)$, program'); b.legend(loc='upper left', bbox_to_anchor=(.07, 1.0), ncol=2); letter(b, 'b'); save(f, 'clean')
