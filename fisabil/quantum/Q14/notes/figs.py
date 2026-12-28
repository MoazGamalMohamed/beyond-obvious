"""figs.py: the data figures of the notes of Lecture 14, drawn from the files that sim/bv.py and sim/simon.py write.
   python figs.py bv.json simon.json OUTDIR
Symbols are those of the notes: s (the hidden number), |s| (its number of ones), n (bits), N = 2^n, k (uses of the function), y (outcome), e2 and e_r (errors of a two-qubit gate and of a reading), epsilon (probability that a bit of the outcome is flipped). Points: programs. Lines: the theorems."""
import json, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
V1, S1, OUT = *(json.load(open(f)) for f in sys.argv[1:3]), sys.argv[3]; B, O, V, P, K = '#0b5fa5', '#c4470f', '#17845a', '#6b3fa0', '#222222'
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True,
                     'ytick.right': True, 'xtick.minor.visible': True, 'ytick.minor.visible': True, 'xtick.major.size': 5, 'ytick.major.size': 5, 'xtick.minor.size': 2.5, 'ytick.minor.size': 2.5, 'legend.frameon': False, 'legend.fontsize': 9.5,
                     'legend.handlelength': 1.8, 'lines.linewidth': 1.5, 'lines.markersize': 4.6, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


def two(): f, x = plt.subplots(2, 1, figsize=(4.7, 6.4)); f.subplots_adjust(hspace=.32); return f, *x


def letter(x, t, X=.018, Y=.955): x.text(X, Y, f'({t})', transform=x.transAxes, va='top', ha='left', fontsize=11.5, color=K)


# 1. the guessing game with published errors
f, a, b = two(); f.set_size_inches(4.7, 7.4); G = V1['game']; C = np.array(G['counts']) / G['shots']
im = a.imshow(np.where(C > 0, C, np.nan).T, origin='lower', cmap='viridis_r', norm=matplotlib.colors.LogNorm(1 / 600, 1), extent=(-.5, 63.5, -.5, 63.5)); q = f.colorbar(im, ax=a, pad=.02, shrink=.92); q.set_label('fraction of the games')
a.set(xlabel='$s$ (as a number)', ylabel='guess', xticks=[0, 16, 32, 48, 63], yticks=[0, 16, 32, 48, 63]); a.minorticks_off(); a.text(0, 1.03, '(a)', transform=a.transAxes, fontsize=11.5, color=K)
w = np.array([bin(j).count('1') for j in range(64)]); d = np.diag(C); m = [d[w == i].mean() for i in range(7)]; e = [np.sqrt(m[i] * (1 - m[i]) / (600 * (w == i).sum())) for i in range(7)]; u = np.linspace(0, 6, 50); law = lambda x: (1 - G['e2']) ** x * (1 - G['er']) ** 6
b.plot(u, law(u), '-', c=O, label=r'$(1-e_2)^{|s|}(1-e_r)^6$'); b.errorbar(range(7), m, e, fmt='o', c=B, capsize=2, label='program'); b.set(xlim=(-.3, 6.3), ylim=(.74, .93), xlabel='$|s|$', ylabel='probability to win'); b.xaxis.set_minor_locator(matplotlib.ticker.NullLocator()); b.legend(loc='upper right'); letter(b, 'b'); save(f, 'game')
print('game: program', np.round(m, 3), 'no error at all', np.round(law(np.arange(7)), 3), 'mean %.3f' % G['mean'])

# 2. how many uses?
f, a, b = two(); Q = np.array(S1['quantum']); D = np.array(S1['ordinary']); n = Q[:, 0]; th = np.array([sum(1 / (1 - 2. ** -j) for j in range(1, int(i))) for i in n])
a.plot(n, th, '-', c=V, label='theorem'); a.errorbar(n, Q[:, 1], Q[:, 2], fmt='o', c=V, capsize=2, label='program'); a.set(xlim=(1.5, 10.5), ylim=(0, 13), xlabel='$n$', ylabel=r'uses of the function, $\bar{k}$'); a.xaxis.set_minor_locator(matplotlib.ticker.NullLocator()); a.set_xticks(n); a.legend(loc='upper left', bbox_to_anchor=(.07, 1.0)); letter(a, 'a')
u = np.linspace(2, 21, 50); b.semilogy(u, np.sqrt(np.pi * 2 ** u / 2), '-', c=O, label=r'$\sqrt{\pi N/2}$'); b.semilogy(D[:, 0], D[:, 1], 's', c=O, label='ordinary, program'); b.semilogy(n, Q[:, 1], 'o', c=V, label='quantum, program'); b.set(xlim=(1, 21), ylim=(1, 6e3), xlabel='$n$', ylabel=r'uses of the function, $\bar{k}$', xticks=range(2, 21, 3)); b.legend(loc='upper left', bbox_to_anchor=(.07, 1.0)); letter(b, 'b'); save(f, 'uses')
for i in range(len(n)): print('n = %d: program %.2f (%.2f), theorem %.2f' % (n[i], Q[i, 1], Q[i, 2], th[i]))
for r in D: print('ordinary n = %d: program %.1f (%.1f), sqrt(pi N/2) %.1f' % (*r, np.sqrt(np.pi * 2 ** r[0] / 2)))

# 3. the example with three bits, and outcomes with errors
f, a, b = two(); E = S1['example']; y = np.arange(8); law = [.25 * (1 - bin(E['s'] & j).count('1') % 2) for j in y]; a.plot(y, law, 'o', mfc='none', c=P, ms=9, label='theorem'); a.plot(y, E['P'], 'o', c=V, label='program'); a.set(xlim=(-.5, 7.5), ylim=(-.02, .36), xlabel='$y$', ylabel='$P(y)$'); a.set_xticks(y, [f'{j:03b}' for j in y]); a.xaxis.set_minor_locator(matplotlib.ticker.NullLocator()); a.legend(loc='upper left', bbox_to_anchor=(.07, 1.0), ncol=2); letter(a, 'a')
for (e, r), m, c in zip(S1['noise'], 'osD^v', (K, V, B, P, O)): r = np.array(r); b.plot(r[:, 0], r[:, 1], m + '-', c=c, label=r'$\epsilon=%g$' % e)
b.set(xlim=(4, 68), ylim=(0, 1.45), xlabel='number of outcomes', ylabel='probability to find $s$', xticks=[8, 16, 24, 32, 48, 64]); b.xaxis.set_minor_locator(matplotlib.ticker.NullLocator()); b.legend(loc='upper left', bbox_to_anchor=(.07, 1.0), ncol=3, columnspacing=1.0); letter(b, 'b'); save(f, 'noise')
