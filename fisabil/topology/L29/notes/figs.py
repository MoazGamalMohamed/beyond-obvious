"""figs.py: all figures of the notes of Lecture 29, drawn from the files written by the programs in sim/ (ground, plasma, rain, weigh, family).
   python figs.py SIMDIR OUTDIR
Symbols are those of the notes: V_m (energy of a pair whose exponent is m), l (magnetic length), N (number of electrons), L (total angular momentum), E - E_0 (energy above the ground state), Delta (gap), r (distance),
g(r) (density of electrons at the distance r from one electron, in units of the mean density), delta N (electrons missing inside the circle of radius r), q (charge of the carrier), I (current), S (noise of the current), nu (filling factor),
2Q* (flux quanta left for the composite fermions; the sign is the direction of the field)."""
import json, math, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, matplotlib.ticker
SIM, OUT = sys.argv[1], sys.argv[2]; B, O, G, K, P, S, Y = '#0b5fa5', '#c4470f', '#17845a', '#222222', '#7a4fa3', '#8a9299', '#a8761a'; J = lambda n: json.load(open(f'{SIM}/{n}.json')); PI = np.pi
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'legend.frameon': False, 'legend.fontsize': 9.5, 'lines.linewidth': 1.5, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
PT = dict(ls='', mfc='white', mew=1.2, ms=5); DASH = (0, (4, 3)); PAD = dict(fc='white', ec='none', pad=1.2, alpha=.85); INT = matplotlib.ticker.MaxNLocator(integer=True)


def frame(n, height, w=4.6, gap=.30, **k): f, a = plt.subplots(n, 1, figsize=(w, height), squeeze=False, **k); f.subplots_adjust(hspace=gap); return f, a[:, 0]


def mark(a, low=(), right=(), c=K):
    for i, x in enumerate(a): x.text(.982 if i in right else .018, .045 if i in low else .955, f'({"abcde"[i]})', transform=x.transAxes, va='bottom' if i in low else 'top', ha='right' if i in right else 'left', fontsize=11.5, zorder=9, color=c, bbox=PAD)


def save(f, name): f.savefig(f'{OUT}/{name}.pdf', dpi=400); f.savefig(f'{OUT}/{name}.png', dpi=200); plt.close(f)


# 1: the repulsion as a list of numbers, the levels of eight electrons, gap and overlap for three to nine electrons
g = J('ground'); f, a = frame(3, 8.6, gap=.34); m = np.arange(0, 10); V = [math.gamma(x + .5) / (2 * math.gamma(x + 1)) for x in m]
for x, v in zip(m, V): a[0].plot([x, x], [0, v], color=O if x % 2 else S, lw=2 if x % 2 else 1.2, ls='-' if x % 2 else DASH); a[0].plot(x, v, 'o', color=O if x % 2 else S, **{**PT, 'ms': 6})
a[0].text(1.25, .46, 'odd $m$: electrons', color=O); a[0].text(.35, .83, 'even $m$: absent for electrons', color='#5d666d'); a[0].set(xlim=(-.6, 9.6), ylim=(0, 1), xlabel='$m$', ylabel='$V_m\\;(e^2/4\\pi\\varepsilon\\ell)$'); a[0].xaxis.set_minor_locator(matplotlib.ticker.NullLocator())
L = np.array(g['levels']); lo = L[:, 1].min(); a[1].hlines(L[:, 1] - lo, L[:, 0] - .33, L[:, 0] + .33, color=B, lw=1.6); a[1].set(xlim=(-.8, 10.8), ylim=(-.008, .2), xlabel='$L$', ylabel='$E-E_0\\;(e^2/4\\pi\\varepsilon\\ell)$'); d = sorted(L[:, 1] - lo)[1]; a[1].axhspan(.0015, d - .0015, color=Y, alpha=.13, lw=0); a[1].text(5, d / 2, '$\\Delta$', ha='center', va='center', color=Y, fontsize=14); a[1].xaxis.set_major_locator(INT)
n = [s['N'] for s in g['size']]; a[2].plot(n, [s['overlap'] for s in g['size']], 'o', color=G, **{**PT, 'ms': 6}); a[2].plot(n, [10 * s['gap'] for s in g['size']], 's', color=Y, **{**PT, 'ms': 6}); a[2].text(6, 1.045, 'overlap with $\\Psi_3$', color=G, ha='center'); a[2].text(6, .86, '$10\\,\\Delta\\;(e^2/4\\pi\\varepsilon\\ell)$', color=Y, ha='center'); a[2].set(xlim=(2.4, 9.6), ylim=(.6, 1.28), xlabel='$N$', ylabel='value'); a[2].xaxis.set_major_locator(INT); mark(a, right=(0,)); save(f, 'ground')

# 2: the plasma: how electrons keep apart, and what one new zero pushes out
q = {k: J('p' + k)[k] for k in ('10', '11', '30', '31', '32')}; f, a = frame(3, 8.6, gap=.34); x = np.linspace(0, 8, 400); a[0].plot(x, 1 - np.exp(-x ** 2 / 2), color=S, zorder=0)
for k, c, t, u in (('10', B, '$\\nu=1$', (.9, .75)), ('30', O, '$\\nu=\\frac{1}{3}$', (2.75, .45))): a[0].plot(q[k]['gx'], q[k]['gr'], 'o', color=c, **{**PT, 'ms': 4}); a[0].text(*u, t, color=c, ha='right' if k == '10' else 'left', fontsize=13)
a[0].set(xlim=(0, 6), ylim=(0, 1.25), xlabel='$r/\\ell$', ylabel='$g(r)$')
for k, c, p in (('10', B, 2), ('30', O, 6)): X, Z = np.array(q[k]['gx']), np.array(q[k]['gr']); s = (Z > 0) & (X < 2.6); a[1].loglog(X[s], Z[s], 'o', color=c, **{**PT, 'ms': 4}); i = np.argmin(abs(X - (.75 if p == 2 else 1.2))); h = np.array([.12, 2.6]); a[1].loglog(h, Z[i] * (h / X[i]) ** p, color=c, ls=DASH, lw=1.1, zorder=0)
a[1].text(.32, .12, '$r^{2}$', color=B, fontsize=13); a[1].text(.72, .006, '$r^{6}$', color=O, fontsize=13); a[1].set(xlim=(.12, 2.6), ylim=(2e-5, 2), xlabel='$r/\\ell$', ylabel='$g(r)$'); a[1].xaxis.set_major_locator(matplotlib.ticker.FixedLocator([.2, .5, 1, 2])); a[1].xaxis.set_major_formatter(matplotlib.ticker.FixedFormatter(['0.2', '0.5', '1', '2'])); a[1].xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
for u, v, c, y, t in (('10', '11', B, 1, '$\\nu=1$, one zero'), ('30', '32', G, 2 / 3, '$\\nu=\\frac{1}{3}$, two zeros'), ('30', '31', O, 1 / 3, '$\\nu=\\frac{1}{3}$, one zero')):
    e = np.array(q[u]['edge']); d = np.array(q[u]['inside']) - np.array(q[v]['inside']); s = e <= (7.6 if u == '10' else 11.5); a[2].plot(e[s], d[s], color=c); a[2].axhline(y, color=c, ls=DASH, lw=1, zorder=0); a[2].text(11.8, y + .035, t, color=c, ha='right')
a[2].set(xlim=(0, 12), ylim=(0, 1.25), xlabel='$r/\\ell$', ylabel='$\\delta N(r)$'); a[2].yaxis.set_major_locator(matplotlib.ticker.FixedLocator([0, 1 / 3, 2 / 3, 1])); a[2].yaxis.set_major_formatter(matplotlib.ticker.FixedFormatter(['0', '$\\frac{1}{3}$', '$\\frac{2}{3}$', '1'])); a[2].yaxis.set_minor_locator(matplotlib.ticker.NullLocator()); mark(a, right=(0, 1), low=(0, 1)); save(f, 'plasma')

# 3: the noise: charges that cross at random, and the points of Saclay
r = J('rain')['runs']; w = J('weigh'); f, a = frame(2, 6.0, gap=.30)
for n, c, t in (('one', B, '$q=e$'), ('third', O, '$q=e/3$')): Z = np.array([[u['I'], u['S'], u['theory']] for u in r if u['name'] == n]); a[0].plot(Z[:, 0], Z[:, 2], color=c, zorder=0); a[0].plot(Z[:, 0], Z[:, 1], 'o', color=c, **PT); a[0].text(18, 45 if n == 'one' else 17, t, color=c, ha='right')
a[0].set(xlim=(0, 31), ylim=(0, 64), xlabel='$I$', ylabel='$S$'); M = json.load(open(sys.argv[3] if len(sys.argv) > 3 else __file__.replace('notes/figs.py', 'sim/measured.json'))); D = np.array(M['current_pA_noise_1e28A2perHz']); C = np.array(w['curve']); a[1].plot(C[:, 0], C[:, 2], color=B); a[1].plot(C[:, 0], C[:, 1], color=O); a[1].errorbar(D[:, 0], D[:, 1], M['error'], fmt='o', color=K, mfc='white', ms=4.5, capsize=0, lw=1); a[1].text(395, 7.95, '$q=e$', color=B, ha='right'); a[1].text(545, 6.93, '$q=e/3$', color=O)
a[1].set(xlim=(0, 650), ylim=(6.6, 8.6), xlabel='$I\\;(\\mathrm{pA})$', ylabel='$S\\;(10^{-28}\\,\\mathrm{A^2/Hz})$'); mark(a); save(f, 'noise')

# 4: the composite fermions: angular momentum of the lowest state against the rule
F = J('family'); f, a = frame(3, 8.6, gap=.12, sharex=True)
for x, N in zip(a, (6, 7, 8)):
    R = [u for u in F if u['N'] == N]; b = [u['cf_field'] for u in R]; good = [abs(u['L'] - u['cf_L']) < 1e-3 for u in R]; near = [u['cf_open'] == 0 or u['cf_open'] == 1 or u['cf_places'] - u['cf_open'] == 1 for u in R]
    for u, v in zip(b, near):
        if v: x.axvspan(u - .5, u + .5, color=G, alpha=.12, lw=0)
    x.plot(b, [u['cf_L'] for u in R], '_', color=O, ms=13, mew=2.2); x.plot(b, [u['L'] for u in R], 'o', color=B, **{**PT, 'ms': 6}); x.set(xlim=(-2.6, 10.6), ylim=(-1, 13.4), ylabel='$L$'); x.text(.03, .80, f'$N={N}$', transform=x.transAxes); x.xaxis.set_major_locator(INT); x.xaxis.set_minor_locator(matplotlib.ticker.NullLocator())
a[2].set_xlabel('$2Q^{*}$'); a[0].plot([], [], 'o', color=B, label='electrons that repel', **{**PT, 'ms': 6}); a[0].plot([], [], '_', color=O, ms=13, mew=2.2, label='free composite fermions'); a[0].legend(loc='upper center', handletextpad=.4); mark(a); save(f, 'family')
