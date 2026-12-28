"""figs.py: all figures of the notes of Lecture 30, drawn from the files written by the programs in sim/ (angle, telegraph, torus, toric, decoder, haldane, fibonacci).
   python figs.py SIMDIR OUTDIR
Symbols are those of the notes: gamma (Berry phase, |gamma| / 2 pi is a number of full turns), I (current), t (time), Phi / (m phi_0) (flux in the area, in units of one full turn of the wave), N (number of electrons or atoms), E - E_0 (energy above the ground state),
delta E (spread of the lowest states), f (strength of the field on every qubit), S (entanglement entropy in units of ln 2), k (nodes around the patch), p (probability of an error on one edge), L (width of the net), J (coupling), S^z_i (spin of atom i along z), h (alternating field), n (number of exchanges)."""
import json, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, matplotlib.ticker
SIM, OUT = sys.argv[1], sys.argv[2]; B, O, G, K, P, S, Y = '#0b5fa5', '#c4470f', '#17845a', '#222222', '#7a4fa3', '#8a9299', '#a8761a'; J = lambda n: json.load(open(f'{SIM}/{n}.json')); PI = np.pi
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'legend.frameon': False, 'legend.fontsize': 9.5, 'lines.linewidth': 1.5, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
PT = dict(ls='', mfc='white', mew=1.2, ms=5); DASH = (0, (4, 3)); PAD = dict(fc='white', ec='none', pad=1.2, alpha=.85); INT = matplotlib.ticker.MaxNLocator(integer=True)


def frame(n, height, w=4.6, gap=.30, **k): f, a = plt.subplots(n, 1, figsize=(w, height), squeeze=False, **k); f.subplots_adjust(hspace=gap); return f, a[:, 0]


def mark(a, low=(), right=(), c=K):
    for i, x in enumerate(a): x.text(.982 if i in right else .018, .045 if i in low else .955, f'({"abcde"[i]})', transform=x.transAxes, va='bottom' if i in low else 'top', ha='right' if i in right else 'left', fontsize=11.5, zorder=9, color=c, bbox=PAD)


def save(f, name): f.savefig(f'{OUT}/{name}.pdf', dpi=400); f.savefig(f'{OUT}/{name}.png', dpi=200); plt.close(f)


# 1: the phase of a quasihole that goes round: the running sum, and what others inside or outside change
A = {k: J('a_' + k) for k in ('alone', 'around', 'outside', 'cluster', 'half', 'exchange')}; f, a = frame(2, 6.6, gap=.30)
for k, c, t, y in (('alone', K, 'alone', None), ('outside', G, 'one outside', None), ('around', O, 'one inside', None)): d = A[k]; x = np.array(d['t']); s = np.concatenate([[0], np.cumsum(d['steps'])]); x = np.linspace(0, 1, len(s)); a[0].plot(x, s, color=c, lw=2.6 if k == 'alone' else 1.5, ls=DASH if k == 'outside' else '-', alpha=.45 if k == 'alone' else 1)
a[0].text(.42, 2.95, 'alone, or one outside', ha='right', color=G); a[0].text(.62, 2.05, 'one inside', color=O); a[0].axhline(A['alone']['free'], color=S, lw=.9, ls=DASH); a[0].text(.03, 4.72, '$N_{\\mathrm{in}}$ without quasihole', color='#5d666d', va='top'); a[0].set(xlim=(0, 1), ylim=(0, 5.6), xlabel='part of the circle', ylabel='$|\\gamma|/2\\pi$')
base = A['alone']; rows = [('one\noutside', A['outside'], base, 1, 0, G), ('exchange', A['exchange'], A['half'], 2, -1 / 6, P), ('one\ninside', A['around'], base, 1, -1 / 3, O), ('three\ninside', A['cluster'], base, 1, -1, B)]
for i, (t, d, b, w, v, c) in enumerate(rows): y = d['turns'] - w * b['turns']; e = np.hypot(d['error'], w * b['error']); a[1].plot([i - .32, i + .32], [v, v], color=c, lw=1.2, ls=DASH); a[1].errorbar(i, y, 3 * e, color=c, capsize=3, **{**PT, 'ms': 6})
for v, t, i in ((-1 / 6, '$-\\frac{1}{6}$', 1), (-1 / 3, '$-\\frac{1}{3}$', 2), (-1, '$-1$', 3), (0, '$0$', 0)): a[1].text(i + .37, v, t, va='center', fontsize=13)
a[1].set(xlim=(-.6, 3.75), ylim=(-1.18, .17), ylabel='$\\Delta|\\gamma|/2\\pi$'); a[1].set_xticks(range(4), [r[0] for r in rows]); a[1].xaxis.set_minor_locator(matplotlib.ticker.NullLocator()); mark(a, low=(1,), right=()); a[0].texts[-1].set_position((.018, .955)); save(f, 'angle')

# 2: the current that jumps between m values, and the curves that a separate search finds
T = J('telegraph'); C3 = [O, B, G, P, Y]; f, a = frame(3, 8.4, gap=.34)
for x, k, m in ((a[0], 'third', 3), (a[1], 'fifth', 5)): d = T[k]; g = np.array(d['g']); x.plot(np.arange(len(g)) / len(g) * 50, g, color='#2a3a42', lw=.5); n = np.array(d['n']) % m; [x.text(51, g[n == r].mean(), str(r), color=C3[r], va='center', fontsize=11) for r in range(m) if (n == r).any()]; [x.axhline(g[n == r].mean(), color=C3[r], lw=1.1, ls=DASH) for r in range(m) if (n == r).any()]; x.set(xlim=(0, 50), xlabel='$t$ (minutes)', ylabel='$I$ (arb. units)', ylim=(g.min() - .08, g.max() + .16))
d = T['third']; u, g, n = np.array(d['gate']), np.array(d['g2']), np.array(d['n2']) % 3; h = np.linspace(u.min(), u.max(), 600)
for r in range(3): s = n == r; a[2].plot(u[s], g[s], '.', color=C3[r], ms=2.6); M = np.stack([np.ones(s.sum()), np.cos(2 * PI * u[s]), np.sin(2 * PI * u[s])], 1); c = np.linalg.lstsq(M, g[s], rcond=None)[0]; a[2].plot(h, c[0] + c[1] * np.cos(2 * PI * h) + c[2] * np.sin(2 * PI * h), color=C3[r], lw=1); 
a[2].set(xlim=(u.min(), u.max()), ylim=(g.min() - .06, g.max() + .16), xlabel='$\\Phi/m\\phi_0$', ylabel='$I$ (arb. units)'); mark(a); save(f, 'telegraph')

# 3: electrons that repel each other on a torus: three lowest states, and what impurities do to them
R = J('torus')['rows']; f, a = frame(2, 6.6, gap=.30); pos = 0; six = {r['shape']: r for r in R if r['N'] == 6}; tick = []
for i, (q, key, c) in enumerate((('square', 'clean', B), ('square', 'one', B), ('thin', 'clean', O), ('thin', 'one', O))): v = np.array(six[q][key]); a[0].hlines(v, i - .3, i + .3, color=c, lw=1.4); tick.append(q + '\n' + ('clean' if key == 'clean' else 'impurities'))
a[0].set(xlim=(-.6, 3.6), ylabel='$E-E_0\\;(e^2/4\\pi\\varepsilon\\ell)$'); a[0].set_ylim(-.008, None); a[0].set_xticks(range(4), tick); a[0].xaxis.set_minor_locator(matplotlib.ticker.NullLocator())
for q, c, m in (('thin', O, 's'), ('square', B, 'o')): r = [x for x in R if x['shape'] == q]; a[1].errorbar([x['N'] for x in r], [np.mean(x['split']) for x in r], [np.std(x['split']) / np.sqrt(len(x['split'])) for x in r], marker=m, color=c, capsize=3, **{**PT, 'ms': 6})
a[1].set(yscale='log', xlim=(2.6, 6.4), ylim=(1e-3, .4), xlabel='$N$', ylabel='$\\delta E\\;(e^2/4\\pi\\varepsilon\\ell)$'); a[1].text(4.5, .16, 'thin', color=O, ha='center'); a[1].text(4.6, .0105, 'square', color=B, ha='center'); a[1].xaxis.set_major_locator(INT); a[1].xaxis.set_minor_locator(matplotlib.ticker.NullLocator()); mark(a); save(f, 'torus')

# 4: the toric code: levels in a random field, their spread, the entropy of patches
T = J('toric'); f, a = frame(3, 8.4, gap=.34); F = [0] + [r['f'] for r in T['field']]; V = np.array([T['clean']] + [r['levels'] for r in T['field']])
for i in range(6): a[0].plot(F, V[:, i], 'o' if i < 4 else 's', color=B if i < 4 else O, **{**PT, 'ms': 6})
a[0].text(.1, .45, 'four lowest states', color=B, ha='center'); a[0].text(.1, 3.75, 'next two', color=O, ha='center'); a[0].set(xlim=(-.02, .22), ylim=(-.5, 4.7), xlabel='$f$', ylabel='$E-E_0$')
s = V[1:, 3]; h = np.array([.04, .25]); a[1].loglog(F[1:], s, 'o', color=B, **{**PT, 'ms': 6}); a[1].loglog(h, s[1] * (h / .1) ** 3, color=S, lw=1.1, ls=DASH, zorder=0); a[1].text(.135, .0018, '$\\propto f^{3}$', color='#5d666d', fontsize=12); a[1].set(xlim=(.04, .25), ylim=(6e-5, .04), xlabel='$f$', ylabel='$\\delta E$'); a[1].xaxis.set_major_locator(matplotlib.ticker.FixedLocator([.05, .1, .2])); a[1].xaxis.set_major_formatter(matplotlib.ticker.FixedFormatter(['0.05', '0.1', '0.2'])); a[1].xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
k = np.array([r['around'] for r in T['patches']]); h = np.array([0, 26]); a[2].plot(h, h, color=S, lw=1.1, ls=DASH); a[2].plot(h, h - 1, color=G); a[2].plot(k, [r['S'] for r in T['patches']], 'o', color=G, **{**PT, 'ms': 6}); a[2].text(10.2, 13.2, '$S=k$', color='#5d666d', ha='right'); a[2].text(14.5, 10.5, '$S=k-1$', color=G); a[2].set(xlim=(0, 26), ylim=(-1.5, 26), xlabel='$k$', ylabel='$S\\;(\\ln 2)$'); mark(a); save(f, 'toric')

# 5: repair of errors from the ends of the strings alone
D = J('decoder'); f, a = frame(1, 3.4)
for i, (L, y, c, m) in enumerate(zip(D['sizes'], D['fail'], (Y, G, B, O), 'osD^')): y = np.array(y); s = y > 0; a[0].semilogy(np.array(D['p'])[s], y[s], marker=m, color=c, lw=1.2, mfc='white', ms=5, label=f'$L={L}$')
a[0].legend(loc='lower right', bbox_to_anchor=(.985, .02)); a[0].axvline(.10, color=S, lw=.9, ls=DASH, zorder=0); a[0].set(xlim=(.015, .135), ylim=(3e-4, 1), xlabel='$p$', ylabel='probability of failure'); save(f, 'decoder')

# 6: the chain of spins 1: gaps of ring and open row, place of the spin, alternating field
H = J('haldane'); f, a = frame(3, 8.4, gap=.34); r = H['ring']; w = H['row']; a[0].plot([x[0] for x in r], [x[1] for x in r], 's', color=B, **{**PT, 'ms': 6}); a[0].plot([x['N'] for x in w], [x['singlet_triplet'] for x in w], 'o', color=O, **{**PT, 'ms': 6}); a[0].plot([x['N'] for x in w], [x['next'] for x in w], '^', color=G, **{**PT, 'ms': 6}); a[0].axhline(.41, color=S, lw=1.1, ls=DASH, zorder=0)
a[0].text(8.4, 1.18, 'open row: next state', color=G); a[0].text(9.2, .60, 'ring', color=B); a[0].text(3.3, .10, 'open row: spread of four', color=O); a[0].set(xlim=(3, 13), ylim=(0, 2), xlabel='$N$', ylabel='energy $(J)$')
z = H['sz']; x = np.arange(1, 13); a[1].axhline(0, color=S, lw=.8); a[1].vlines(x, 0, z, color=P, lw=2.2); a[1].plot(x, z, 'o', color=P, **{**PT, 'ms': 6}); a[1].axvline(6.5, color=S, lw=.9, ls=DASH); a[1].text(4.2, .47, 'sum $\\frac{1}{2}$', ha='center', fontsize=12); a[1].text(8.8, .47, 'sum $\\frac{1}{2}$', ha='center', fontsize=12); a[1].set(xlim=(0, 13), ylim=(-.42, .68), xlabel='$i$', ylabel='$\\langle S^{z}_{i}\\rangle$')
G2 = H['stag']; V = np.array([q['levels'][:6] for q in G2]); hh = [q['h'] for q in G2]
for i in range(6): a[2].plot(hh, V[:, i], 'o' if i < 4 else 's', color=O if i < 4 else G, **{**PT, 'ms': 5})
a[2].text(.12, .10, 'four lowest states at $h=0$', color=O); a[2].text(.03, 1.32, 'next two', color=G); a[2].set(xlim=(-.03, .43), ylim=(-.12, 2.3), xlabel='$h\\;(J)$', ylabel='$E-E_0\\;(J)$'); mark(a, right=(0,), low=(1,)); save(f, 'haldane')

# 7: every braid of three particles: number of different turns, and the angle that is still missing
W = J('fibonacci'); f, a = frame(2, 6.2, gap=.30); n = np.arange(len(W['majorana']['count']))
for k, c, m in (('fibonacci', G, 'o'), ('majorana', P, 's')): a[0].semilogy(n, W[k]['count'], color=c, marker=m, lw=1.2, mfc='white', ms=5); a[1].semilogy(n, W[k]['random'], color=c, marker=m, lw=1.2, mfc='white', ms=5)
a[0].text(8, 9e3, 'Fibonacci', color=G, ha='right'); a[0].text(9, 42, 'Majorana: 24', color=P); a[1].text(7.4, 9.0, 'Fibonacci', color=G, ha='right'); a[1].text(9, 50, 'Majorana', color=P)
a[0].set(xlim=(-.5, 13.5), ylim=(.7, 1e6), xlabel='number of exchanges', ylabel='different turns'); a[1].set(xlim=(-.5, 13.5), ylim=(2, 200), xlabel='number of exchanges', ylabel='missing angle (degrees)'); a[1].yaxis.set_major_locator(matplotlib.ticker.FixedLocator([3, 10, 30, 100])); a[1].yaxis.set_major_formatter(matplotlib.ticker.FixedFormatter(['3', '10', '30', '100'])); mark(a, low=(1,)); save(f, 'braids')
