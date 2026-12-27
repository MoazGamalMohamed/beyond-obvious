"""figs.py: all figures of the notes of Lecture 22, drawn from the files written by the programs in sim/ (cube, wrap, face, splash, half, problems).
   python figs.py SIMDIR OUTDIR
Symbols are those of the notes: k_x, k_y, k_z (the three momenta, angles), y (place of a packet inside its cell), y_1, y_2 (the two partners), d_0, d_pi (distance of the partners at the two ends of the half turn), Delta (gap), m (half the distance of the two lifts),
nu_0 (the strong number), nu_1, nu_2, nu_3 (answers of the slices at pi), k_1, k_2 (momenta along the two steps of a face), x (place of a cell in the block), z (depth of a cell under the top face of the block, also the depth in nm in the last figure), w (density of the electrons of the skin, mean 1), E (energy, in units of b), v (speed of the walkers, hbar = 1), alpha (direction of the momentum),
s_x, s_y (arrow of a walker), beta (angle through which a wave is turned), Phi (share of the wave per radian), varphi (flux through a cell in units of h/e), n_top, n_bottom (electrons gathered by the field on a face, per cell), N_z (thickness of the slab in cells)."""
import sys, json, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from matplotlib.colors import LinearSegmentedColormap, PowerNorm, ListedColormap
SIM, OUT = sys.argv[1], sys.argv[2]; B, O, G, K, P, S, Y = '#0b5fa5', '#c4470f', '#17845a', '#222222', '#7a4fa3', '#8a9299', '#a8761a'; J = lambda n: json.load(open(f'{SIM}/{n}.json')); PI = np.pi
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'legend.frameon': False, 'legend.fontsize': 9.5, 'lines.linewidth': 1.5, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
PT = dict(ls='', mfc='white', mew=1.2, ms=5); DOT = (0, (1, 2)); DASH = (0, (4, 3)); PAD = dict(fc='white', ec='none', pad=1.2, alpha=.85); SEA = LinearSegmentedColormap.from_list('sea', ['#ffffff', '#bcd6ea', '#5b9bcb', '#0b5fa5', '#06294a']); PAL = '#cfe0ee'


def frame(n, height, w=4.6, gap=.30, **k):
    f, a = plt.subplots(n, 1, figsize=(w, height), squeeze=False, **k); f.subplots_adjust(hspace=gap); return f, a[:, 0]


def mark(a, low=(), right=()):
    for i, x in enumerate(a): x.text(.982 if i in right else .018, .045 if i in low else .955, f'({"abcde"[i]})', transform=x.transAxes, va='bottom' if i in low else 'top', ha='right' if i in right else 'left', fontsize=11.5, zorder=9, color=K, bbox=PAD)


def save(f, name): f.savefig(f'{OUT}/{name}.pdf', dpi=400); f.savefig(f'{OUT}/{name}.png', dpi=200); plt.close(f)


def turnaxis(x, which='x', lo=0., name=r'$k_y$', last=True):
    t = [0, PI / 2, PI] if lo == 0 else [-PI, -PI / 2, 0, PI / 2, PI]; l = ['0', r'$\pi/2$', r'$\pi$'] if lo == 0 else [r'$-\pi$', r'$-\pi/2$', '0', r'$\pi/2$', r'$\pi$']
    getattr(x, f'set_{which}lim')(lo, PI); getattr(x, f'set_{which}ticks')(t); getattr(x, f'set_{which}ticklabels')(l if last else [])
    if last: getattr(x, f'set_{which}label')(name)


C, W, F, R, H, Q = (J(n) for n in ('cube', 'wrap', 'face', 'splash', 'half', 'problems'))

# ---- 1: the cube of the eight special points, and what a face sees of it
f = plt.figure(figsize=(4.6, 6.6)); x = f.add_axes([.02, .44, .96, .55]); q = np.array([.56, .30]); at = lambda a, b, c: np.array([a, c * 1.05]) * 2.1 + q * b * 1.35; sg = lambda a, b, c: -1 if (a, b, c) != (0, 0, 0) else 1
for c, col in ((0, B), (1, P)): z = np.array([at(0, 0, c), at(1, 0, c), at(1, 1, c), at(0, 1, c)]); x.fill(*z.T, color=col, alpha=.16, lw=0); x.plot(*np.vstack([z, z[:1]]).T, c=col, lw=1.4)
for a in (0, 1):
    for b in (0, 1): x.plot(*np.array([at(a, b, 0), at(a, b, 1)]).T, c=S, lw=1, ls=DASH if (a, b) == (0, 1) else '-')
for a in (0, 1):
    for b in (0, 1):
        for c in (0, 1): p = at(a, b, c); x.plot(*p, marker='o', ms=15, mfc='white' if sg(a, b, c) > 0 else K, mec=K, mew=1.2, zorder=5); x.text(*p, '$+$' if sg(a, b, c) > 0 else '$-$', color=K if sg(a, b, c) > 0 else 'white', ha='center', va='center', zorder=6, fontsize=13)
for p, e, n in ((at(0, 0, 0), at(1.42, 0, 0), '$k_x$'), (at(0, 1, 0), at(0, 1.75, 0), '$k_y$'), (at(0, 0, 0), at(0, 0, 1.3), '$k_z$')): x.annotate('', e, p, arrowprops=dict(arrowstyle='-|>', color=K, lw=.9, shrinkA=0), zorder=1); x.text(*(e + [.05, .05]), n)
x.text(*at(.5, .5, 0), '$k_z=0$', color=B, ha='center', va='center'); x.text(*at(.5, .5, 1), r'$k_z=\pi$', color=P, ha='center', va='center'); x.set(xlim=(-.35, 3.75), ylim=(-.3, 3.2)); x.set_aspect('equal'); x.axis('off')
y = f.add_axes([.25, .05, .5, .345]); y.set_aspect('equal'); turnaxis(y, 'x', 0, '$k_x$'); turnaxis(y, 'y', 0, '$k_y$'); y.minorticks_off(); y.tick_params(pad=11); y.fill([0, PI, PI, 0], [0, 0, PI, PI], color='#eef3f7', lw=0); t = np.linspace(0, PI / 2, 60); y.plot(1.15 * np.cos(t), 1.15 * np.sin(t), c=O, lw=2)
for a in (0, 1):
    for b in (0, 1): s = sg(a, b, 0) * sg(a, b, 1); y.plot(a * PI, b * PI, marker='o', ms=15, mfc='white' if s > 0 else K, mec=K, mew=1.2, zorder=5, clip_on=False); y.text(a * PI, b * PI, '$+$' if s > 0 else '$-$', color=K if s > 0 else 'white', ha='center', va='center', zorder=6, fontsize=13)
x.text(.0, .97, '(a)', transform=x.transAxes, va='top', fontsize=11.5); y.text(-.5, 1.0, '(b)', transform=y.transAxes, va='top', fontsize=11.5); save(f, 'cube')

# ---- 2: the walk from the lower slice to the upper one: the two packets, the distance of the partners, the gap
T = C['trip']; z = np.array([p['kz'] for p in T]); ky = np.linspace(0, PI, 33); f, a = frame(5, 9.6, gap=.14, gridspec_kw=dict(height_ratios=[1, 1, 1, .8, .8]))
for x, i, n in zip(a, (0, 16, 32), ('$k_z=0$', r'$k_z=\pi/2$', r'$k_z=\pi$')):
    y = np.array(T[i]['y']); y = y if y.shape[0] == 33 else y.T; u = np.unwrap(2 * PI * y, axis=0) / (2 * PI); best = [y[0].copy()]
    for r in y[1:]:                                                             # every packet goes on to the nearest place on the circle
        p = best[-1]; o = [r, r[::-1]]; e = [q - np.rint(q - p) for q in o]; best.append(min(e, key=lambda q: abs(q - p).sum()))
    u = np.array(best); u -= np.floor(u[0].mean())
    for s in (-2, -1, 0, 1, 2):
        for j, c in ((0, B), (1, O)): x.plot(ky, u[:, j] + s, c=c, lw=1.8)
    x.set(ylim=(-.3, 1.3), yticks=[0, .5, 1], ylabel='$y$'); turnaxis(x, last=i == 32); x.text(.97, .06, n, transform=x.transAxes, ha='right', bbox=PAD)
d = np.array([p['apart'] for p in T]); x = a[3]; x.plot(z, d[:, 0], c=G, label='$d_0$'); x.plot(z, d[:, 1], c=P, ls=DASH, label=r'$d_\pi$'); x.set(ylim=(-.03, .53), yticks=[0, .25, .5], ylabel=r'$d_0,\ d_\pi$'); turnaxis(x, last=False); x.legend(loc='upper right')
x = a[4]; x.plot(z, [p['gap'] for p in T], c=K); x.set(ylim=(0, 5.5), ylabel=r'$\Delta$'); turnaxis(x, name='$k_z$'); mark(a, low=(4,)); f.canvas.draw()
for x in a[3:]: p = x.get_position(); x.set_position([p.x0, p.y0 - .045, p.width, p.height])
save(f, 'trip')

# ---- 3: one knob, four numbers
f, a = frame(2, 4.6, gap=.10, gridspec_kw=dict(height_ratios=[1.5, 1])); L = np.array(Q['knob']['line']); D = Q['knob']['dots']; a[0].plot(L[:, 0], L[:, 1], c=B); a[0].plot([r[0] for r in D], [r[1] for r in D], c=B, marker='o', **PT, clip_on=False, zorder=5); a[0].set(xlim=(-13.5, 1.5), ylim=(0, 3.9), ylabel=r'$\Delta$', xticklabels=[])
x = a[1]; M = np.full((4, len(D)), np.nan)
for j, r in enumerate(D):
    if r[2] is not None: M[:, j] = r[2:]
x.pcolormesh(np.arange(1.5, 1.5 - len(D) - .5, -1), np.arange(5), M, cmap=ListedColormap(['#ffffff', B]), vmin=0, vmax=1, edgecolors='#b8c2c9', lw=.5); x.set(xlim=(-13.5, 1.5), ylim=(4, 0), xlabel='$m$', yticks=[.5, 1.5, 2.5, 3.5], yticklabels=[r'$\nu_0$', r'$\nu_1$', r'$\nu_2$', r'$\nu_3$']); x.set_xticks([-12, -8, -4, 0]); a[0].set_xticks([-12, -8, -4, 0]); a[0].set_xticklabels([]); x.tick_params(which='minor', left=False, right=False)
for m in (0, -4, -8, -12): x.axvspan(m - .5, m + .5, color='#e6e9ec', lw=0, zorder=3)
mark(a, right=(0,)); a[1].text(-.0, .0, ''); a[1].text(-.115, 1.0, '(b)', transform=a[1].transAxes, va='top', ha='right', fontsize=11.5); a[1].texts[0].remove(); save(f, 'kinds')

# ---- 4, 5: fences
def fence(x, key, last, name):
    m = F['maps'][key]; g = np.array(m['D']); e = np.linspace(-PI, PI, g.shape[0]); im = x.pcolormesh(e, e, g, cmap=SEA, norm=PowerNorm(.6, .08, np.quantile(g, .995), clip=True), shading='gouraud', rasterized=True); turnaxis(x, 'x', -PI, '$k_1$', last); turnaxis(x, 'y', -PI, '$k_2$'); x.set_aspect('equal'); x.minorticks_off(); x.tick_params(pad=7); p = m['pairs']
    for a, s in {(0, 0): p[0], (1, 0): p[1], (1, 1): p[2], (0, 1): p[3]}.items():
        for u in ((0,) if a[0] == 0 else (-1, 1)):
            for v in ((0,) if a[1] == 0 else (-1, 1)): x.plot(u * PI, v * PI, marker='o', ms=7, mfc=K if s < 0 else 'white', mec=K, mew=1.1, clip_on=False, zorder=6)
    x.text(.5, .955, name, transform=x.transAxes, va='top', ha='center', bbox=PAD); return im


f, a = frame(3, 9.0, w=3.4, gap=.10)
for i, (x, k, n) in enumerate(zip(a, ('strong 001', 'strong 110', 'strong 111'), ('(001)', '(110)', '(111)'))): fence(x, k, i == 2, n)
mark(a); save(f, 'fences')
f, a = frame(2, 6.1, w=3.4, gap=.10)
for i, (x, k, n) in enumerate(zip(a, ('corner 001', 'pile 110'), ('$(1;111)$', '$(0;001)$'))): fence(x, k, i == 1, n)
mark(a); save(f, 'others')

# ---- 6: the skin of the blocks, cut through the middle
f, a = frame(3, 8.4, w=4.3, gap=.18, gridspec_kw=dict(height_ratios=[1, .55, 1])); top = max(np.array(W[n]['W'])[W[n]['shape'][0] // 2].max() for n in ('strong', 'broken', 'weak'))
for i, (x, n) in enumerate(zip(a, ('strong', 'broken', 'weak'))): w = np.array(W[n]['W']); s = w[:, w.shape[1] // 2, ::-1].T; im = x.pcolormesh(np.arange(s.shape[1] + 1) + .5, np.arange(s.shape[0] + 1) + .5, s, cmap=SEA, norm=PowerNorm(.6, 0, 6), edgecolors='#dfe6ea', lw=.25); x.set_aspect('equal'); x.invert_yaxis(); x.set(ylabel='$z$', yticks=[1, 7, 14] if s.shape[0] == 14 else [1, 7], xticks=[1, 7, 14], xlabel='$x$' if i == 2 else ''); x.minorticks_off(); x.set_xticklabels(['1', '7', '14'] if i == 2 else [])
c = f.colorbar(im, ax=list(a), fraction=.05, pad=.04, ticks=[0, 1, 2, 4, 6]); c.set_label('$w$'); c.minorticks_off(); mark(a)
for x in a: x.texts[0].set_position((-.13, 1.0)); x.texts[0].set_ha('right')
save(f, 'skin')

# ---- 7: the cone: energy and arrow
c = np.array(F['cone']); r = np.hypot(c[:, 0], c[:, 1]); t = np.arctan2(c[:, 1], c[:, 0]); f, a = frame(2, 6.2, gap=.28); x = a[0]; q = np.linspace(0, 1.25, 60)
for al, col, mk, n in ((0., B, 'o', r'$\alpha=0$'), (PI / 6, O, 's', r'$\alpha=\pi/6$')): i = np.abs(t - al) < .02; x.plot(q, 1.6 * np.hypot(np.sin(q * np.cos(al)), np.sin(q * np.sin(al))), c=col); x.plot(r[i][::2], c[i, 2][::2], c=col, marker=mk, **PT, label=n)
x.plot(q, 1.6 * q, c=S, ls=DASH, lw=1.1); x.set(xlim=(0, 1.25), ylim=(0, 2), xlabel='$|\\mathbf{k}|$', ylabel='$E$'); x.legend(loc='lower right')
x = a[1]; i = np.abs(r - r[np.argmin(abs(r - .3))]) < 1e-3; u = np.mod(t[i], 2 * PI); o = np.argsort(u); q = np.linspace(0, 2 * PI, 200)
for j, col, mk, n, g in ((3, B, 'o', '$s_x$', np.sin(q)), (4, O, 's', '$s_y$', -np.cos(q))): x.plot(q, g, c=col); x.plot(u[o], c[i, j][o], c=col, marker=mk, **PT, label=n, clip_on=False, zorder=5)
x.set(xlim=(0, 2 * PI), ylim=(-1.15, 1.15), xlabel=r'$\alpha$', ylabel='$s_x,\\ s_y$', xticks=[0, PI / 2, PI, 3 * PI / 2, 2 * PI]); x.set_xticklabels(['0', r'$\pi/2$', r'$\pi$', r'$3\pi/2$', r'$2\pi$']); x.legend(loc='upper right', bbox_to_anchor=(.99, .97)); mark(a, low=(1,)); save(f, 'cone')

# ---- 8: the rock
f, a = frame(2, 6.4, gap=.12)
for x, k, lim in zip(a, ('0.03 1', '0.9 1.5'), ((2e-9, 3e-4), (3e-8, 3e-1))):
    r = R[k]; b = np.array(r['angle']); i = np.argsort(b); b = b[i]; m = np.abs(b) > .42
    for n, col, mk, l in (('face', B, 'o', 'face'), ('ordinary', O, 's', 'ordinary')):
        v = np.array(r[n])[i]; u = np.append(b[m], PI); w = np.append(v[m], v[0])
        if 'formula ' + n in r: g = np.array(r['formula ' + n])[i]; g = np.maximum(np.append(g[m], g[0]), 1e-12); x.plot(u[u < 0], g[u < 0], c=col); x.plot(u[u > 0], g[u > 0], c=col)
        else: x.plot(np.where(np.abs(u) > .42, u, np.nan)[u < 0], w[u < 0], c=col, lw=1); x.plot(u[u > 0], w[u > 0], c=col, lw=1)
        x.plot(u[::2], w[::2], c=col, marker=mk, **PT, label=l, clip_on=True, zorder=5)
    x.axvspan(-.42, .42, color='#e6e9ec', lw=0); x.set(yscale='log', ylim=lim, ylabel=r'$\Phi$'); turnaxis(x, 'x', -PI, r'$\beta$', k != '0.03 1')
a[0].lines[0].set_zorder(1); a[1].legend(loc='lower center', bbox_to_anchor=(.5, .02), handlelength=1); mark(a, right=(0, 1)); save(f, 'rock')

# ---- 9: half an electron for every flux quantum
f, a = frame(2, 6.2, gap=.28); x = a[0]; q = np.linspace(0, .18, 2); x.plot(q, -q / 2, c=O); x.plot(q, q / 2, c=B); x.axhline(0, c=K, lw=.8, ls=DOT)
for key, n, c, mk, l in (('odd', 'top', O, 'o', r'$n_{\mathrm{top}}$'), ('odd', 'floor', B, 's', r'$n_{\mathrm{bottom}}$'), ('even', 'top', G, 'D', r'$n_{\mathrm{top}}$, $m=3/2$')): d = H[key]['rows']; x.plot([r['phi'] for r in d], [r[n] for r in d], c=c, marker=mk, **PT, label=l, zorder=5)
x.set(xlim=(0, .18), ylim=(-.1, .1), xlabel=r'$\varphi$', ylabel=r'$n_{\mathrm{top}},\ n_{\mathrm{bottom}}$'); x.legend(loc='lower left', bbox_to_anchor=(.0, .0)); x.text(.105, .069, r'$+\varphi/2$', color=B, ha='right'); x.text(.15, -.063, r'$-\varphi/2$', color=O, ha='right')
x = a[1]; d = np.array(H['thick']); x.axhline(-.5, c=O); x.plot(d[:, 0], d[:, 1], c=O, marker='o', **PT, zorder=5); x.set(xlim=(1, 11), ylim=(-.66, -.46), xlabel='$N_z$', ylabel=r'$n_{\mathrm{top}}/\varphi$', xticks=[2, 4, 6, 8, 10]); x.text(10.7, -.493, r'$-1/2$', color=O, ha='right'); mark(a); save(f, 'half')

# ---- 10: the resident of Bi2Se3
f, a = frame(1, 3.2); x = a[0]; d = np.array(Q['depth']['profile']); x.plot(d[:, 0] / 10, d[:, 2] * 10, c=B); x.plot(d[::4, 0] / 10, d[::4, 1] * 10, c=B, marker='o', **PT, clip_on=False); x.set(xlim=(0, 4), ylim=(0, 1.2), xlabel='$z$ (nm)', ylabel=r'$|\psi|^2$ (nm$^{-1}$)'); save(f, 'depth')
print('10 figures')
