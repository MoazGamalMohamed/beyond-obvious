"""figs.py: all figures of the notes of Lecture 23, drawn from the files written by the programs in sim/ (corner, taps, arc, trip, knob, problems).
   python figs.py SIMDIR OUTDIR
Symbols are those of the notes: k_x, k_y, k_z (the three components of the momentum, angles), k_0, k_0' (place of a touching point before and after the perturbation), Delta (gap), delta (the vector that the perturbation adds), V (matrix of the nine speeds), g (a small energy), P (fraction of the matrices whose two levels are
closer than g), rho (distance from the k_z axis, with a sign), r (half width of the cube round the source), chi (charge of a point), N_W (number of the points of a crystal), C (Chern number of a slice), u (energy added on the outermost cell), m (the parameter that opens and closes the gap), t (time, in units of hbar / t_2),
T (time of one round), W (thickness, in cells), Q (length of the arc), l (magnetic length), v (speed), J (exchange energy), K (place of the sink on the axis), sigma_H (Hall conductivity of one floor), N (number of the states between -E and E, per cell), N_z (number of the floors of a film), a (lattice step of the face of TaAs)."""
import sys, json, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from matplotlib.colors import LinearSegmentedColormap, PowerNorm
SIM, OUT = sys.argv[1], sys.argv[2]; B, O, G, K, P, S, Y = '#0b5fa5', '#c4470f', '#17845a', '#222222', '#7a4fa3', '#8a9299', '#a8761a'; J = lambda n: json.load(open(f'{SIM}/{n}.json')); PI = np.pi
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'legend.frameon': False, 'legend.fontsize': 9.5, 'lines.linewidth': 1.5, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
PT = dict(ls='', mfc='white', mew=1.2, ms=5); DOT = (0, (1, 2)); DASH = (0, (4, 3)); PAD = dict(fc='white', ec='none', pad=1.2, alpha=.85); SEA = LinearSegmentedColormap.from_list('sea', ['#ffffff', '#bcd6ea', '#5b9bcb', '#0b5fa5', '#06294a'])


def frame(n, height, w=4.6, gap=.30, **k):
    f, a = plt.subplots(n, 1, figsize=(w, height), squeeze=False, **k); f.subplots_adjust(hspace=gap); return f, a[:, 0]


def mark(a, low=(), right=()):
    for i, x in enumerate(a): x.text(.982 if i in right else .018, .045 if i in low else .955, f'({"abcde"[i]})', transform=x.transAxes, va='bottom' if i in low else 'top', ha='right' if i in right else 'left', fontsize=11.5, zorder=9, color=K, bbox=PAD)


def save(f, name): f.savefig(f'{OUT}/{name}.pdf', dpi=400); f.savefig(f'{OUT}/{name}.png', dpi=200); plt.close(f)


def turnaxis(x, which='x', lo=0., name=r'$k_y$', last=True, hi=PI):
    t = [0, PI, 2 * PI] if hi > 4 else [0, PI / 2, PI] if lo == 0 else [-PI, 0, PI]; l = ['0', r'$\pi$', r'$2\pi$'] if hi > 4 else ['0', r'$\pi/2$', r'$\pi$'] if lo == 0 else [r'$-\pi$', '0', r'$\pi$']
    getattr(x, f'set_{which}lim')(lo, hi); getattr(x, f'set_{which}ticks')(t); getattr(x, f'set_{which}ticklabels')(l if last else [])
    if last: getattr(x, f'set_{which}label')(name)


def pole(x, a, b, c, ms=13, **k):
    """a tap (+, orange) or a drain (-, blue); charge 2 is drawn larger"""
    x.plot(a, b, marker='o', ms=ms, mfc=O if c > 0 else B, mec='white', mew=1.1, zorder=7, ls='', **k); x.text(a, b, '$+$' if c > 0 else '$-$', color='white', ha='center', va='center', zorder=8, fontsize=ms * .92)


C, T, A, H, R, Q = (J(n) for n in ('corner', 'taps', 'arc', 'knob', 'trip', 'problems')); KP = A['K']

# ---- 1: the corner of the room: the gap of the sheets, the walk of the points, and the counting of the conditions
f, a = frame(3, 9.2, gap=.32); D = [('0.01', B, 'o'), ('0.03', O, 's'), ('0.1', G, 'D'), ('0.2', P, '^')]; q = np.array([1e-5, 5.])
for n, c, k in D: s = np.array(C[n]['sheets']); a[0].plot(s[:, 1], s[:, 0], c=c, marker=k, **{**PT, 'ms': 4}, zorder=3)
for n, c, k in D: p = np.array(C[n]['points'], float); p = p[p[:, 1] < 1e-6]; a[1].plot(np.linalg.norm(p[:, 5:8], axis=1), np.linalg.norm(p[:, 2:5], axis=1), c=c, marker=k, **{**PT, 'ms': 4}, label=f'$s={n}$', zorder=3)
for x, l, lim in zip(a, (r'$2\,|\delta_z|$', r"$|(\hbar V)^{-1}\boldsymbol{\delta}|$"), ((3e-5, 2.), (6e-3, 3.))): x.plot(q, q, c=K, lw=1, zorder=2); x.set(xscale='log', yscale='log', xlim=lim, ylim=lim, xlabel=l)
a[0].set_ylabel(r'$\Delta$'); a[1].set_ylabel(r"$|\mathbf{k}_0'-\mathbf{k}_0|$"); a[1].legend(loc='lower right', handletextpad=.1, borderaxespad=.3); d = C['dice']; g = np.array(d['g']); u = np.geomspace(.03, 1.3, 30); x = a[2]
x.plot(g, d['two'], c=O, marker='s', **PT, label=r'$d_x,\ d_z$'); x.plot(g, d['three'], c=B, marker='o', **PT, label=r'$d_x,\ d_y,\ d_z$'); x.plot(u, d['two_formula'][2] * (u / g[2]) ** 2, c=O, zorder=1); x.plot(u, d['three_formula'][2] * (u / g[2]) ** 3, c=B, zorder=1)
x.set(xscale='log', yscale='log', xlim=(.03, 1.3), ylim=(3e-7, .4), xlabel='$g$', ylabel='$P$'); x.legend(loc='lower right', handletextpad=.1); x.text(.075, 1.7e-3, '$g^2$', color=O); x.text(.16, 3.2e-5, '$g^3$', color=B); mark(a); save(f, 'corner')

# ---- 2: tap and drain: the water, the flux out of a cube that grows, the census
f, a = frame(3, 9.4, gap=.30, gridspec_kw=dict(height_ratios=[1.15, .8, 1])); x = a[0]
for L in T['lines']:
    L = np.array(L); r = np.hypot(L[:, 0], L[:, 1]); s = np.sign(np.cos(np.arctan2(L[3, 1], L[3, 0]) + .3)); z = np.unwrap(L[:, 2]); x.plot(s * r, z, c=B, lw=.9, alpha=.8); i = len(r) // 2
    x.annotate('', (s * r[i + 1], z[i + 1]), (s * r[i - 1], z[i - 1]), arrowprops=dict(arrowstyle='-|>', color=B, lw=.9, shrinkA=0, shrinkB=0))
pole(x, 0, 2 * PI - KP, 1); pole(x, 0, KP, -1); turnaxis(x, 'y', 0, '$k_z$', True, 2 * PI); x.set(xlim=(-2.4, 2.4), xlabel=r'$\rho$'); x.minorticks_off()
x = a[1]; x.plot(T['growing']['r'], T['growing']['flux'], c=B, marker='o', **PT, clip_on=False, zorder=5); x.axvline(2 * PI - 2 * KP, c=K, lw=1, ls=DASH); x.set(xlim=(0, PI), ylim=(-.15, 1.25), yticks=[0, .5, 1], xlabel='$r$', ylabel=r'$\sum\chi$'); x.text(2 * PI - 2 * KP - .05, .5, r'$2\pi-2K$', rotation=90, ha='right', va='center')
x = a[2]; w = .62; top = {}
for i, (n, c, l) in enumerate((('film', O, r'$\mathcal{T}$'), ('centre', G, r'$\mathcal{P}$'), ('free', S, r'none'))): p = np.array(T['census'][n]['points']); v, m = np.unique(p, return_counts=True); x.bar(v + (i - 1) * w, m, width=w, color=c, lw=0, label=l)
x.set(xlim=(1, 48), ylim=(0, 21), xlabel=r'$N_{\mathrm{W}}$', ylabel='crystals'); x.set_xticks(range(4, 48, 4)); x.xaxis.set_minor_locator(matplotlib.ticker.NullLocator()); x.legend(loc='upper right', handlelength=1); mark(a); save(f, 'taps')

# ---- 3: slices and the arc on the wall
f, a = frame(3, 9.0, w=3.9, gap=.12, gridspec_kw=dict(height_ratios=[.55, 1, 1])); x = a[0]; z = np.array(A['slices']['kz']); c = np.array(A['slices']['C'], float); x.plot([0, KP, KP, 2 * PI - KP, 2 * PI - KP, 2 * PI], [0, 0, -1, -1, 0, 0], c=O, lw=1.2, zorder=1); x.plot(z, c, c=B, marker='o', **PT, clip_on=False, zorder=5); x.set(ylim=(-1.3, .3), yticks=[-1, 0], ylabel='$C$'); turnaxis(x, 'x', 0, '', False, 2 * PI); x.yaxis.set_minor_locator(matplotlib.ticker.NullLocator())
W = A['walls']; e = np.linspace(*W['kx'], np.array(W['A']).shape[1]); g = np.linspace(*W['kz'], np.array(W['A']).shape[2])
for x, i, n in ((a[1], 0, '$u=0$'), (a[2], 3, '$u=0.9$')):
    m = np.array(W['A'][i]); x.pcolormesh(g, e, m, cmap=SEA, norm=PowerNorm(.5, 0, np.quantile(m, .995), clip=True), shading='gouraud', rasterized=True); pole(x, KP, 0, -1, 11); pole(x, 2 * PI - KP, 0, 1, 11); turnaxis(x, 'x', 0, '$k_z$', i == 3, 2 * PI); x.set(ylabel='$k_x$', ylim=(-1.5, 1.5), yticks=[-1, 0, 1]); x.text(.97, .05, n, transform=x.transAxes, ha='right', bbox=PAD)
mark(a, low=(0,)); save(f, 'arc')

# ---- 4: the fence breaks
E = A['tear']; F = E['frames']; w = E['window']; pick = [min(range(len(F)), key=lambda i: abs(F[i]['dm'] - v)) for v in (-.55, 0., .22, .45)]; f, a = frame(5, 13.4, w=3.4, gap=.16, gridspec_kw=dict(height_ratios=[.62, 1, 1, 1, 1])); x = a[0]; dm = np.array([q['dm'] for q in F]); gap = np.array([q['gap'] for q in F]); M = dm + E['m']
x.plot(M, gap, c=B); x.set(xlim=(M[0], M[-1]), ylim=(0, 1.05 * gap.max()), xlabel='$m$', ylabel=r'$\Delta$')
for j in pick: x.axvline(M[j], c=S, lw=.9, ls=DASH)
TOP = np.quantile(np.array(F[pick[0]]['A']), .995)
for x, j in zip(a[1:], pick):
    e = np.linspace(-w, w, np.array(F[j]['A']).shape[0]); m = np.array(F[j]['A']).T; x.pcolormesh(e, e, m, cmap=SEA, norm=PowerNorm(.5, 0, TOP, clip=True), shading='gouraud', rasterized=True); x.set_aspect('equal'); x.set(xlim=(-w, w), ylim=(-w, w), xticks=[-.5, 0, .5], yticks=[-.5, 0, .5], ylabel='$k_y$'); x.text(.965, .955, f'$m={M[j]:.2f}$', transform=x.transAxes, ha='right', va='top', bbox=PAD)
    if j != pick[-1]: x.set_xticklabels([])
    for p in F[j]['points']:
        if max(abs(p[0]), abs(p[1])) < w: pole(x, p[0], p[1], p[3], 10)
a[-1].set_xlabel('$k_x$'); mark(a, low=(0,)); f.canvas.draw(); q = a[0].get_position(); r = a[1].get_position(); a[0].set_position([r.x0, q.y0 + .022, r.width, q.height]); save(f, 'tear')

# ---- 5: the round trip: where the packet is, and the way that the levels tell
f, a = frame(2, 6.2, gap=.28); q = R['film']; m = np.array(q['mid']); t = np.arange(len(m)) * q['dt']; x = a[0]; x.plot(t, m[:, 2], c=O, label='$y<4$'); x.plot(t, m[:, 3], c=B, label='$y\\geq W-4$'); x.axvline(q['home'], c=K, lw=1, ls=DASH); x.set(xlim=(0, t[-1]), ylim=(0, 1.22), yticks=[0, .5, 1], xlabel='$t$', ylabel='probability'); x.legend(loc='upper left', ncol=2, bbox_to_anchor=(.02, 1.0)); x.text(q['home'] - 5, .5, '$t_{\\mathrm{h}}$', ha='right'); x = a[1]
for L, c, k in ((60, B, 'o'), (90, O, 's'), (120, G, 'D')): r = [d for d in R['levels'] if d['L'] == L]; u = np.array([0, 66.]); x.plot(u, u + r[0]['formula'] - r[0]['W'], c=c, lw=1.2, zorder=1); x.plot([d['W'] for d in r], [d['way'] for d in r], c=c, marker=k, **PT, label=f"$\\varphi=1/{L}$")
x.set(xlim=(0, 66), ylim=(20, 125), xlabel='$W$', ylabel=r'$\pi\hbar v/\delta E$'); x.legend(loc='lower right', handletextpad=.1); mark(a, right=(0,)); save(f, 'orbit')

# ---- 6: the magnet opens the building
f, a = frame(2, 6.0, gap=.10); j = np.linspace(.5, 1.5, 300); k = np.arccos((j ** 2 - 1.25)); x = a[0]; x.plot(j, k, c=B); x.plot(j, 2 * PI - k, c=O); W = H['rows']
for r in W:
    for p in r['points']: x.plot(r['J'], p[2], c=O if p[3] > 0 else B, marker='o', **PT)
turnaxis(x, 'y', 0, '$k_z$', True, 2 * PI); x.set(xlim=(0, 2.05), xticklabels=[]); x.minorticks_off(); x.text(.80, 1.55, '$K$', color=B); x.text(.60, 4.55, r'$2\pi-K$', color=O); x = a[1]; j = np.linspace(0, 2.05, 800); s = np.where(j < .5, 0, np.where(j > 1.5, -1, -(1 - np.arccos(np.clip(j ** 2 - 1.25, -1, 1)) / PI))); x.plot(j, s, c=G); x.plot([r['J'] for r in W], [r['hall'] for r in W], c=G, marker='o', **PT, clip_on=False)
x.set(xlim=(0, 2.05), ylim=(-1.12, .12), xlabel='$J$', ylabel=r'$\sigma_{\mathrm{H}}\ (e^2/h)$'); mark(a, right=(0, 1)); save(f, 'knob')

# ---- 7: the states near the tip; 8: a film of the building
f, a = frame(1, 3.2); x = a[0]; q = np.array(Q['states']['rows']); u = np.geomspace(.01, .3, 20); x.plot(u, q[0, 2] * (u / q[0, 0]) ** 3, c=B); x.plot(q[:, 0], q[:, 1], c=B, marker='o', **PT); x.set(xscale='log', yscale='log', xlim=(.01, .3), ylim=(1e-7, 2e-2), xlabel='$E$', ylabel='$N$'); x.xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter()); x.text(.06, 1.6e-4, '$E^3$', color=B); save(f, 'states')
f, a = frame(1, 3.4); x = a[0]; n = np.arange(0, 14)
for Jv, c, k in ((.8, B, 'o'), (1.2, O, 's')): r = [d for d in Q['film'] if d['J'] == Jv]; x.plot(n, -n * (1 - np.arccos(Jv ** 2 - 1.25) / PI), c=c, lw=1.1, zorder=1); x.step([d['N'] for d in r], [d['formula'] for d in r], where='mid', c=c, lw=.8, ls=DOT, zorder=2); x.plot([d['N'] for d in r], [d['C'] for d in r], c=c, marker=k, **PT, label=f'$J={Jv}$')
x.set(xlim=(0, 13), ylim=(-8.2, .4), xlabel='$N_z$', ylabel='$C$', yticks=range(-8, 1, 2)); x.legend(loc='lower left', handletextpad=.1); save(f, 'film')

# ---- 9: the goat and the broken fence; 10: the map of the face of TaAs
X = A['broken']; g = np.array(X['map']); w = X['window']; e = np.linspace(-w, w, g.shape[0]); f, a = frame(1, 3.6, w=3.6); x = a[0]; x.pcolormesh(e, e, g, cmap=SEA, norm=PowerNorm(.5, 0, np.quantile(g, .995), clip=True), shading='gouraud', rasterized=True); x.set_aspect('equal'); x.set(xlim=(-w, w), ylim=(-w, w), xlabel='$k_x$', ylabel='$k_y$', xticks=[-.5, 0, .5], yticks=[-.5, 0, .5]); x.plot([w, 0, 0], [0, 0, w], c=G, lw=1.8, ls=DASH)
for p in X['points']: pole(x, p[0], p[1], p[3], 11)
save(f, 'goat')
f, a = frame(1, 4.0, w=4.0); x = a[0]; big = [(.5, .15), (.15, .5)]; small = [(.85, .15), (.15, .85)]
for (p, q), c, ms in [(b, s, 17) for b, s in zip(big, (1, -1))] + [(b, s, 10) for b, s in zip(small, (-1, 1))]:
    for s1 in (1, -1):
        for s2 in (1, -1): pole(x, s1 * p, s2 * q, c * s1 * s2, ms)
x.plot([0, 1, 1, 0], [0, 0, 1, 0], c=G, lw=1.8, ls=DASH, zorder=3); x.set_aspect('equal'); x.set(xlim=(-1.06, 1.06), ylim=(-1.06, 1.06), xlabel=r'$k_x a/\pi$', ylabel=r'$k_y a/\pi$', xticks=[-1, 0, 1], yticks=[-1, 0, 1])
for u, v, n, h, y in ((0, 0, r'$\bar\Gamma$', 'right', 'top'), (1, 0, r'$\bar X$', 'left', 'top'), (1, 1, r'$\bar M$', 'right', 'top')): x.text(u + (.03 if h == 'left' else -.03), v - .03, n, ha=h, va=y, zorder=9, bbox=PAD)
save(f, 'taas'); print('10 figures')
