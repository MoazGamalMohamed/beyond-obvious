"""figs.py: all figures of the notes of Lecture 28, drawn from the files written by the programs in sim/ (mirror, axis, hourglass, corner, catalogue).
   python figs.py SIMDIR OUTDIR
Symbols are those of the notes: E (energy), k (momentum along the line that is named in the caption), k_z (momentum along the axis of the rotation), k_c (place of the crossing), Delta (smallest gap),
s (share of the coupling that breaks the mirror), g (eigenvalue of the glide), c (length of the cell), gamma and lambda (hoppings inside a cell and between cells), Q (size of the charge in one quarter of the sheet, in units of e),
nu_x (centre of a cloud in the cell, from the Wilson loop along x), C (Chern number)."""
import json, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, matplotlib.ticker
SIM, OUT = sys.argv[1], sys.argv[2]; B, O, G, K, P, S, Y = '#0b5fa5', '#c4470f', '#17845a', '#222222', '#7a4fa3', '#8a9299', '#a8761a'; J = lambda n: json.load(open(f'{SIM}/{n}.json')); PI = np.pi
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'legend.frameon': False, 'legend.fontsize': 9.5, 'lines.linewidth': 1.5, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
PT = dict(ls='', mfc='white', mew=1.2, ms=5); DASH = (0, (4, 3)); PAD = dict(fc='white', ec='none', pad=1.2, alpha=.85)


def frame(n, height, w=4.6, gap=.30, **k): f, a = plt.subplots(n, 1, figsize=(w, height), squeeze=False, **k); f.subplots_adjust(hspace=gap); return f, a[:, 0]


def mark(a, low=(), right=(), c=K):
    for i, x in enumerate(a): x.text(.982 if i in right else .018, .045 if i in low else .955, f'({"abcde"[i]})', transform=x.transAxes, va='bottom' if i in low else 'top', ha='right' if i in right else 'left', fontsize=11.5, zorder=9, color=c, bbox=PAD)


def save(f, name): f.savefig(f'{OUT}/{name}.pdf', dpi=400); f.savefig(f'{OUT}/{name}.png', dpi=200); plt.close(f)


# 1: the face of a crystal: levels on the mirror line with the mirror and without; the gap against the share of the coupling that breaks it
m = J('mirror'); k = np.array(m['k']); f, a = frame(3, 8.4, gap=.32); on = np.array(m['mirror'][0]['levels']); off = np.array(m['none'][0]['levels']); k0 = m['mirror'][0]['at'][0]
fine = np.linspace(k[0], k[-1], 561)
for j, sgn in ((1, 1), (2, -1)):
    for lo, hi, plus in ((-.7, -k0, 1), (-k0, 0, -1), (0, k0, 1), (k0, .7, -1)):
        q = (fine >= lo - 1e-9) & (fine <= hi + 1e-9); a[0].plot(fine[q], np.interp(fine[q], k, on[:, j]), color=O if plus * sgn > 0 else B, lw=2)
a[0].text(-.52, -.44, '$m=+\\mathrm{i}$', color=O); a[0].text(-.62, .26, '$m=-\\mathrm{i}$', color=B)
for j in (1, 2): a[1].plot(k, off[:, j], color=K, lw=1.8)
for x in a[:2]: x.set(xlim=(-.7, .7), ylim=(-.52, .4), xlabel='$k$', ylabel='$E$')
t = np.array(m['tilt']); a[2].plot(t[:, 0], t[:, 1], 'o', color=G, **{**PT, 'ms': 6}); c = (t[1:, 0] @ t[1:, 1]) / (t[1:, 0] @ t[1:, 0]); a[2].plot([0, 1.05], [0, 1.05 * c], color=S, ls=DASH, zorder=0); a[2].set(xlim=(-.04, 1.05), ylim=(-.01, .27), xlabel='$s$', ylabel='$\\Delta$'); mark(a, right=(0, 1)); save(f, 'mirror')

# 2: the axis of Na3Bi: the two bands, and the gap that random terms open
d = J('axis'); k = np.array(d['k']); E = np.array(d['levels']); kc = d['kc']; f, a = frame(2, 6.2, gap=.30); inn = np.abs(k) < kc; lo, hi = E[:, 0], E[:, 3]
a[0].plot(k, np.where(inn, lo, hi), color=Y, lw=2); a[0].plot(k, np.where(inn, hi, lo), color=P, lw=2); a[0].text(0, -.10, '$j=\\pm\\frac{1}{2}$', color=Y, ha='center'); a[0].text(0, .045, '$j=\\pm\\frac{3}{2}$', color=P, ha='center')
for z in (-kc, kc): a[0].plot(z, np.interp(z, k, lo), 'o', color=K, **{**PT, 'ms': 7}); a[0].text(z, np.interp(z, k, lo) + .055, '$%sk_{\\mathrm{c}}$' % ('-' if z < 0 else ''), ha='center')
a[0].set(xlim=(-.16, .16), ylim=(-.2, .36), xlabel='$k_z\\;(\\mathrm{\\AA}^{-1})$', ylabel='$E\\;(\\mathrm{eV})$')
r = np.array(d['rand']); n = np.arange(1, 11); a[1].semilogy(n, r[:, 1], 's', color=O, label='turn broken', **PT); a[1].semilogy(n, r[:, 0], 'o', color=G, label='turn kept', **PT); a[1].set(xlim=(.4, 10.6), ylim=(1e-15, 3), xlabel='number of the random term', ylabel='$\\Delta\\;(\\mathrm{eV})$', xticks=n); a[1].xaxis.set_minor_locator(matplotlib.ticker.NullLocator()); a[1].legend(loc='center right'); mark(a, low=(0,)); save(f, 'axis')

# 3: the hourglass: four bands of a chain with the glide and without it
h = J('hour'); k = np.array(h['k']) / PI; f, a = frame(2, 6.2, gap=.12, sharex=True)
for x, name in zip(a, ('glide_levels', 'broken_levels')):
    E = np.array(h[name])[:, :4]
    for j, c in enumerate((K, B, O, K)): x.plot(k, E[:, j], color=c, lw=1.8)
    x.set(xlim=(0, 1), ylabel='$E$'); x.set_ylim(E.min() - .3, E.max() + .4)
    if name[0] == 'g':
        for i in (0, -1):
            for j in (0, 2): x.plot(k[i], E[i, j], 'o', color=G, clip_on=False, zorder=8, **{**PT, 'ms': 7})
a[1].set_xlabel('$kc/\\pi$'); mark(a, low=(0, 1)); save(f, 'hourglass')

# 4: the sheet with four atoms in a cell: the charge of a quarter against gamma; the centres of the clouds
c = J('corner'); g = np.array(c['gammas']); f, a = frame(2, 6.4, gap=.30); a[0].axhline(.5, color=S, ls=DASH, lw=1); a[0].axvline(1, color=S, ls=DASH, lw=1); a[0].plot(g[:, 0], g[:, 1], 'o', color=O, **{**PT, 'ls': '-', 'lw': 1.2}); a[0].set(xlim=(0, 2), ylim=(-.03, .6), xlabel='$\\gamma/\\lambda$', ylabel='$Q$')
x = c['nested']['full']; q = np.array(x['k']) / PI; v = np.array(x['nu']); q = np.append(q, 2); v = np.vstack([v, v[:1]]); a[1].plot(q, v[:, 0], color=B, lw=2); a[1].plot(q, v[:, 1], color=O, lw=2); a[1].axhline(0, color=S, lw=.8); a[1].text(.10, .19, 'right half', color=O); a[1].text(.10, -.24, 'left half', color=B); a[1].set(xlim=(0, 2), ylim=(-.5, .5), xlabel='$k_y/\\pi$', ylabel='$\\nu_x$'); mark(a, right=(0, 1)); save(f, 'corner')

# 5: the catalogue: number of crystals for every Chern number
t = J('cat')['crystals']; C = np.array([x['C'] for x in t]); no = np.array([x['verdict'] != 'topological' for x in t]); n = np.arange(-9, 10); f, a = frame(1, 3.4); a = a[0]; s1 = np.array([np.sum((C == i) & ~no) for i in n]); s2 = np.array([np.sum((C == i) & no) for i in n])
a.bar(n, s1, color=B, width=.7, label='card not atomic'); a.bar(n, s2, bottom=s1, color=[S if i == 0 else O for i in n], width=.7); a.bar([0], [0], color=S, label='card atomic, $C=0$'); a.bar([0], [0], color=O, label='card atomic, $C\\neq0$'); a.set(xlim=(-9.5, 9.5), ylim=(0, 118), xlabel='$C$', ylabel='number of crystals', xticks=range(-8, 9, 2)); a.xaxis.set_minor_locator(matplotlib.ticker.MultipleLocator(1)); a.legend(loc='upper right'); save(f, 'catalogue')
