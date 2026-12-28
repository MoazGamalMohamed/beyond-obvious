"""figs.py: all figures of the notes of Lecture 13, drawn from the files written by the programs in sim/ (push, four, zeros, twist).
   python figs.py SIMDIR OUTDIR
Symbols are those of the notes: a (side of a house), F (force of the push), Delta (gap), hbar, k_x and k_y (momenta), y (mean height of the electrons), T_B (time of one turn of the wheel of momenta), delta (the knob of the crystal), t (its bridge),
C (Chern number), calF (Berry curvature), v_y (speed upwards), ybar (place of the packet of one row), alpha and beta (the two twist angles), X and Y (place on the sheet over its side), sigma (Hall conductance at one pair of angles), S (side of the sheet), l (magnetic length)."""
import sys, json, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
SIM, OUT = sys.argv[1], sys.argv[2]; B, O, G, K, P, S = '#0b5fa5', '#c4470f', '#17845a', '#222222', '#7a4fa3', '#8a9299'; J = lambda n: json.load(open(f'{SIM}/{n}.json')); pi = np.pi
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'legend.frameon': False, 'legend.fontsize': 9.5, 'lines.linewidth': 1.5, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
PT = dict(ls='', mfc='white', mew=1.2, ms=5); WAVE = LinearSegmentedColormap.from_list('wave', ['#ffffff', '#a9cbe3', '#2f7fb8', '#0b3f6e']); CURV = LinearSegmentedColormap.from_list('curv', ['#7a4fa3', '#f4f3f0', '#17845a'])


def frame(n, height, w=4.6, **k):
    f, a = plt.subplots(n, 1, figsize=(w, height), squeeze=False, **k); f.subplots_adjust(hspace=.32); return f, a[:, 0]


def mark(a, ink=None, box=(), low=()):
    for i, x in enumerate(a): x.text(.018, .045 if i in low else .955, f'({"abcd"[i]})', transform=x.transAxes, va='bottom' if i in low else 'top', ha='left', fontsize=11.5, zorder=9, color=(ink or 'k' * 9)[i], **(dict(bbox=dict(fc='white', ec='none', pad=1.2, alpha=.85)) if i in box else {}))


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


p = J('push'); four = J('four'); z = J('zeros'); w = J('twist')
# ---- 1: the mean height against the turns of the wheel, and what haste does
f, a = frame(2, 6.6); lab = {4.: (B, r'$\delta=4t$'), -4.: (O, r'$\delta=-4t$'), 12.: (G, r'$\delta=12t$')}; u = np.array([0, 2.5]); q0 = .5
for D, C in ((4., 1), (-4., -1), (12., 0)): a[0].plot(u, C * u, c=K, lw=.9, ls=(0, (5, 3)), label=r'$\bar y=C\,\tau/T_B$' if C == 1 else None, zorder=1)
for c in p['climb']:
    q, h = np.array(c['q']), np.array(c['h']); main = abs(c['F'] - p['FORCE']) < 1e-9; col, l = lab[c['D']]
    if main: a[0].plot(q, h, c=col, lw=1.8, label=l, zorder=3)
    else: a[0].plot(q[::25], h[::25], {.1: 'o', .4: 's'}[round(c['F'], 2)], c=col, **{**PT, 'ms': 4.2}, zorder=4, label=rf'$\delta=4t$, $Fa={c["F"] / p["gap"]["4.0"]:.3g}\,\Delta$'.replace('0.025', '0.03'))
a[0].set(xlim=(0, 2.5), ylim=(-2.6, 4.7), xlabel=r'$\tau/T_B$', ylabel=r'$\bar y/a$'); a[0].legend(loc='upper left', bbox_to_anchor=(.07, 1.0), ncol=2, columnspacing=1.1, handlelength=1.7)
x, y = np.array(p['haste']).T; a[1].axhline(1, c=K, lw=.9, ls=(0, (5, 3)), label=r'$C=1$'); a[1].plot(x, y, 'o', c=B, **{**PT, 'ls': '-', 'ms': 4.8}, lw=1.1, label=r'$\delta=4t$'); a[1].set(xscale='log', xlim=(.02, 2), ylim=(0, 1.45), xlabel=r'$Fa/\Delta$', ylabel=r'unit cells in one period, $\Delta y/a$'); a[1].legend(loc='lower left')
mark(a); save(f, 'push')

# ---- 2: where the packet of every row stands: the spiral road, and a road that returns
f, a = frame(2, 6.4, sharex=True); f.subplots_adjust(hspace=.10)
for i, (D, c) in enumerate(((4., B), (12., G))):
    r = p['rows'][str(D)]; q, y = np.array(r['q']), np.array(r['y']); cols = plt.cm.viridis(np.linspace(.05, .85, 6)); start = np.floor if i == 0 else np.round
    for k, m in zip(range(0, 48, 8), cols): v = y[:, k] - start(y[0, k]); a[i].plot(q, v, c=m, lw=1.5, label=rf'${k // 8}\pi/3$'.replace('0\\pi/3', '0').replace('3\\pi/3', '\\pi').replace('1\\pi/3', '\\pi/3').replace('2\\pi/3', '2\\pi/3'))
    a[i].axvline(1, c=S, lw=.8, ls=':'); a[i].set(ylabel=r'$\bar y/a$', xlim=(0, 1.25))
a[0].set(ylim=(-.1, 2.6)); a[1].set(ylim=(-.6, 1.6), xlabel=r'$\tau/T_B$'); a[0].legend(title=r'$k_x a$ at the start', title_fontsize=9.5, loc='upper left', bbox_to_anchor=(.07, 1.0), ncol=2, columnspacing=1.0, handlelength=1.5); mark(a); save(f, 'rows')

# ---- 3: no electron knows the number: curvature of the band, and the speed sideways of every electron
side, curv = (np.array(p['runners'][k]) for k in ('side', 'curv')); N = p['N']; f, a = plt.subplots(2, 1, figsize=(4.5, 7.6), gridspec_kw={'height_ratios': [1.12, 1]}); f.subplots_adjust(hspace=.27)
g = np.linspace(-pi, pi, 241); X, Y = np.meshgrid(g, g, indexing='ij'); d = np.stack([-2 * np.sin(X), 2 * np.sin(Y), 2 + 2 * (np.cos(X) + np.cos(Y))], -1); dx = np.stack([-2 * np.cos(X), 0 * X, -2 * np.sin(X)], -1); dy = np.stack([0 * X, 2 * np.cos(Y), -2 * np.sin(Y)], -1); F = (d * np.cross(dx, dy)).sum(-1) / (2 * np.linalg.norm(d, axis=-1)**3)
im = a[0].pcolormesh(g / pi, g / pi, F.T, cmap=CURV, vmin=-.5, vmax=.5, rasterized=True, shading='gouraud'); a[0].contour(g / pi, g / pi, F.T, levels=[0], colors=[K], linewidths=.8, linestyles='--'); a[0].set(aspect='equal', xlabel=r'$k_x a/\pi$', ylabel=r'$k_y a/\pi$'); cb = f.colorbar(im, ax=a[0], pad=.02, fraction=.045); cb.set_label(r'$\mathcal{F}/a^2$'); cb.ax.minorticks_off()
lo, hi = min(curv.min(), side.min()) - .04, max(curv.max(), side.max()) + .04; a[1].plot([lo, hi], [lo, hi], c=K, lw=1, label=r'$v_y^{(2)}=(F/\hbar)\,\mathcal{F}$'); a[1].plot(curv, side, 'o', c=B, **{**PT, 'ms': 2.6, 'mew': .6}, label=f'{N * N} electrons'); a[1].plot([curv.mean()], [side.mean()], 'D', c=O, mfc=O, ms=6, label=r'mean: $C/2\pi$', zorder=5, ls=''); a[1].axhline(0, c=S, lw=.6); a[1].axvline(0, c=S, lw=.6)
a[1].set(xlim=(lo, hi), ylim=(lo, hi), xlabel=r'$\mathcal{F}/a^2$', ylabel=r'$\hbar v_y^{(2)}/(Fa^2)$'); a[1].legend(loc='upper left', bbox_to_anchor=(.07, 1.0), handletextpad=.5); mark(a, box=(0,)); save(f, 'runners')

# ---- 4: four accountants, one staircase
f, a = frame(1, 3.5, w=4.9); a = a[0]; first = True
for u, C in (((-12.4, -8), 0), ((-8, 0), -1), ((0, 8), 1), ((8, 12.4), 0)): a.plot(u, [C, C], c=S, lw=5, alpha=.45, solid_capstyle='butt', label='theory' if first else None, zorder=1); first = False
for x in (-8, 0, 8): a.plot([x, x], [-1.5, 1.3], c=S, lw=.8, ls=':')
D = np.array([r['D'] for r in four]); get = lambda k: np.array([np.nan if r.get(k) is None else r[k] for r in four], float)
for k, (key, m, c, l) in enumerate((('push', 'x', B, 'push the crystal, count unit cells'), ('sum', 'o', G, 'sum of the Kubo formula'), ('tiles', 's', P, 'phases of the tiles'), ('lanes', '^', O, 'lanes on the edge'))): v = get(key); i = np.arange(len(D)) % 4 == k; i |= np.isnan(v) & False; a.plot(D[i], v[i], m, c=c, **{**PT, 'ms': 5.4, 'mew': 1.4}, label=l, zorder=3)
a.set(xlim=(-12.4, 12.4), ylim=(-1.5, 3.1), yticks=[-1, 0, 1], xlabel=r'$\delta/t$', ylabel=r'$C$'); a.yaxis.set_minor_locator(matplotlib.ticker.NullLocator()); a.legend(loc='upper left', ncol=1); save(f, 'four')

# ---- 5: the zero of the first step visits every place once; the second step has three zeros
Zs = np.array(z['zeros']); n = z['S']; f, a = plt.subplots(2, 1, figsize=(4.1, 8.3)); f.subplots_adjust(hspace=.36); way = sum(r[2] for r in z['second']['zeros'])      # way: +1 is the turn of the clock along the edge of the house
film = min(z['film'], key=lambda r: abs(r['a'] - .25) + r['b']); ext = (0, 1, 0, 1)
im0 = np.array(film['d'], float).reshape(n, n) / 255; a[0].imshow(im0.T, origin='lower', extent=ext, cmap=WAVE, interpolation='bicubic', alpha=.8, vmin=0, vmax=1); th = np.stack([(.5 + z['sx'] * Zs[:, 1]) % 1, (.5 + z['sy'] * Zs[:, 0]) % 1], 1)
wrap = lambda v: np.where(v > .985, v - 1, v); a[0].plot(wrap(Zs[:, 2] % 1), wrap(Zs[:, 3] % 1), 'o', c=O, **{**PT, 'ms': 4.6}, label='simulation', clip_on=False, zorder=4); a[0].plot(wrap(th[:, 0]), wrap(th[:, 1]), '+', c=K, ms=6, mew=.9, label=r'$X=\frac{1}{2}-\beta/2\pi,\ Y=\frac{1}{2}+\alpha/2\pi$', clip_on=False, zorder=5)
a[0].set(xlabel=r'$X/S$', ylabel=r'$Y/S$', xlim=(-.02, 1), ylim=(-.02, 1)); a[0].legend(loc='lower center', bbox_to_anchor=(.5, 1.0), ncol=2, handletextpad=.3, columnspacing=1.2)
im1 = np.array(z['second']['d'], float).reshape(n, n) / 255; a[1].imshow(im1.T, origin='lower', extent=ext, cmap=WAVE, interpolation='bicubic', vmin=0, vmax=1)
for s, c, m, l in ((1, O, 'o', 'one turn, $+1$'), (-1, P, 's', 'one turn back, $-1$')): q = [r for r in z['second']['zeros'] if r[2] == s * way]; a[1].plot([r[0] for r in q], [r[1] for r in q], m, c=c, **{**PT, 'ms': 7, 'mew': 1.8}, label=l)
a[1].set(xlabel=r'$X/S$', ylabel=r'$Y/S$', xlim=(0, 1), ylim=(0, 1)); a[1].legend(loc='lower center', bbox_to_anchor=(.5, 1.0), ncol=2, handletextpad=.3, columnspacing=1.2); mark(a, box=(0, 1)); save(f, 'zeros')

# ---- 6: dirty sheets over two angles: in a large sheet every pair of angles gives the same number
f, a = frame(2, 6.8); l = np.sqrt(w['PER'] / 2 / pi); T = (np.arange(w['GRID']) + .5) / w['GRID']; siz = np.array(w['sizes']); flat = np.array(w['flat'])
for s, c in zip((4, 8, 12), (O, P, B)):
    M = np.array(w['maps'][str(s)]); 
    for j in range(w['GRID']): a[0].plot(T, M[:, j], c=c, lw=1.0, alpha=.35 + .6 * j / w['GRID'], label=rf'$S={s / l:.2g}\,\ell$' if j == 7 else None)
a[0].axhline(1, c=K, lw=.8, ls=(0, (5, 3))); a[0].set(xlim=(0, 1), ylim=(.2, 2.3), xlabel=r'$\alpha/2\pi$', ylabel=r'$\sigma\ (e^2/h)$'); a[0].legend(loc='upper right', ncol=3, columnspacing=1.0, handlelength=1.4)
x = siz / l; fit = np.polyfit(x, np.log(flat), 1); u = np.array([1.5, 16.5]); a[1].plot(x, flat, 'o', c=B, **PT, label='rms change with the angles'); a[1].plot(u, np.exp(np.polyval(fit, u)), c=O, lw=1.1, label=rf'$\propto e^{{-S/\xi}},\ \xi={-1 / fit[0]:.1f}\,\ell$'); a[1].set(yscale='log', xlim=(1.5, 16.5), ylim=(1e-9, 3), xlabel=r'$S/\ell$', ylabel=r'$\Delta\sigma\ (e^2/h)$'); a[1].legend(loc='upper right')
print('decay length %.3f l' % (-1 / fit[0])); mark(a, low=(1,)); save(f, 'twist')
