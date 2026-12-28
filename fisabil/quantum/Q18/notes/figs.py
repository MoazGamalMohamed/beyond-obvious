"""figs.py: the data figures of the notes of Lecture 18, drawn from the files that sim/mult.py, sim/garbage.py and sim/cost.py write.
   python figs.py mult.json garbage.json cost.json OUTDIR
Symbols are those of the notes: N (number to factor), n (its bits), m (outcome), P(m) (its probability), p (probability of an error in one gate), G (number of gates), S (share of outcomes on the peaks). Points and bars: programs, experiment and published estimates. Lines: the theorems."""
import json, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
T, J, C, OUT = *(json.load(open(f)) for f in sys.argv[1:4]), sys.argv[4]; B, O, V, P, K = '#0b5fa5', '#c4470f', '#17845a', '#6b3fa0', '#222222'
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True,
                     'ytick.right': True, 'xtick.minor.visible': True, 'ytick.minor.visible': True, 'xtick.major.size': 5, 'ytick.major.size': 5, 'xtick.minor.size': 2.5, 'ytick.minor.size': 2.5, 'legend.frameon': False, 'legend.fontsize': 9.5,
                     'legend.handlelength': 1.8, 'lines.linewidth': 1.4, 'lines.markersize': 4.6, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


def two(): f, x = plt.subplots(2, 1, figsize=(4.7, 6.4)); f.subplots_adjust(hspace=.32); return f, *x


def letter(x, t, X=.018, Y=.955): x.text(X, Y, f'({t})', transform=x.transAxes, va='top', ha='left', fontsize=11.5, color=K)


def integers(ax): ax.xaxis.set_minor_locator(matplotlib.ticker.NullLocator())


# 1 the leftover bits: N = 21, a = 2, t = 9 with and without them (program: ordinary bits followed for every x); lines: 1/2^t and the peaks of Lecture 17
f, a, b = two(); m = np.arange(512); r = 6; law = np.zeros(512)
for s in range(r): d = 512 * s / r - m; z = np.sin(np.pi * d / 512); law += np.divide(np.sin(np.pi * d) ** 2, 512 ** 2 * z ** 2, out=np.ones(512), where=abs(z) > 1e-12) / r
clean, left = np.array(J['21 clean']['P']), np.array(J['21 compare']['P']); print('N = 21: largest difference from the theorem, with uncomputation', abs(clean - law).max(), ', without', abs(left - 1 / 512).max())
a.vlines(m, 0, clean, color=B, lw=1.6, label='program'); q = law > .01; a.plot(m[q], law[q], 'o', mfc='none', mec=O, mew=1.3, ms=5.5, label='theorem'); a.set(xlabel=r'outcome $m$', ylabel=r'$P(m)$', xlim=(-14, 512), ylim=(0, .23)); a.legend(loc='upper right', ncol=2, title='with uncomputation', title_fontsize=9.5); letter(a, 'a')
k = m[::16]; b.plot(k, 1e3 * left[::16], 'o', color=B, label='program'); b.axhline(1e3 / 512, color=O, label=r'theorem, $2^{-t}$'); b.set(xlabel=r'outcome $m$', ylabel=r'$10^3\,P(m)$', xlim=(-14, 512), ylim=(0, 4)); b.legend(loc='upper right', ncol=2, title='with leftover bits', title_fontsize=9.5); letter(b, 'b'); save(f, 'leftover')

# 2 errors: the chance that G gates have no error (random numbers against the law); the whole algorithm for N = 15 with random errors after the gates
f, a, b = two(); g = np.geomspace(60, 6000, 200)
for p, c, k in ((1e-3, B, 'o'), (3e-3, O, 's')): z = [x for x in C['chance'] if x[0] == p]; a.semilogx(g, (1 - p) ** g, color=c, lw=1.2); a.semilogx([x[1] for x in z], [x[2] for x in z], k, color=c, label=rf'$p={round(p * 1e3)}\times10^{{-3}}$')
a.set(xlabel=r'number of gates $G$', ylabel='probability of no error', xlim=(60, 6000), ylim=(0, 1.08)); a.legend(loc='upper right'); letter(a, 'a', .018, .13)
z = T['noise'][1:]; x, y, G = np.array([w['p'] for w in z]), np.array([w['even'] for w in z]), z[0]['gates']; e = np.sqrt(y * (1 - y) / z[0]['copies']); u = np.geomspace(6e-5, 1.6e-2, 200)
F = np.arange(10, G, 1.); h = F[np.argmin([(((.5 + .5 * np.exp(-f0 * x) - y) / e) ** 2).sum() for f0 in F])]; print('noise: G', G, ', gates whose error matters (fit)', h, 'share', h / G)
b.errorbar(x, y, e, fmt='o', color=B, capsize=2.5, label=r'program, $G=1644$'); b.semilogx(u, (1 - u) ** G, color=O, label=r'safe bound $(1-p)^G$'); b.semilogx(u, .5 + .5 * np.exp(-h * u), ':', color=B, label=rf'$\frac{{1}}{{2}}(1+e^{{-pG^\prime}})$, $G^\prime={h:.0f}$'); b.axhline(.5, color=K, ls='--', lw=1.1)
b.text(6.6e-5, .455, 'random numbers', fontsize=9.5, va='top'); b.set(xlabel=r'probability $p$ of an error in one gate', ylabel=r'share $S$ of outcomes on the peaks', xlim=(6e-5, 1.6e-2), ylim=(0, 1.32)); b.legend(loc='upper right', fontsize=9); letter(b, 'b'); save(f, 'errors')

# 3 the size: gates of one multiplication, Toffoli gates of the algorithm, qubits; the published estimates of the machine
f, a, b = two(); n = np.geomspace(3.5, 5000, 200); q = np.array([x for x in C['carry']], float); a.loglog(n, 10 * n ** 3, color=O, lw=1.2); a.loglog(q[:, 0], q[:, 3], 's', color=O, label=r'Toffoli gates, $10n^3$')
t = np.array([[4, T['test15'][2]], [5, T['test21'][2]], [6, T['test35'][2]]]); a.loglog(n, 4 * n ** 3 + 14 * n ** 2 + 17 * n, color=B, lw=1.2, ls='--'); a.loglog(t[:, 0], t[:, 1], 'o', color=B, label='one multiplication by turns'); a.loglog(n, 2 * n + 3, color=V, lw=1.2); a.loglog(q[:, 0], q[:, 1], '^', color=V, label=r'qubits, $2n+3$')
a.set(xlabel=r'bits $n$ of the number', ylabel='number', xlim=(3.5, 5000), ylim=(4, 1e16)); a.legend(loc='upper left', bbox_to_anchor=(.07, 1)); a.set_yticks([1e2, 1e5, 1e8, 1e11, 1e14]); letter(a, 'a')
w = C['papers']; b.semilogy([x[0] for x in w], [x[1] for x in w], 'o-', color=P, lw=1); names = ('surface code', 'surface code', 'surface code', 'LDPC code'); off = ((8, 2), (-6, -13), (-8, -4), (-8, -4))
for x, s, d in zip(w, names, off): b.annotate(s, x[:2], d, textcoords='offset points', fontsize=9, ha='left' if d[0] > 0 else 'right')
b.set(xlabel='year of the estimate', ylabel='physical qubits for 2048 bits', xlim=(2010, 2028), ylim=(3e4, 5e9)); b.xaxis.set_major_locator(matplotlib.ticker.MultipleLocator(4)); letter(b, 'b', .93); save(f, 'size')
