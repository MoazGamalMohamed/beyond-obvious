"""figs.py: the data figures of the notes of Lecture 23, drawn from the files that sim/one.py, sim/two.py and sim/replay.py write.
   python figs.py one.json two.json replay.json measured.json OUTDIR
Symbols are those of the notes: m (number of gates), P (probability of the expected result), f (factor of one gate), A and C (from the reading), r (error of a gate), f_1 and f_2 (factors without and with the controlled Z between the random gates). Points: programs or measurements. Lines: the theorems."""
import json, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
D, T, R, M, OUT = *(json.load(open(f)) for f in sys.argv[1:5]), sys.argv[5]; B, O, V, P, K = '#0b5fa5', '#c4470f', '#17845a', '#6b3fa0', '#222222'
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True,
                     'ytick.right': True, 'xtick.minor.visible': True, 'ytick.minor.visible': True, 'xtick.major.size': 5, 'ytick.major.size': 5, 'xtick.minor.size': 2.5, 'ytick.minor.size': 2.5, 'legend.frameon': False, 'legend.fontsize': 9.5,
                     'legend.handlelength': 1.8, 'lines.linewidth': 1.4, 'lines.markersize': 4.6, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


def two(): f, x = plt.subplots(2, 1, figsize=(4.7, 6.4)); f.subplots_adjust(hspace=.32); return f, *x


def letter(x, t, X=.018, Y=.955): x.text(X, Y, f'({t})', transform=x.transAxes, va='top', ha='left', fontsize=11.5, color=K)


def height(D, f): m, y = np.array(D).T; return np.linalg.lstsq(np.c_[f ** m, np.ones_like(m)], y, rcond=None)[0]       # A and C fitted, the factor f taken from the paper


# 1 the two experiments
f, a, b = two(); X, Z = M['oxford'], M['cz']; l, k = np.array(X['gates']), np.array(X['errors']); u = np.linspace(0, 32000, 100); a.plot(u / 1e3, 1e3 * (.5 - (.5 - R['reading']) * (1 - 2 * R['gate']) ** u), color=O, label=r'$\frac{1}{2}-(\frac{1}{2}-a)(1-2r)^m$'); a.errorbar(l / 1e3, k / 3, yerr=k ** .5 / 3, fmt='o', color=B, label='measured, one ion (2025)'); a.set(xlabel=r'number of gates $m$ (thousands)', ylabel='wrong results (per thousand)', xlim=(-1, 32), ylim=(0, 9.5)); a.legend(loc='upper left', bbox_to_anchor=(.07, 1)); letter(a, 'a')
u = np.linspace(0, 86, 200)
for n, r, c, m, ls, t in (('reference', Z['r_ref'], B, 'o', '-', r'random gates, $f_1$'), ('interleaved', Z['r_int'], O, 's', '--', r'with controlled $Z$, $f_2$')): F = 1 - 4 * r / 3; A, C = height(Z[n], F); q = np.array(Z[n]).T; b.plot(u, A * F ** u + C, ls, color=c, lw=1.1); b.plot(*q, m, color=c, ms=3.6, mfc='none' if m == 's' else c, label=t); print(n, 'f %.4f A %.3f C %.3f, largest distance of a point from the line %.3f' % (F, A, C, abs(A * F ** q[0] + C - q[1]).max()))
b.set(xlabel=r'number of random gates $m$', ylabel=r'$P$', xlim=(0, 86), ylim=(0, .95)); b.legend(loc='upper right'); letter(b, 'b', .018, .12); save(f, 'paper')

# 2 the same error again and again, or in random directions
f, a = plt.subplots(figsize=(4.7, 3.4)); g = D['grow']; m = np.array(g['m']); s = np.sin(np.radians(.5)) ** 2; u = np.geomspace(.9, 200, 300); a.loglog(u, np.sin(u * np.radians(.5)) ** 2, color=O, label=r'$\sin^2(m\theta/2)$'); a.loglog(m, g['same'], 's', mfc='none', mec=O, label='same gate'); a.loglog(u, 2 * s / 3 * u + s, '--', color=B, label=r'$r\,m+\sin^2(\theta/2)$'); a.loglog(m, g['random'], 'o', color=B, label='random gates'); print('random gates: largest relative difference', abs(np.array(g['random']) / (2 * s / 3 * m + s) - 1).max())
a.set(xlabel=r'number of gates $m$', ylabel='probability of the wrong result', xlim=(.9, 200), ylim=(4e-5, 3)); a.legend(loc='upper left'); save(f, 'grow')

# 3 benchmarking of one qubit: three detectors, five errors
f, a, b = two(); m = np.array(D['bench']['m']); u = np.linspace(0, 640, 300)
for d, c, k, ls in zip(D['detector'], (V, B, O), 'o^s', ('-', '-.', '--')): a.plot(u, d['A'] * d['p'] ** u + d['B'], ls, color=c, lw=1.1); a.plot(m, d['y'], k, color=c, mfc='none' if k == 's' else c, label='wrong: %g of 0, %g of 1' % (d['up'], d['down']))
a.set(xlabel=r'number of gates $m$', ylabel=r'$P$', xlim=(0, 640), ylim=(.4, 1.02)); a.legend(loc='upper right'); letter(a, 'a', .018, .12); b.plot([0, 6], [0, 6], color=K, lw=.9)
for n, c, k, t in (('angle', O, 'o', 'rotation about X'), ('phase', V, 's', 'rotation about Z'), ('relax', B, '^', r'$T_1$ and $T_2$'), ('all', P, 'D', 'both kinds'), ('loss', K, 'v', 'shorter vector')): w = D['bench'][n]; b.errorbar(1e3 * w['direct'], 1e3 * w['r'], yerr=1e3 * w['dr'], fmt=k, color=c, label=t, ms=5.4); print(n, 'benchmark/definition', w['r'] / w['direct'])
b.set(xlabel=r'$r$ from the definition ($10^{-3}$)', ylabel=r'$r$ from random gates ($10^{-3}$)', xlim=(0, 6), ylim=(0, 6)); b.legend(loc='lower right'); letter(b, 'b'); save(f, 'bench')

# 4 two qubits: the controlled Z between random gates
f, a, b = two(); m, w = np.array(T['m']), T['random']; u = np.linspace(0, 185, 300)
for n, c, k, ls, t in (('reference', B, 'o', '-', r'random gates, $f_1$'), ('interleaved', O, 's', '--', r'with controlled $Z$, $f_2$')): q = w[n]; a.plot(u, q['A'] * q['p'] ** u + q['B'], ls, color=c, lw=1.1); a.plot(m, q['y'], k, color=c, mfc='none' if k == 's' else c, label=t)
a.set(xlabel=r'number of random gates $m$', ylabel=r'$P$', xlim=(0, 185), ylim=(.2, 1)); a.legend(loc='upper right'); letter(a, 'a', .018, .12)
for i, n in enumerate(('random', 'systematic')): w = T[n]; b.bar(i - .17, 1e3 * w['direct'], .3, color='#b9c3c9', edgecolor=K, lw=.8, label='from the definition' if i == 0 else None); b.bar(i + .17, 1e3 * w['r'], .3, yerr=2e3 * w['dr'], color=B, edgecolor=K, lw=.8, capsize=3, label=r'from $f_1$ and $f_2$' if i == 0 else None)
b.set(ylabel=r'error of the controlled $Z$ ($10^{-3}$)', xlim=(-.6, 1.6), ylim=(0, 8)); b.minorticks_off(); b.set_xticks([0, 1], ['random error', 'with a systematic phase']); b.legend(loc='upper right'); letter(b, 'b'); save(f, 'cz')

# 5 the Oxford experiment played 600 times
f, a = plt.subplots(figsize=(4.7, 3.1)); x = np.array(R['runs']) * 1e7; a.hist(x, bins=np.arange(0, 3.4, .2), color=B, edgecolor='white', lw=.8); a.axvline(1.5, color=O); a.axvspan(1.1, 1.9, color=O, alpha=.16, lw=0); a.set(xlabel=r'gate error found in one run ($10^{-7}$)', ylabel='number of runs', xlim=(0, 3.2), ylim=(0, 140)); a.text(1.96, 122, r'paper: $1.5\pm0.4$', color=O, fontsize=10.5); print('runs inside the paper\'s bar', np.mean(abs(x - 1.5) < .4)); save(f, 'replay')
