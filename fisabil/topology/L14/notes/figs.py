"""figs.py: all figures of the notes of Lecture 14, drawn from the files written by the programs in sim/ (butterfly, gaps, dust, bragg, zoom, combs, sheet, contest).
   python figs.py SIMDIR OUTDIR
Symbols are those of the notes: E (energy), t (bridge between two houses), t_y (bridge upwards when it is weaker), varphi (flux through one house in units of h/e) = p/q, D_q (polynomial of the bands), N (number of a step of the ladder), b = 2 pi varphi,
tau (time), T_c (time of one turn of a free electron with the mass m*), a (side of a house), W (total width of the bands), Delta (width of a gap), n (electrons in every house), C and s (the two whole numbers of a gap), r (number of full bands),
V_0 (depth of the crystal), E_R (energy of a wave that fits twice into a house), delta (twist angle), L (side of the new house), B (field)."""
import sys, json, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection, PolyCollection
from matplotlib.colors import ListedColormap, BoundaryNorm
from matplotlib.cm import ScalarMappable
SIM, OUT = sys.argv[1], sys.argv[2]; B, O, G, K, P, S = '#0b5fa5', '#c4470f', '#17845a', '#222222', '#7a4fa3', '#8a9299'; J = lambda n: json.load(open(f'{SIM}/{n}.json')); pi = np.pi
WARM, COOL = ['#ffb04a', '#ff7a4f', '#e8505f', '#c73c7a', '#96457f'], ['#4fc3e8', '#3b8fd9', '#4f6be0', '#2f9a8a', '#3f7280']; wing = lambda C: (WARM if C > 0 else COOL)[min(abs(C), 5) - 1] if C else '#b9bec2'
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'legend.frameon': False, 'legend.fontsize': 9.5, 'lines.linewidth': 1.5, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
PT = dict(ls='', mfc='white', mew=1.2, ms=5)


def frame(n, height, w=4.6, **k):
    f, a = plt.subplots(n, 1, figsize=(w, height), squeeze=False, **k); f.subplots_adjust(hspace=.32); return f, a[:, 0]


def mark(a, low=(), box=(), right=()):
    for i, x in enumerate(a): x.text(.982 if i in right else .018, .045 if i in low else .955, f'({"abcd"[i]})', transform=x.transAxes, va='bottom' if i in low else 'top', ha='right' if i in right else 'left', fontsize=11.5, zorder=9, **(dict(bbox=dict(fc='white', ec='none', pad=1.2, alpha=.85)) if i in box else {}))


def save(f, name): f.savefig(f'{OUT}/{name}.pdf', dpi=400); f.savefig(f'{OUT}/{name}.png', dpi=200); plt.close(f)


def rows(ax, data, lw, scale=1.):
    seg = [[(e[2 * j] * scale, p / q), (e[2 * j + 1] * scale, p / q)] for p, q, e in data for j in range(len(e) // 2)]; ax.add_collection(LineCollection(seg, colors=K, linewidths=lw, capstyle='butt', rasterized=True))


b = J('butterfly'); g = J('gaps'); d = J('dust'); br = J('bragg'); z = J('zoom'); co = J('combs'); sh = J('sheet'); ct = J('contest')
# ---- 1: the butterfly, and Landau's ladder in its corner
f, a = frame(2, 8.2); rows(a[0], b['rows'], .55); a[0].set(xlim=(-4, 4), ylim=(0, 1), xlabel=r'$E/t$', ylabel=r'$\varphi$'); v = np.linspace(0, .13, 60); w = 2 * pi * v; low = [(e[2 * j], p / q) for p, q, e in b['rows'] if p == 1 and q in (8, 9, 10, 12, 14, 17, 21, 27, 36, 47) for j in range(6)]
for N in range(6): a[1].plot(-4 + w * (2 * N + 1), v, c=O, lw=.9, ls=(0, (4, 3)), label=r'ladder: $b(2N+1)$' if N == 0 else None, zorder=1); a[1].plot(-4 + w * (2 * N + 1) - w * w / 16 * ((2 * N + 1)**2 + 1), v, c=B, lw=1.1, label='with the correction' if N == 0 else None, zorder=1)
a[1].plot(*zip(*low), 'o', c=K, **{**PT, 'ms': 3.6, 'mew': 1.0}, label='Harper’s equation', zorder=4)
for N, y in zip(range(4), (.106, .106, .089, .066)): x = 2 * pi * y; a[1].text(-4 + x * (2 * N + 1) - x * x / 16 * ((2 * N + 1)**2 + 1) - .045, y, f'${N}$', ha='right', va='center', color=B, fontsize=11, zorder=3)
a[1].set(xlim=(-4, -1.6), ylim=(0, .125), xlabel=r'$E/t$', ylabel=r'$\varphi$'); a[1].legend(loc='lower center', bbox_to_anchor=(.5, 1.0), ncol=3, handlelength=1.6, columnspacing=1.2, handletextpad=.5); f.subplots_adjust(hspace=.40); mark(a, box=(0,)); save(f, 'butterfly')

# ---- 2: the polynomial of the bands: energies are allowed where it stays inside the strip
f, a = frame(2, 6.2, sharex=True); f.subplots_adjust(hspace=.10)
for i, (p, q, E, D) in enumerate(b['poly']):
    E, D = np.array(E), np.array(D); a[i].axhspan(-4, 4, color='#e9eef2', lw=0, zorder=0); a[i].axhline(0, c=S, lw=.6); a[i].plot(E, D, c=B, lw=1.6, zorder=3); inside = np.abs(D) <= 4
    e = next(r[2] for r in b['rows'] if r[0] == p and r[1] == q); a[i].add_collection(LineCollection([[(e[2 * j], -9.2), (e[2 * j + 1], -9.2)] for j in range(q)], colors=O, linewidths=7, capstyle='butt', zorder=4))
    for x in e: a[i].plot([x, x], [-9.2, 4 if np.interp(x, E, D) > 0 else -4], c=O, lw=.6, ls=':', zorder=2)
    a[i].set(ylim=(-10, 10), ylabel=rf'$D_{q}(E)$', xlim=(-3.3, 3.3), yticks=[-8, -4, 0, 4, 8])
a[1].set_xlabel(r'$E/t$'); a[0].text(.97, .93, r'$\varphi=1/3$', transform=a[0].transAxes, ha='right', va='top'); a[1].text(.97, .93, r'$\varphi=2/5$', transform=a[1].transAxes, ha='right', va='top'); mark(a, box=(0, 1)); save(f, 'poly')

# ---- 3: which way does it turn?
o = sh['orbits']; Tc = 1 / (2 * o['phi']); f, a = plt.subplots(2, 1, figsize=(4.2, 7.4), gridspec_kw={'height_ratios': [1.25, 1]}); f.subplots_adjust(hspace=.28)
for key, c, l, ls, lw in (('bottom', B, 'bottom of the band', '-', 2.4), ('top', O, 'top of the band', (0, (4, 2.2)), 1.5)):
    x, y = np.array(o[key]['way']).T; tau = np.linspace(0, o['T'], len(x)) / Tc; a[0].plot(x, y, c=c, ls=ls, lw=lw, label=l)
    for i in (9, 27): a[0].annotate('', (x[i + 1], y[i + 1]), (x[i], y[i]), arrowprops=dict(arrowstyle='-|>', color=c, lw=0, mutation_scale=17, shrinkA=0, shrinkB=0), zorder=5)
    a[1].plot(tau, np.unwrap(np.arctan2(y, x)) / 2 / pi, c=c, ls=ls, lw=lw, label=l)
a[0].plot([x[0]], [y[0]], 'o', c=K, **{**PT, 'ms': 6}, zorder=6); a[0].text(x[0] + .5, 0, 'start', ha='left', va='center', fontsize=10); a[0].set(aspect='equal', xlim=(-9.5, 9.5), ylim=(-9.5, 9.5), xlabel=r'$x/a$', ylabel=r'$y/a$')
u = np.array([0, o['T'] / Tc]); a[1].plot(u, u, c=K, lw=.9, ls=':', label=r'free electron, mass $\pm m^*$'); a[1].plot(u, -u, c=K, lw=.9, ls=':'); a[1].axhline(0, c=S, lw=.6); a[1].set(xlim=(0, 1.1), ylim=(-1.2, 1.9), xlabel=r'$\tau/T_{\mathrm{c}}$', ylabel='turns, counter-clockwise'); a[0].legend(loc='center', handlelength=2.4); a[1].legend(loc='upper left', bbox_to_anchor=(.07, 1.0)); mark(a); save(f, 'orbits')

# ---- 4: the picture inside the picture
f, a = frame(2, 7.4); f.subplots_adjust(hspace=.30)
for i, (l, name, sc, unit) in enumerate(zip(z['levels'][:2], (('1/3', '3/8', '2/5'), ('4/11', '11/30', '7/19')), (1, 100), (r'$E/t$', r'$10^2\,E/t$'))):
    e = [p / q for p, q in l['ends']]; rows(a[i], l['rows'], (.75, .95)[i], sc); a[i].set(xlim=(-1.25 * l['h'] * sc, 1.25 * l['h'] * sc), ylim=(e[0], e[2]), xlabel=unit, ylabel=r'$\varphi$'); a[i].yaxis.set_minor_locator(matplotlib.ticker.NullLocator()); a[i].set_yticks(e, [rf'${n}$' for n in name])
mark(a, box=(0, 1)); save(f, 'zoom')

# ---- 5: what remains when the big house grows
f, a = frame(2, 6.8); q, W = np.array(b['width'])[:, 1], np.array(b['width'])[:, 2]; x = np.geomspace(2, 600, 200); a[0].plot(x, 8 * x * np.sin(pi / 2 / x), c=O, lw=1.3, label=r'proved bound, $8q\,\sin(\pi/2q)$'); a[0].axhline(b['limit'], c=K, lw=.9, ls=(0, (5, 3)), label=r'$32\,G/\pi=9.33$'); a[0].plot(q, q * W, 'o', c=B, **PT, label='Harper’s equation', zorder=4)
a[0].set(xscale='log', xlim=(2, 600), ylim=(7, 15.4), xlabel=r'$q$', ylabel=r'$qW/t$'); a[0].legend(loc='upper left', bbox_to_anchor=(.07, 1.0))
for r, c, m in zip(d['seen'], (O, P, B), 'sDo'): N = np.array(r['N'], float); k = N > 0; a[1].plot(np.array(r['cut'])[k], N[k], m, c=c, **{**PT, 'ms': 4.2}, label=rf'$\varphi={r["p"]}/{r["q"]}$')
c0 = np.array(d['seen'][-1]['cut']); a[1].plot(c0, 2.2 * c0**-.5, c=K, lw=.9, ls=(0, (5, 3)), label=r'$\propto \Delta^{-1/2}$', zorder=1); a[1].set(xscale='log', yscale='log', xlim=(3, 1e-5), ylim=(.8, 2e3), xlabel=r'$\Delta/t$', ylabel=r'gaps wider than $\Delta$'); a[1].legend(loc='lower right'); mark(a); save(f, 'dust')

# ---- 6: two whole numbers on every wing: the butterfly and the straight lines behind it
f, a = plt.subplots(2, 1, figsize=(4.7, 8.6), layout='constrained'); lev = sorted({r[0] / r[1] for r in b['rows']}); lev = np.array(lev); mid = np.concatenate([[lev[0]], (lev[1:] + lev[:-1]) / 2, [lev[-1]]]); at = {round(v, 9): i for i, v in enumerate(lev)}; box, col = [], []
for p, q, r, C, s, lo, hi in g['gaps']: i = at[round(p / q, 9)]; box.append([(lo, mid[i]), (hi, mid[i]), (hi, mid[i + 1]), (lo, mid[i + 1])]); col.append(wing(C))
a[0].add_collection(PolyCollection(box, facecolors=col, edgecolors=col, linewidths=.15, rasterized=True)); a[0].set(xlim=(-4, 4), ylim=(0, 1), xlabel=r'$E/t$', ylabel=r'$\varphi$'); order = sorted(g['gaps'], key=lambda r: r[6] - r[5])
a[1].scatter([r[2] / r[1] for r in order], [r[0] / r[1] for r in order], s=[30 * (r[6] - r[5])**1.1 + .12 for r in order], c=[wing(r[3]) for r in order], lw=0, rasterized=True); a[1].set(xlim=(0, 1), ylim=(0, 1), xlabel=r'$n$', ylabel=r'$\varphi$')
for n0, y, t in ((.23, .30, r'$(1,0)$'), (.77, .30, r'$(-1,1)$'), (.40, .155, r'$(2,0)$'), (.60, .155, r'$(-2,1)$')): a[1].text(n0, y, t, ha='center', va='center', fontsize=10, bbox=dict(fc='white', ec='none', pad=.8, alpha=.9))
cm = ListedColormap(COOL[::-1] + ['#ffffff'] + WARM); bar = f.colorbar(ScalarMappable(BoundaryNorm(np.arange(-5.5, 6), 11), cm), ax=a, location='top', fraction=.03, pad=.012, ticks=range(-5, 6)); bar.set_label(r'$C$'); bar.ax.set_xticklabels([r'$\leq\!-5$'] + [f'${k}$' for k in range(-4, 5)] + [r'$\geq\!5$']); bar.ax.minorticks_off(); mark(a, box=(0, 1)); save(f, 'numbers')

# ---- 7: Bragg's law with two gratings
f, a = frame(1, 4.6, w=4.8); a = a[0]; x = np.array(br['tu'])
for r, c, m in zip(sorted(br['gaps'], key=lambda r: abs(r['C'])), (B, O, G, P, '#a8761a'), 'os^Dv'): k = abs(r['C']); a.plot(x, r['front'] * x**k, c=c, lw=1, ls=(0, (5, 3))); a.plot(x, r['gap'], m, c=c, **PT, label=rf'$({r["C"]},{r["s"]})$')
a.set(xscale='log', yscale='log', xlim=(.05, 1.1), ylim=(1e-7, 6), xlabel=r'$t_y/t$', ylabel=r'$\Delta/t$'); a.legend(loc='lower right', title=r'$(C,s)$', title_fontsize=10); save(f, 'bragg')

# ---- 8: how many come in? in real time, and by counting levels
f, a = frame(2, 6.8); st = ((1, 3, 1, 1, B, 'o'), (1, 3, 2, -1, O, 's'), (1, 5, 2, 2, G, '^'))
for (p, q, r, C, c, m), F in zip(st, sh['flux']): u, N = np.array(F['count']).T; a[0].plot(u, N, c=c, lw=1.8, label=rf'$\varphi={p}/{q},\ r={r}$'); h = np.array([0, u[-1]]); a[0].plot(h, C * h, c=K, lw=.8, ls=(0, (5, 3)), label=r'$C\,\Delta N_\Phi$' if q == 5 else None, zorder=5)
a[0].axhline(0, c=S, lw=.6); a[0].set(xlim=(0, 3.1), ylim=(-3.4, 6.4), xlabel=r'$\Delta N_\Phi$', ylabel=r'electrons that came in'); a[0].legend(loc='upper left', bbox_to_anchor=(.07, 1.0))
for (p, q, r, C, c, m), F in zip(st, g['seats']): N = np.array(F['count']); i = np.arange(len(N)) - 3; a[1].plot(i, N - N[3], m, c=c, **PT, label=F['name'].replace('phi', r'$\varphi$').replace('n =', r'$n$ =')); a[1].plot(i, C * i, c=c, lw=.9)
a[1].axhline(0, c=S, lw=.6); a[1].set(xlabel=r'$\Delta N_\Phi$', ylabel='more levels under the gap', ylim=(-9, 22)); a[1].legend(loc='upper left', bbox_to_anchor=(.07, 1.0)); mark(a); save(f, 'flux')

# ---- 9: two combs, one gate
f, a = frame(2, 6.0, sharex=True); f.subplots_adjust(hspace=.10)
for i, F in enumerate(co['film']):
    for key, c, l, ls in (('field', P, 'the field’s wave slides by one wave', '-'), ('crystal', G, 'the houses slide by one house', (0, (6, 2)))): N = np.array(F[key]['n']); a[i].plot(np.linspace(0, 1, len(N)), N, c=c, ls=ls, lw=1.8, label=l)
    a[i].axhline(0, c=S, lw=.6); a[i].set(ylabel='electrons through the gate', xlim=(0, 1)); a[i].text(.97, .06, rf'$\varphi=1/3,\ n={F["r"]}/3$', transform=a[i].transAxes, ha='right', va='bottom')
a[0].set_ylim(-.35, 1.75); a[1].set_ylim(-1.5, 1.35); a[1].set_xlabel('part of the slide'); a[0].legend(loc='upper left', bbox_to_anchor=(.07, 1.0)); mark(a); save(f, 'combs')

# ---- 10: the field against the crystal
f, a = frame(2, 7.0, sharex=True); f.subplots_adjust(hspace=.10); V = np.array(ct['fan']['V']); E = np.array(ct['fan']['bands'])
for j in range(E.shape[1]): a[0].fill_between(V, E[:, j, 0], E[:, j, 1], color=S if j > 2 else B, alpha=.45, lw=.8)
a[0].set(ylabel=r'$E/E_{\mathrm{R}}$', ylim=(-1.3, 2.4)); D = lambda r: E[:, r, 0] - E[:, r - 1, 1]
for r, c, m in ((1, G, r'$r=1$'), (2, P, r'$r=2$'), (3, O, r'$r=3$')): a[1].plot(V, D(r), c=c, lw=1.7, label=m)
for v, c in ((ct['close']['3'], O), (ct['close']['2'], P)): a[0].axvline(v, c=c, lw=.8, ls=':'); a[1].axvline(v, c=c, lw=.8, ls=':')
for x, y, t, c, to in ((.25, .92, r'$(3,0)$', O, (.12, .30)), (1.0, .97, r'$(0,1)$', O, (1.2, .85)), (.78, .62, r'$(2,0)$', P, (.60, .135)), (1.95, .42, r'$(-1,1)$', P, (1.75, .066)), (1.45, .38, r'$(1,0)$', G, (1.40, .19))): a[1].annotate(t, to, (x, y), color=c, ha='center', va='center', fontsize=10.5, arrowprops=dict(arrowstyle='-', color=c, lw=.7, shrinkA=1, shrinkB=1))
a[1].set(xlim=(0, 2.4), ylim=(0, 1.6), xlabel=r'$V_0/E_{\mathrm{R}}$', ylabel=r'$\Delta/E_{\mathrm{R}}$'); a[1].legend(loc='upper left', bbox_to_anchor=(.07, 1.0)); mark(a); save(f, 'contest')

# ---- 11: a turn of one degree makes a house of fourteen nanometres
f, a = frame(2, 6.2, sharex=True); f.subplots_adjust(hspace=.10); dg = np.geomspace(.3, 30, 300); he = 4.135667696e-15; side = lambda a0: a0 / (2 * np.sin(np.radians(dg) / 2))
for a0, c, l in ((.246, B, 'graphene, $a=0.246$ nm'), (.329, O, r'MoSe$_2$ on WSe$_2$, $a=0.329$ nm')): a[0].plot(dg, side(a0), c=c, label=l); a[1].plot(dg, he / (np.sqrt(3) / 2 * (side(a0) * 1e-9)**2), c=c, label=l)
a[1].axhspan(0.1, 45, color='#e6f1ea', lw=0, zorder=0); a[1].text(.33, 62, r'$45\ \mathrm{T}$', fontsize=10, va='bottom'); a[1].axhline(45, c=G, lw=1); s0 = .329 / (2 * np.sin(np.radians(1.33) / 2)); a[0].plot([1.33], [s0], 'o', c=O, **{**PT, 'ms': 6.5}); a[1].plot([1.33], [11 / .44], 'o', c=O, **{**PT, 'ms': 6.5})
a[0].set(xscale='log', yscale='log', ylabel=r'$L$ (nm)', ylim=(.4, 80)); a[1].set(yscale='log', xlim=(.3, 30), ylim=(1, 5e4), xlabel=r'$\delta$ (degrees)', ylabel=r'$B$ for $\varphi=1$ (T)'); a[0].legend(loc='lower left', bbox_to_anchor=(0, .0)); mark(a, right=(0,)); save(f, 'lab')
print('graphene, 25 nm: angle %.2f degrees, field %.2f T; MoSe2/WSe2 at 1.33 degrees: side %.1f nm, field %.1f T' % (np.degrees(2 * np.arcsin(.246 / 50)), he / (np.sqrt(3) / 2 * (25e-9)**2), s0, he / (np.sqrt(3) / 2 * (s0 * 1e-9)**2)))
