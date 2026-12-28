"""figs.py: the data figures of the notes of Lecture 15, drawn from the files that sim/qft.py and sim/ions.py write.
   python figs.py qft.json ions.json OUTDIR
Symbols are those of the notes: n (qubits), N = 2^n, r (the step), y (outcome), P(y) (its probability), m (index of a peak; in the last figure 1/2^m is the smallest turn that is kept). Points and bars: programs. Lines: the theorems."""
import json, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
Q1, I1, OUT = *(json.load(open(f)) for f in sys.argv[1:3]), sys.argv[3]; B, O, V, P, K = '#0b5fa5', '#c4470f', '#17845a', '#6b3fa0', '#222222'
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True,
                     'ytick.right': True, 'xtick.minor.visible': True, 'ytick.minor.visible': True, 'xtick.major.size': 5, 'ytick.major.size': 5, 'xtick.minor.size': 2.5, 'ytick.minor.size': 2.5, 'legend.frameon': False, 'legend.fontsize': 9.5,
                     'legend.handlelength': 1.8, 'lines.linewidth': 1.4, 'lines.markersize': 4.6, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
none = lambda x: x.xaxis.set_minor_locator(matplotlib.ticker.NullLocator())


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


def two(): f, x = plt.subplots(2, 1, figsize=(4.7, 6.4)); f.subplots_adjust(hspace=.32); return f, *x


def letter(x, t, X=.018, Y=.955): x.text(X, Y, f'({t})', transform=x.transAxes, va='top', ha='left', fontsize=11.5, color=K)


def law(N, r):
    """P(y) of the theorems, averaged over the starts x0 = 0 ... r-1: a row of A inputs has the probability A/N"""
    y = np.arange(N); p = np.zeros(N)
    for x0 in range(r):
        A = len(range(x0, N, r)); d = r * y / N; s = np.sin(np.pi * d); full = abs(d - np.round(d)) < 1e-12
        p += np.where(full, A ** 2, np.sin(np.pi * A * d) ** 2 / np.where(full, 1, s ** 2)) / N ** 2
    return p


# 1. where the peaks appear
E = {(e['n'], e['r']): np.array(e['P']) for e in Q1['examples']}; f, a, b = two()
for r, m, c in ((4, 's', O), (10, 'o', B)): a.vlines(np.arange(64), 0, law(64, r), color=c, lw=1.6, alpha=.55); a.plot(np.arange(64), np.where(E[6, r] > 2e-3, E[6, r], np.nan), m, c=c, ms=4, label=f'$r={r}$')
a.set(xlim=(-1.5, 64), ylim=(0, .33), xlabel='$y$', ylabel='$P(y)$', xticks=range(0, 65, 16)); a.legend(loc='upper right', ncol=2); letter(a, 'a'); a.text(.10, .955, '$n=6$', transform=a.transAxes, va='top')
b.vlines(np.arange(1024), 0, law(1024, 10), color=B, lw=1.4, alpha=.55); e = E[10, 10]; w = e > 4e-3; b.plot(np.arange(1024)[w], e[w], 'o', c=B, ms=3.6, label='$r=10$'); b.plot(np.arange(10) * 102.4, np.full(10, -.004), '^', c=O, ms=5, clip_on=False, label='$mN/r$')
b.set(xlim=(-25, 1024), ylim=(-.009, .14), xlabel='$y$', ylabel='$P(y)$', xticks=range(0, 1025, 256)); b.legend(loc='upper right', ncol=2); letter(b, 'b'); b.text(.10, .955, '$n=10$', transform=b.transAxes, va='top'); save(f, 'peaks')
print('largest difference between program and theorem', {k: float(abs(E[k] - law(2 ** k[0], k[1])).max()) for k in E})

# 2. the outcome next to a peak; small turns left out
u = np.linspace(-.5, .5, 20001); mean = np.trapezoid(np.sinc(u) ** 2, u) if hasattr(np, 'trapezoid') else np.trapz(np.sinc(u) ** 2, u); f, a, b = two(); D = np.array(Q1['near']); C = np.array(Q1['cut'])
a.axhline(mean, c=V, label='average, large $r$'); a.axhline(4 / np.pi ** 2, c=O, ls='--', label='$4/\\pi^2$'); a.plot(D[:, 0], D[:, 1], 'o', c=V, label='program, average'); a.plot(D[:, 0], D[:, 2], 'o', mfc='none', c=B, label='program, smallest')
a.set(xlim=(3.5, 12.5), ylim=(0, 1.42), xlabel='$n$', ylabel='outcome next to a peak', xticks=range(4, 13), yticks=[0, .25, .5, .75, 1]); none(a); a.legend(loc='upper left', bbox_to_anchor=(.07, 1.0), ncol=2, columnspacing=1.0); letter(a, 'a')
b.axhline(C[-1, 2], c=V, lw=1.2); b.errorbar(C[:, 0], C[:, 2], C[:, 3], fmt='D', c=P, capsize=2)
for m, g, p, _ in C: b.annotate('%d' % g, (m, p), textcoords='offset points', xytext=(7, -12), fontsize=9.5, color=P)
b.set(xlim=(.5, 13), ylim=(0, .95), xlabel='$m$', ylabel='outcome next to a peak', xticks=range(1, 13)); none(b); letter(b, 'b'); save(f, 'near')
print('average %.4f, worst %.4f' % (mean, 4 / np.pi ** 2)); print(C.round(4))

# 3. the three ions
f, a, b = two(); y = np.arange(8); amp = {'2': (1, 3, 5, 7), '3': (1, 3, 4, 6)}
for x, r, t in ((a, '2', 'a'), (b, '3', 'b')):
    th = np.array([abs(np.exp(2j * np.pi * np.array(amp[r]) * k / 8).sum()) ** 2 / 32 for k in y]); R = I1['results'][r]
    for d, v, c, l in ((-.27, th, O, 'theorem'), (0, R['errors'], B, 'program with errors'), (.27, R['measured'], V, 'experiment')): x.bar(y + d, v, .25, color=c, label=l)
    x.set(xlim=(-.6, 7.6), ylim=(0, .88), xlabel='$y$', ylabel='$P(y)$', xticks=y); none(x); x.legend(loc='upper right'); letter(x, t); x.text(.10, .955, '$r=2$' if r == '2' else r'$r\approx3$', transform=x.transAxes, va='top'); print(r, th.round(3), np.round(R['errors'], 3))
save(f, 'ions')
