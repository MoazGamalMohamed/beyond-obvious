"""figs.py: all figures of the notes of Lecture 21, drawn from the files written by the programs in sim/ (fei, flow, signs, flux, problems).
   python figs.py SIMDIR OUTDIR
Symbols are those of the notes: k_x (momentum along the edge, an angle), E (energy), c (strength of the bridge between two sheets that turns the arrow), Delta (gap), y (place of a packet across the sheet, in houses), y_1, y_2 (the two partners),
y-bar (the middle between them), y* (the line that counts), eta (numbers of P f P), w (length of the ramp in houses), mu (energy at which we count), phi (flux through the tube in units of h/e), m (half the distance of the two lifts), lambda (strength of the bridges that break the centre of symmetry), nu (odd 1, even 0), T (temperature), G (conductance)."""
import sys, json, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from matplotlib.colors import ListedColormap
SIM, OUT = sys.argv[1], sys.argv[2]; B, O, G, K, P, S, Y = '#0b5fa5', '#c4470f', '#17845a', '#222222', '#7a4fa3', '#8a9299', '#a8761a'; J = lambda n: json.load(open(f'{SIM}/{n}.json')); PI = np.pi
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'legend.frameon': False, 'legend.fontsize': 9.5, 'lines.linewidth': 1.5, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
PT = dict(ls='', mfc='white', mew=1.2, ms=5); BULK = '#c9d6de'; DOT = (0, (1, 2)); DASH = (0, (4, 3)); PAD = dict(fc='white', ec='none', pad=1.2, alpha=.85)


def frame(n, height, w=4.6, gap=.30, **k):
    f, a = plt.subplots(n, 1, figsize=(w, height), squeeze=False, **k); f.subplots_adjust(hspace=gap); return f, a[:, 0]


def mark(a, low=(), right=()):
    for i, x in enumerate(a): x.text(.982 if i in right else .018, .045 if i in low else .955, f'({"abcd"[i]})', transform=x.transAxes, va='bottom' if i in low else 'top', ha='right' if i in right else 'left', fontsize=11.5, zorder=9, color=K, bbox=PAD)


def save(f, name): f.savefig(f'{OUT}/{name}.pdf', dpi=400); f.savefig(f'{OUT}/{name}.png', dpi=200); plt.close(f)


def threads(k, L, tol):
    """join the values of neighbouring k into lines: an open line goes on with the value nearest to its straight continuation, so lines may cross."""
    done, live = [], []
    for x, row in zip(k, L):
        ask = sorted((abs(v - (t[-1][1] + (t[-1][1] - t[-2][1] if len(t) > 1 else 0))), i, j) for j, t in enumerate(live) for i, v in enumerate(row)); used, kept = {}, {}
        for d, i, j in ask:
            if d < tol and i not in used and j not in kept: used[i] = kept[j] = True; live[j].append((x, row[i]))
        done += [t for j, t in enumerate(live) if j not in kept]; live = [t for j, t in enumerate(live) if j in kept] + [[(x, v)] for i, v in enumerate(row) if i not in used]
    return [np.array(t).T for t in done + live if len(t) > 1]


def half(x, last=True):
    x.set_xlim(0, PI); x.set_xticks([0, PI / 4, PI / 2, 3 * PI / 4, PI]); x.set_xticklabels(['0', r'$\pi/4$', r'$\pi/2$', r'$3\pi/4$', r'$\pi$'] if last else [])
    if last: x.set_xlabel(r'$k_x$')


F, X, Z, T, Q = (J(n) for n in ('flow', 'flux', 'signs', 'fei', 'problems'))

# ---- 1: one sheet and two sheets in the cold
f, a = frame(1, 3.3); x = a[0]
for n, c, m, t, at in (('one', B, 'o', 'one sheet', (2.0, 18.5)), ('two', O, 's', 'two sheets', (2.6, 2.7))): d = np.array(T['low'][n]); x.plot(d[:, 0], d[:, 1], c=c, marker=m, **{**PT, 'ls': '-', 'lw': 1.}); x.text(*at, t, color=c)
x.axhline(38.74, c=S, lw=1, ls=DASH); x.text(1.5, 42, r'$e^2/h$', color=K); x.set(xscale='log', yscale='log', xlim=(1.3, 400), ylim=(2, 600), xlabel=r'$T$ (K)', ylabel=r'$G$ ($\mu$S)'); save(f, 'fei')

# ---- 2: the border of two sheets, without and with a bridge; the gap that it opens
f, a = frame(3, 8.6, gap=.12); k = np.array(F['pictures']['k'])
for x, n, t in zip(a, ('0.0', '0.24'), ('$c=0$', '$c=0.24$')):
    r = F['pictures']['at'][n]; x.fill_between(k, r['lo'], -3, color=BULK, lw=0); x.fill_between(k, r['hi'], 3, color=BULK, lw=0)
    for q in threads(k, r['L'], .05): x.plot(*q, c=B, lw=1.6)
    x.axhline(0, c=K, lw=.9, ls=DOT); x.set(ylim=(-1.25, 1.25), ylabel=r'$E$'); half(x, n != '0.0'); x.text(.97, .06, t, transform=x.transAxes, ha='right')
x = a[2]; c = np.array([q['c'] for q in F['join']]); g = np.array([q['open'] for q in F['join']]); z = np.linspace(0, .4, 2); x.plot(z, 2 * Q['opening']['element'] * z, c=O); x.plot(c, g, c=O, marker='o', **PT, clip_on=False, zorder=5); x.set(xlim=(0, .4), ylim=(0, .8), xlabel=r'$c$', ylabel=r'$\Delta$'); mark(a, low=(0, 1)); p = x.get_position(); x.set_position([p.x0, p.y0 - .035, p.width, p.height]); save(f, 'join')

# ---- 3: places of the packets in half a turn
f, a = frame(2, 6.0, gap=.10)
for x, n, st in zip(a, ('odd', 'even'), (.72, .22)):
    r = F[n]; k = np.array(r['k']); y = np.array(r['y']); m = np.array(r['mid']); s0 = np.floor(y[0, 0]); y = y - s0; m = m - s0; x.axhline(st, c=K, lw=.9, ls=DOT); y = y[np.argsort(y[:, len(k) // 2])]
    for s in (-2, -1, 0, 1, 2):
        for j, c in ((0, B), (1, O)):
            x.plot(k, y[j] + s, c=c, lw=1.7 if s == 0 else 1.1, alpha=1 if s == 0 else .5); d = y[j] + s - st
            for q in np.nonzero(d[:-1] * d[1:] < 0)[0]: x.plot(k[q] - d[q] * (k[q + 1] - k[q]) / (d[q + 1] - d[q]), st, 'o', c=K, mfc='white', ms=6, mew=1.3, zorder=6)
    x.plot([0, 0, PI, PI], [y[0, 0], y[1, 0], y[0, -1], y[1, -1]], 'o', c=K, ms=3.6, clip_on=False, zorder=7)
    x.plot(k, m, c=G, ls=(0, (5, 2.5)), lw=1.4); x.set(ylim=(-.5, 1.5), ylabel=r'$y$'); half(x, n == 'even'); i = 78 if n == 'odd' else 40; q = k[i] + .04; x.text(q, y[1, i] + (.09 if n == 'odd' else .05), r'$y_2$', color=O); x.text(q, y[0, i] - .14, r'$y_1$', color=B); x.text(k[100], m[100] + .05, r'$\bar y$', color=G); x.text(.07, st + .035, r'$y^*$', color=K)
mark(a); save(f, 'flow')

# ---- 4: the places become energies: a gentle ramp, a steep one, a wall
f, a = frame(3, 8.6, gap=.10); r = F['odd']; k = np.linspace(0, PI, 81); yy = np.array(r['y']); kk = np.array(r['k'])
for x, w in zip(a, ('10', '2', '0')):
    for t in threads(k, r['ramp'][w], .06): x.plot(*t, c=B, lw=1.4)
    x.axhline(.5, c=K, lw=.9, ls=DOT); x.axhline(1, c=S, lw=.7); x.set(ylim=(0, 1.17), ylabel=r'$\eta$'); x.set_yticks([0, .2, .4, .6, .8, 1]); half(x, w == '0'); x.text(.97, .93, r'$w=%s$' % w, transform=x.transAxes, ha='right', va='center')
    if w == '10':
        for s in range(40):
            for j in (0, 1): z = (yy[j] + s - 10 + .5) / 10 + .5; ok = (z > .02) & (z < .98) & (np.arange(len(z)) % 12 == 0); x.plot(kk[ok], z[ok], c=O, marker='o', **{**PT, 'ms': 4, 'mew': 1.})
[x.text(.018, .93, f'({n})', transform=x.transAxes, va='center', fontsize=11.5) for x, n in zip(a, 'abc')]; save(f, 'ramp')

# ---- 5: Schroedinger's equation for the two sheets with a true border
f, a = frame(2, 6.0, gap=.10)
for x, n, mu in zip(a, ('odd', 'even'), (.2, .95)):
    r = F[n]['border']; k = np.array(r['k']); x.fill_between(k, r['lo'], -4, color=BULK, lw=0); x.fill_between(k, r['hi'], 4, color=BULK, lw=0)
    for t in threads(k, r['L'], .12): x.plot(*t, c=B, lw=1.7)
    x.axhline(mu, c=K, lw=.9, ls=DOT); x.text(2.9, mu + .06, r'$\mu$'); x.set(ylim=(-1.6, 1.9), ylabel=r'$E$'); half(x, n == 'even')
mark(a, low=(0, 1)); save(f, 'border')

# ---- 6: no momentum at all: the flux through the tube
f, a = frame(2, 6.0, gap=.10); ph = np.array(X['phi'])
for x, n in zip(a, ('one', 'two')):
    for t in threads(ph, X[n]['E'], .09): x.plot(*t, c=B, lw=1.5)
    x.axhline(0, c=K, lw=.9, ls=DOT); x.text(.012, .03, r'$\mu$'); x.set(xlim=(0, .5), ylim=(-.56, .56), ylabel=r'$E$'); x.set_xticks([0, .1, .2, .3, .4, .5])
    if n == 'one': x.set_xticklabels([])
    else: x.set_xlabel(r'$\phi$')
mark(a, low=(0, 1)); save(f, 'flux')

# ---- 7: four signs on the way of m; the map without signs
f, a = frame(2, 7.0, gap=.10); x = a[0]; R = Z['road']; mm, gg, nu = (np.array(v) for v in zip(*((r['m'], r['gap'], r.get('nu', -1)) for r in R))); z = np.linspace(-10, 2, 601); x.plot(z, 2 * np.minimum(np.minimum(abs(z), abs(z + 8)), abs(z + 4)), c=S, lw=1.1)
for v, c, s in ((-1, K, 'D'), (0, O, 's'), (1, B, 'o')): x.plot(mm[nu == v], gg[nu == v], c=c, marker=s, **PT, clip_on=False, zorder=5)
x.set(xlim=(-10, 2), ylim=(0, 7.4), ylabel=r'$\Delta$'); x.set_yticks([0, 1, 2, 3, 4]); x.set_xticklabels([])
for m0, s, v in ((1, '$-\\,-\\,-\\,-$', 0), (-2, '$+\\,-\\,-\\,-$', 1), (-6, '$+\\,+\\,+\\,-$', 1), (-9, '$+\\,+\\,+\\,+$', 0)): x.text(m0, 5.7, s, ha='center', fontsize=10.5); x.text(m0, 4.9, r'$\nu=%d$' % v, ha='center', color=(O, B)[v])
for m0 in (0, -4, -8): x.axvline(m0, c=S, lw=.8, ls=DASH)
x = a[1]; M = Z['map']; x.pcolormesh(np.array(M['m']), np.array(M['x']), np.array(M['nu']), cmap=ListedColormap(['#9aa4ab', '#f6e3d8', '#cfe0ef']), vmin=-1.5, vmax=1.5, shading='nearest', rasterized=True)
x.set(xlim=(-10, 2), ylim=(0, 1.6), xlabel=r'$m$', ylabel=r'$\lambda$')
for m0, v in ((1, 0), (-9.2, 0), (-2, 1), (-6, 1)): x.text(m0, .3, r'$\nu=%d$' % v, color=(O, B)[v], ha='center')
a[0].text(.018, .955, '(a)', transform=a[0].transAxes, va='top', fontsize=11.5); x.text(.018, .955, '(b)', transform=x.transAxes, va='top', fontsize=11.5); save(f, 'signs')
print('figures written')
