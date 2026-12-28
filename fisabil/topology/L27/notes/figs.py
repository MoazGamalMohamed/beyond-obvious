"""figs.py: all figures of the notes of Lecture 27, drawn from the files written by the programs in sim/ (levels, zero, rooms, table, chains, clock, helium, problems) and from sim/resonances.json, sim/measured.json.
   python figs.py SIMDIR OUTDIR
Symbols are those of the notes: s (distance of two neighbouring levels divided by the mean distance), p(s) (its distribution), P(epsilon) (share of distances smaller than epsilon), n (how many numbers must vanish),
E_1 (distance of the level that is nearest to zero, divided by its median), phi (the angle that changes the parameters of a small system), N_- (number of levels below zero), Pf (Pfaffian), q (place of a class on the compass),
d (number of directions of the crystal), N (number of Majorana halves at one end), <r> (mean of the smaller of two neighbouring distances divided by the larger), C and C_in (heat capacity of the cell, and of the
inside of the liquid alone), T (temperature), a (size of the additional part, C - C_in in units of the inside, for one cell), rho (length of the vector of the n numbers), delta (size of one random step),
mu (chemical potential), t (hopping), C (Chern number), C_2 (second Chern number), m (mass)."""
import json, math, os, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, matplotlib.ticker
HERE = os.path.dirname(os.path.abspath(__file__)); SIM, OUT = sys.argv[1], sys.argv[2]; B, O, G, K, P, S, Y = '#0b5fa5', '#c4470f', '#17845a', '#222222', '#7a4fa3', '#8a9299', '#a8761a'; J = lambda n: json.load(open(f'{SIM}/{n}.json')); PI = np.pi
RES = json.load(open(os.path.join(HERE, '..', 'sim', 'resonances.json')))['energies']; MEAS = json.load(open(os.path.join(HERE, '..', 'sim', 'measured.json')))['helium']
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'legend.frameon': False, 'legend.fontsize': 9.5, 'lines.linewidth': 1.5, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
PT = dict(ls='', mfc='white', mew=1.2, ms=5); DOT = (0, (1, 2)); DASH = (0, (4, 3)); PAD = dict(fc='white', ec='none', pad=1.2, alpha=.85)
REAL = ['AI', 'BDI', 'D', 'DIII', 'AII', 'CII', 'C', 'CI']; TEN = ['A', 'AIII'] + REAL; NUM = dict(A=1, AIII=2, AI=1, BDI=1, D=1, DIII=2, AII=1, CII=4, C=3, CI=2)
SQ = dict(A=('0', '0'), AIII=('0', '0'), AI=('+', '0'), BDI=('+', '+'), D=('0', '+'), DIII=('-', '+'), AII=('-', '0'), CII=('-', '-'), C=('0', '-'), CI=('+', '-'))


def frame(n, height, w=4.6, gap=.30, **k): f, a = plt.subplots(n, 1, figsize=(w, height), squeeze=False, **k); f.subplots_adjust(hspace=gap); return f, a[:, 0]


def mark(a, low=(), right=(), c=K):
    for i, x in enumerate(a): x.text(.982 if i in right else .018, .045 if i in low else .955, f'({"abcde"[i]})', transform=x.transAxes, va='bottom' if i in low else 'top', ha='right' if i in right else 'left', fontsize=11.5, zorder=9, color=c)


def save(f, name): f.savefig(f'{OUT}/{name}.pdf', dpi=400); f.savefig(f'{OUT}/{name}.png', dpi=200); plt.close(f)


def few(x, axis='y'): getattr(x, axis + 'axis').set_minor_formatter(matplotlib.ticker.NullFormatter())


def wig(n):
    """(a, c) of p_n(s) = a s^(n-1) exp(-c s^2) with total one and mean one"""
    c = (math.gamma((n + 1) / 2) / math.gamma(n / 2)) ** 2; return 2 * c ** (n / 2) / math.gamma(n / 2), c


# ---- 1: three lists of levels; the distances of 24 nuclei; the share of small distances for nuclei and for three kinds of random matrices
L = J('levels'); f, a = frame(3, 9.6, gap=.30, gridspec_kw=dict(height_ratios=[1, 1.35, 1.5])); x = a[0]; rng = np.random.default_rng(12); u = np.array(RES['U238'][:28]); w = np.diff(u).mean(); u = (u - u[0]) / w; rain = np.sort(rng.uniform(0, 27, 28))
X = rng.normal(size=(200, 200)); e = np.linalg.eigvalsh((X + X.T) / 2)[86:114]; e = (e - e[0]) / np.diff(e).mean()
for i, (v, c, n) in enumerate(((rain, S, 'random numbers'), (u, O, r'$^{238}$U + neutron'), (e, B, 'random real matrix'))): x.vlines(v, 2 - i + .08, 2 - i + .62, color=c, lw=1.4); x.text(13.5, 2 - i + .80, n, color=c, ha='center', va='center')
x.set(xlim=(-1, 28), ylim=(0, 3.05), xlabel='energy / mean distance of neighbours', yticks=[]); x.minorticks_off(); x = a[1]; b = np.array(L['bins']); mid = (b[1:] + b[:-1]) / 2; g = np.linspace(0, 3.5, 300); a2, c2 = wig(2)
x.plot(g, np.exp(-g), c=S, ls=DASH); x.plot(g, a2 * g * np.exp(-c2 * g * g), c=B); x.errorbar(mid, L['nuclei']['p'], L['nuclei']['err'], c=O, marker='o', capsize=2, **{**PT, 'mfc': O, 'ms': 4}); x.set(xlim=(0, 3.5), ylim=(0, 1.05), xlabel='$s$', ylabel='$p(s)$')
x.text(1.42, .84, '24 nuclei', color=O); x.text(2.05, .37, '$p_2(s)$', color=B); x.text(.33, .80, r'$e^{-s}$', color=S, ha='left'); x = a[2]; s = np.array(L['nuclei']['s']); q = np.array([.05, .07, .1, .14, .2, .28, .4, .55])
for n, k, c, m in ((2, 'beta1', B, 's'), (3, 'beta2', G, '^'), (5, 'beta4', P, 'D')):
    an, cn = wig(n); h = np.logspace(-1.5, 0, 200); F = np.array([np.trapezoid(an * z ** (n - 1) * np.exp(-cn * z * z), z) for z in [np.linspace(0, v, 200) for v in h]]); x.loglog(h, F, c=c); e_, y_ = L[k]['share']; x.plot(e_, y_, c=c, marker=m, **PT); x.text({2: .075, 3: .105, 5: .215}[n], {2: 1.5e-3, 3: 2.4e-4, 5: 1.3e-4}[n], f'$n={n}$', color=c)
F = np.array([(s < v).mean() for v in q]); x.errorbar(q, F, np.sqrt(F / len(s)), c=O, marker='o', capsize=2, zorder=5, **{**PT, 'mfc': O, 'ms': 4.5}); h = np.logspace(-1.5, 0, 50); x.plot(h, 1 - np.exp(-h), c=S, ls=DASH)
x.set(xlim=(.03, 1), ylim=(1e-5, 1), xlabel=r'$\varepsilon$', ylabel=r'$P(\varepsilon)$'); x.text(.075, .115, 'random numbers', color=S, rotation=20); few(x); few(x, 'x'); mark(a, right=(1,)); save(f, 'distances')

# ---- 2: the levels of one random matrix of every class
Z = J('zero'); f, a = frame(1, 4.1, w=5.6); x = a[0]
for i, k in enumerate(TEN):
    v = np.array(Z[k]['levels']); v = v / abs(v).max(); c = Y if i < 2 else [B, G, O, P, K, P, O, G][i - 2]; done = set()
    for j, e in enumerate(v):
        twin = any(abs(e - y) < 1e-3 for l, y in enumerate(v) if l != j); r = round(float(e), 3)
        if twin and r not in done: done.add(r); x.plot([i - .38, i - .07], [e, e], c=c, lw=1.8); x.plot([i + .07, i + .38], [e, e], c=c, lw=1.8)
        elif not twin: x.plot([i - .32, i + .32], [e, e], c=c, lw=1.8)
    x.text(i, 1.17, '$' + SQ[k][0] + '$', ha='center', va='center'); x.text(i, 1.36, '$' + SQ[k][1] + '$', ha='center', va='center')
x.axhline(0, c=K, lw=.8, ls=DOT); x.axvline(1.5, c=S, lw=.8); x.axhline(1.07, c=S, lw=.6); x.set(xlim=(-1.15, 9.5), ylim=(-1.08, 1.47), xticks=range(10), ylabel=r'$E/\max|E|$', yticks=[-1, -.5, 0, .5, 1]); x.set_xticklabels(TEN); x.tick_params(axis='x', which='both', top=False, bottom=False); x.xaxis.set_minor_locator(matplotlib.ticker.NullLocator())
x.text(-.62, 1.17, r'$\mathcal{T}^2$', ha='center', va='center'); x.text(-.62, 1.36, r'$\mathcal{C}^2$', ha='center', va='center'); save(f, 'classes')

# ---- 3: walls and stones: how near does a level come to zero; the exponent for the ten classes
f, a = frame(2, 6.6, gap=.34); x = a[0]; h = np.logspace(-1.4, .1, 20)
for k, c, m in (('D', O, 'o'), ('AIII', Y, 's'), ('C', B, '^'), ('CII', P, 'D')):
    e, y = np.array(Z[k]['e']), np.array(Z[k]['share']); ok = y > 0; n = NUM[k]; x.loglog(e[ok], y[ok], c=c, marker=m, **PT); x.plot(h, y[2] * (h / e[2]) ** n, c=c, lw=1.1)
for k, e, y, c in (('D', .052, .043, O), ('AIII', .044, .0042, Y), ('C', .0435, 5.4e-4, B), ('CII', .215, 4.0e-4, P)): x.text(e, y, f'{k}: $n={NUM[k]}$', color=c, ha='left' if k != 'CII' else 'left', va='bottom' if k != 'CII' else 'top')
x.set(xlim=(.04, 1.2), ylim=(1e-5, 1.2), xlabel=r'$\varepsilon$', ylabel=r'share of systems with $E_1<\varepsilon$'); few(x); few(x, 'x'); x = a[1]
for i, k in enumerate(TEN): full = NUM[k] == 1; x.plot([i - .36, i + .36], [NUM[k]] * 2, c=S, lw=5, alpha=.45, solid_capstyle='butt'); x.errorbar([i], [Z[k]['n']], [Z[k]['error']], c=O if full else B, marker='o', capsize=2, **{**PT, 'mfc': O if full else 'white'})
x.axhline(1.5, c=K, lw=.8, ls=DOT); x.text(9.4, 1.38, 'one number', ha='right', va='top', color=O); x.text(9.4, 1.62, 'several numbers', ha='right', va='bottom', color=B); x.set(xlim=(-.6, 9.6), ylim=(.4, 4.6), xticks=range(10), yticks=[1, 2, 3, 4], ylabel='$n$', xlabel='class'); x.set_xticklabels(TEN); x.xaxis.set_minor_locator(matplotlib.ticker.NullLocator()); x.yaxis.set_minor_locator(matplotlib.ticker.NullLocator())
mark(a, right=(0,), low=(0,)); save(f, 'zero')

# ---- 4: three small systems whose parameters change slowly
R = J('rooms'); f, a = frame(3, 9.0, gap=.16, sharex=True); t = np.array(R['t']) / PI
for x, k, c, yl in zip(a, ('A', 'D', 'DIII'), (Y, O, P), (5.0, 5.0, 5.0)):
    E = np.array(R[k]['E']); x.plot(t, E, c=c, lw=1.0); x.axhline(0, c=K, lw=.8); x.set(xlim=(0, 2), ylim=(-yl, yl + (1.1 if k == 'A' else 0)), ylabel='$E$'); q = np.array(R[k]['mark']); [x.axvline(v / PI, c=S, lw=.6, ls=DOT, zorder=0) for v in (R[k]['touch'] or [])]
    if k == 'A': edges = [0, *np.array(R[k]['touch']) / PI, 2]; x.axhspan(5.0, 6.1, fc='white', ec='none', zorder=5); x.axhline(5.0, c=S, lw=.6, zorder=6); [x.text((l + r) / 2, 5.5, str(int(q[np.searchsorted(t, (l + r) / 2)])), ha='center', va='center', fontsize=9.5, zorder=7) for l, r in zip(edges, edges[1:]) if r - l > .03]; x.text(2.025, 5.5, '$N_-$', ha='left', va='center')
    if k == 'D': edges = [0, *np.array(R[k]['touch']) / PI, 2]; [x.axvspan(l, r, color=O, alpha=.13, lw=0, zorder=0) for l, r in zip(edges, edges[1:]) if q[np.searchsorted(t, (l + r) / 2)] > 0]
    x.text(.985, .045, k, transform=x.transAxes, ha='right', color=c, bbox=PAD)
i = a[2].inset_axes([.15, .715, .24, .17]); E = np.array(R['DIII']['E']); i.plot(t, E, c=P, lw=1.0); i.axhline(0, c=K, lw=.7); i.set(xlim=(1.115, 1.145), ylim=(-.28, .28), xticks=[], yticks=[-.2, 0, .2]); i.tick_params(labelsize=8); i.minorticks_off(); i.set_facecolor('white')
a[2].annotate('', (1.10, .35), (.80, 2.3), arrowprops=dict(arrowstyle='->', color=S, lw=.8)); a[2].set_xlabel(r'$\varphi/\pi$'); mark(a, low=(0, 1, 2)); save(f, 'rooms')

# ---- 5: the table as the computer found it
T = J('table'); f, a = plt.subplots(figsize=(5.8, 4.9)); COL = {'Z': '#f0c766', 'Z2': '#9fd0ea', '2Z': '#f1b3cb', '0': '#eef1f3'}; TX = {'Z': r'$\mathbb{Z}$', 'Z2': r'$\mathbb{Z}_2$', '2Z': r'$2\mathbb{Z}$', '0': ''}
for i, k in enumerate(TEN):
    y = 10 - i - (.35 if i > 1 else 0); a.text(-.95, y, k, ha='center', va='center'); a.text(-1.62, y, '' if i < 2 else str(i - 2), ha='center', va='center')
    for d in range(8): v = T['table'][k][d]; a.add_patch(plt.Rectangle((d - .46, y - .44), .92, .88, fc=COL[v], ec='white', lw=1)); a.text(d - (.0 if v == '0' else .12), y, TX[v] or '0', ha='center', va='center', color=S if v == '0' else K, fontsize=10 if v == '0' else 12.5); a.text(d + .40, y - .36, str(T['masses'][k][d]), ha='right', va='bottom', fontsize=7.5, color='#58636b')
for d in range(8): a.text(d, 10.85, str(d), ha='center', va='center')
a.text(-.95, 10.85, '$d$', ha='center', va='center'); a.text(-1.62, 10.85, '$q$', ha='center', va='center'); a.plot([-1.9, 7.5], [10.52, 10.52], c=K, lw=.9); a.plot([-1.9, 7.5], [8.32, 8.32], c=K, lw=.6); a.plot([-1.9, 7.5], [.12, .12], c=K, lw=.9); a.plot([-1.9, 7.5], [11.2, 11.2], c=K, lw=.9); a.set(xlim=(-1.95, 7.55), ylim=(.05, 11.25)); a.axis('off'); save(f, 'table')

# ---- 6: noisy chains: zero modes at the left end for one to four copies, class by class; the lowest levels of BDI and D
C = J('chains')['rows']; f, a = frame(2, 6.6, gap=.34); x = a[0]; sty = dict(CII=(P, 'D', '-'), BDI=(G, 's', '-'), AIII=(Y, '^', '--'), DIII=(B, 'v', '-'), D=(O, 'o', '-'), AII=(S, 'x', '-'))
for k, (c, m, ls) in sty.items(): x.plot([1, 2, 3, 4], C[k]['left'], c=c, marker=m, ls=ls, lw=1.2, mfc='white' if m != 'x' else c, mew=1.2, ms=6 if k != 'AIII' else 8, zorder=4 if k == 'BDI' else 3)
for k, xx, yy, ha in (('CII', 3.0, 6.75, 'right'), ('BDI, AIII', 3.45, 4.15, 'right'), ('DIII', 3.10, 1.95, 'left'), ('D', 2.95, 1.22, 'right'), ('A, AI, AII, C, CI', 4.1, -.80, 'right')): x.text(xx, yy, k, color={'CII': P, 'BDI, AIII': G, 'DIII': B, 'D': O}.get(k, S), ha=ha)
x.set(xlim=(.8, 4.2), ylim=(-1.1, 9), xticks=[1, 2, 3, 4], xlabel='number of copies', ylabel='zero modes at the left end'); x.xaxis.set_minor_locator(matplotlib.ticker.NullLocator()); x = a[1]
for k, c, off in (('BDI', G, -.21), ('D', O, .21)):
    for n in range(4):
        v = np.array(C[k]['low'][n]); z = C[k]['left'][n]; v = v[v < .62]
        for e in v[v > 1e-5]: [x.plot([n + 1 + off - .15, n + 1 + off + .15], [s * e, s * e], c=c, lw=1.5) for s in (1, -1)]
        x.plot([n + 1 + off + .075 * (j - (z - 1) / 2) for j in range(z)], [0] * z, c=c, ls='', marker='o', ms=5, zorder=5)
x.axhline(0, c=K, lw=.8, ls=DOT, zorder=0); [x.axvline(v, c=S, lw=.6) for v in (1.5, 2.5, 3.5)]; x.set(xlim=(.5, 4.5), ylim=(-.78, .78), xticks=[1, 2, 3, 4], xlabel='number of copies', ylabel='$E$'); x.xaxis.set_minor_locator(matplotlib.ticker.NullLocator()); x.text(.79, -.73, 'BDI', color=G, ha='center'); x.text(1.21, -.73, 'D', color=O, ha='center')
mark(a); save(f, 'chains')

# ---- 7: the clock of eight
C = J('clock'); N = np.array([int(k) for k in C]); r = np.array([C[str(n)]['r'] or np.nan for n in N]); er = np.array([C[str(n)]['err'] or np.nan for n in N]); g = np.array([C[str(n)]['ground'][0] for n in N]); f, a = frame(2, 5.9, gap=.12, sharex=True, gridspec_kw=dict(height_ratios=[1.6, 1])); x = a[0]
for v, n, c in ((.5307, 2, B), (.5996, 3, Y), (.6744, 5, P)): x.axhline(v, c=c, lw=1, ls=DASH); x.text(25.1, v, f'$n={n}$', color=c, ha='left', va='center')
ok = N >= 9; x.errorbar(N[ok], r[ok], er[ok], c=S, lw=.9, zorder=1)
for v, c in ((.5307, B), (.5996, Y), (.6744, P)): i = ok & (abs(r - v) < .03); x.errorbar(N[i], r[i], er[i], c=c, marker='o', capsize=2, **PT)
x.set(xlim=(7.4, 24.8), ylim=(.505, .715), ylabel=r'$\langle r\rangle$'); x = a[1]; ev = N % 2 == 0; x.plot(N[ev & (N >= 8)], g[ev & (N >= 8)], c=K, marker='o', lw=.9, mfc='white', mew=1.2, ms=6); x.set(ylim=(.5, 2.6), yticks=[1, 2], xticks=[8, 12, 16, 20, 24], xlabel='$N$', ylabel='lowest states'); x.yaxis.set_minor_locator(matplotlib.ticker.NullLocator())
for y in a: [y.axvline(v, c=S, lw=.7, ls=DOT, zorder=0) for v in (8, 16, 24)]
mark(a); save(f, 'clock')

# ---- 8: superfluid helium three: the ratio of the heat capacities; the additional part alone
H = J('helium'); D = H['gap']; ins = lambda T: (D / T) ** 1.5 * np.exp(-D / T); f, a = frame(2, 6.8, gap=.32); x = a[0]; g = np.linspace(.095, .205, 200)
for k, c, m, v in (('A', O, 'o', H['aA']), ('B', B, 's', H['aB'])): T, r = np.array(MEAS[k]['T']), np.array(MEAS[k]['C']); x.plot(g, 1 + v * g ** 2 / ins(g), c=c); x.plot(T, r, c=c, marker=m, **PT); a[1].loglog(T, (r - 1) * ins(T) / v, c=c, marker=m, **PT)
x.axhline(1, c=K, lw=.8, ls=DOT); x.set(xlim=(.1, .2), ylim=(.8, 3.7), xlabel='$T$ (mK)', ylabel=r'$C/C_{\mathrm{in}}$'); x.text(.1175, 1.95, 'cell A', color=O); x.text(.1475, 2.45, 'cell B', color=B); x = a[1]; g = np.linspace(.1, .21, 50); T0 = .135
x.plot(g, g ** 2, c=K); x.plot(g, T0 ** 2 * (g / T0) ** 0, c=S, ls=DASH, lw=1.1); x.plot(g, T0 ** 2 * (g / T0) ** -2, c=S, ls=DOT, lw=1.4); x.set(xlim=(.105, .205), ylim=(6e-3, 6.5e-2), xlabel='$T$ (mK)', ylabel=r'$(C-C_{\mathrm{in}})/a$  (mK$^2$)', xticks=[.12, .14, .16, .18, .2]); x.xaxis.set_major_formatter(matplotlib.ticker.ScalarFormatter()); few(x, 'x'); few(x); x.set_yticks([.01, .02, .04]); x.yaxis.set_major_formatter(matplotlib.ticker.ScalarFormatter())
x.text(.170, .0365, r'$T^{2}$', color=K); x.text(.190, .0196, r'$T^{0}$', color='#58636b'); x.text(.186, .0108, r'$T^{-2}$', color='#58636b'); mark(a, right=(0,)); save(f, 'helium')

# ---- 9 (problems): rows laid over each other; the push that comes from counting
Q = J('problems'); f, a = frame(2, 6.6, gap=.34); x = a[0]; g = np.linspace(.01, 3, 300); E1 = lambda s: math.erfc(math.sqrt(PI) * s / 2)
for M, c in (('1', B), ('2', G), ('4', O)):
    h = .004; k = int(M); y = [(E1((v + h) / k) ** k - 2 * E1(v / k) ** k + E1((v - h) / k) ** k) / h ** 2 for v in g]; x.plot(g, y, c=c); v = np.array(Q['p2'][M]['h']); s = np.arange(len(v)) * .1 + .05; x.plot(s[::2], v[::2], c=c, marker='o', **{**PT, 'ms': 4})
x.plot(g, np.exp(-g), c=S, ls=DASH); x.set(xlim=(0, 3), ylim=(0, 1.02), xlabel='$s$', ylabel='$p(s)$'); x.text(1.28, .70, 'one block', color=B); x.text(.13, .43, 'two', color=G, bbox=PAD); x.text(.17, .665, 'four', color=O, bbox=PAD); x.text(.17, .90, 'random numbers', color=S); x = a[1]
for n, c, m in (('2', B, 's'), ('3', G, '^'), ('5', P, 'D')): v = np.array(Q['p3'][n]); x.axhline(int(n) - 1, c=c, lw=1); x.errorbar(v[:, 0], v[:, 1], v[:, 2], c=c, marker=m, capsize=2, **PT); x.text(1.70, int(n) - 1 + .14, f'$n={n}$', color=c, ha='center')
x.set(xlim=(.4, 2.15), ylim=(0, 4.8), xlabel=r'$\rho$', ylabel=r'mean step $\times\,2\rho/\delta^2$'); mark(a, right=(0,)); save(f, 'push')

# ---- 10 (problems): Chern number of singlet and triplet pairs; second Chern number in four dimensions
f, a = frame(2, 6.2, gap=.36); x = a[0]
for k, c, m, l in (('singlet', B, 's', 'singlet'), ('triplet', O, 'o', 'triplet')): v = np.array(Q['p8'][k]); x.plot(v[:, 0], v[:, 1], c=c, marker=m, **PT)
for lo, hi, v in ((-6, -4, 0), (-4, 4, 2), (4, 6, 0)): x.plot([lo, hi], [v, v], c=B, lw=1)
for lo, hi, v in ((-6, -4, 0), (-4, 0, -1), (0, 4, 1), (4, 6, 0)): x.plot([lo, hi], [v, v], c=O, lw=1)
x.set(xlim=(-6, 6), ylim=(-1.7, 2.9), xlabel=r'$\mu/t$', ylabel='$C$', yticks=[-1, 0, 1, 2]); x.yaxis.set_minor_locator(matplotlib.ticker.NullLocator()); x.text(0, 2.25, 'singlet pairs', color=B, ha='center'); x.text(2, .45, 'triplet pairs', color=O, ha='center'); x = a[1]
for i, v in enumerate((0, 1, -3, 3, -1, 0)): x.plot([-6 + 2 * i, -4 + 2 * i], [v, v], c=G, lw=1.2)
v = Q['p11']; x.plot([q[0] for q in v], [q[2] for q in v], c=G, marker='o', **PT); x.set(xlim=(-6, 6), ylim=(-4, 4), xlabel='$m$', ylabel='$C_2$', yticks=[-3, -1, 0, 1, 3]); x.yaxis.set_minor_locator(matplotlib.ticker.NullLocator())
for y in a: y.axhline(0, c=S, lw=.6, ls=DOT, zorder=0)
[a[0].axvline(v, c=S, lw=.6, ls=DOT, zorder=0) for v in (-4, 0, 4)]; [a[1].axvline(v, c=S, lw=.6, ls=DOT, zorder=0) for v in (-4, -2, 0, 2, 4)]; mark(a); save(f, 'even')
print('figures written to', OUT)
