"""figs.py: the data figures of the notes of Lecture 17, drawn from the files that sim/shor.py, sim/order.py and sim/ions.py write.
   python figs.py shor.json order.json ions.json OUTDIR
Symbols are those of the notes: N (number to factor), r (order), t (counting qubits), m (outcome), P(m) (its probability), g (share of good bases), n (bits of N). Points and bars: programs. Lines: the theorems."""
import json, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
S, D, I, OUT = *(json.load(open(f)) for f in sys.argv[1:4]), sys.argv[4]; B, O, V, P, K = '#0b5fa5', '#c4470f', '#17845a', '#6b3fa0', '#222222'
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True,
                     'ytick.right': True, 'xtick.minor.visible': True, 'ytick.minor.visible': True, 'xtick.major.size': 5, 'ytick.major.size': 5, 'xtick.minor.size': 2.5, 'ytick.minor.size': 2.5, 'legend.frameon': False, 'legend.fontsize': 9.5,
                     'legend.handlelength': 1.8, 'lines.linewidth': 1.4, 'lines.markersize': 4.6, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


def two(): f, x = plt.subplots(2, 1, figsize=(4.7, 6.4)); f.subplots_adjust(hspace=.32); return f, *x


def letter(x, t, X=.018, Y=.955): x.text(X, Y, f'({t})', transform=x.transAxes, va='top', ha='left', fontsize=11.5, color=K)


def integers(ax): ax.xaxis.set_minor_locator(matplotlib.ticker.NullLocator())


# 1 the outcomes: N = 21, a = 2, t = 9 (program: Fourier transform of the list of remainders; circles: the mixture of r phase estimations); the five ions with a = 7
f, a, b = two(); M, r = 512, 6; m = np.arange(M); law = np.zeros(M)
for s in range(r): d = M * s / r - m; z = np.sin(np.pi * d / M); law += np.divide(np.sin(np.pi * d) ** 2, M ** 2 * z ** 2, out=np.ones(M), where=abs(z) > 1e-12) / r
prog = np.array(S['p21']['P']); print('N = 21: largest difference between program and theorem', abs(prog - law).max())
a.vlines(m, 0, prog, color=B, lw=1.6, label='program'); q = law > .01; a.plot(m[q], law[q], 'o', mfc='none', mec=O, mew=1.3, ms=5.5, label='theorem')
for s in range(r): a.text(M * s / r + (9 if s else 12), .182, rf'${s}/{r}$', ha='center', color=V, fontsize=10)
a.set(xlabel=r'outcome $m$', ylabel=r'$P(m)$', xlim=(-14, 512), ylim=(0, .26)); a.legend(loc='upper right', ncol=2); letter(a, 'a')
x = np.arange(8); ion = np.array(I['paper']['7']); b.bar(x - .2, I['P']['7'], .38, color=B, alpha=.55, label='program'); b.bar(x + .2, ion, .38, color=O, alpha=.75, label='experiment, 2016'); b.plot(x, [.25 * (k % 2 == 0) for k in x], '_', color=K, ms=17, mew=1.4, label='theorem')
b.set(xlabel=r'outcome $m$', ylabel=r'$P(m)$', xlim=(-.6, 7.6), ylim=(0, .42)); integers(b); b.legend(loc='upper right', ncol=2); letter(b, 'b'); save(f, 'outcomes')

# 2 the share of good bases for all products of two different odd primes below 2000, counted, with the exact values of the theorem; the share of wrong orders when the counting register is too short
f, a, b = two(); G = np.array(D['good']['curve']); v = lambda n: (n & -n).bit_length() - 1


def law(N):
    p = next(p for p in range(3, N, 2) if N % p == 0); c, d = sorted((v(p - 1), v(N // p - 1))); return 1 - (4 ** c + 2) / (3 * 2 ** (c + d))


exact = np.array([law(int(N)) for N in G[:, 0]]); print('good bases: largest difference between count and theorem', abs(exact - G[:, 1]).max())
a.plot(G[:, 0], exact, 'o', mfc='none', mec=O, mew=.9, ms=5.2, label='theorem'); a.plot(G[:, 0], G[:, 1], '.', color=B, ms=3.6, label='counted'); a.axhline(.5, color=K, ls='--', lw=1.2); a.text(1960, .475, 'smallest possible value', ha='right', va='top', fontsize=9.5)
a.set(xlabel=r'number $N$', ylabel=r'share of good bases $g$', xlim=(0, 2000), ylim=(.4, 1.16)); a.legend(loc='upper right', ncol=2); letter(a, 'a')
for N, c, k in ((15, B, 'o'), (33, O, 's'), (91, V, '^'), (187, P, 'D')): e = np.array([[z, w] for n, t, z, w in D['grid'] if n == N]); b.plot(e[:, 0], e[:, 1], k + '-', color=c, lw=1, label=rf'$N={N}$')
b.axvline(0, color=K, ls='--', lw=1.2); b.set(xlabel=r'$t-\log_2N^2$', ylabel='share of fractions read wrongly', xlim=(-8.3, 2.6), ylim=(-.03, 1.18)); b.legend(loc='lower left'); letter(b, 'b'); save(f, 'bases')

# 3 the runs of the quantum computer until the factors are found; the length of the ring against the multiplications of the circuit
f, a, b = two(); h = np.array(S['all']['hist'][1:]); h = h / S['all']['games']; k = np.arange(1, len(h) + 1); a.bar(k, h, .66, color=B, alpha=.5); a.axvline(S['all']['runs'], color=V, ls='--'); a.text(S['all']['runs'] + .25, .27, f"mean {S['all']['runs']:.1f}", color=V)
a.set(xlabel='runs of the circuit until both factors are found', ylabel='share of all games', xlim=(.3, 15.7), ylim=(0, .32)); a.set_xticks(range(1, 16, 2)); integers(a); letter(a, 'a', .93)
L = np.array(D['length']); u = np.linspace(9, 33, 50); fit = np.polyfit(L[:, 0], np.log2(L[:, 1]), 1); print('length of the ring ~ 2^(slope n), slope', fit[0]); b.semilogy(L[:, 0], L[:, 1], 'o', color=O, label=r'median order $r$'); b.semilogy(u, 2 ** (u - 4), ':', color=O, label=r'$2^n/16$'); b.semilogy(L[:, 0], L[:, 2], 's', color=B, label=r'multiplications in the circuit, $2n$')
b.semilogy(u, 2 * u, '-', color=B, lw=1); b.set(xlabel=r'bits $n$ of the number', ylabel='steps', xlim=(9, 33), ylim=(1, 1e11)); b.legend(loc='upper left', bbox_to_anchor=(.06, 1)); letter(b, 'b'); save(f, 'cost')
