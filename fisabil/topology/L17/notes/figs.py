"""figs.py: all figures of the notes of Lecture 17, drawn from the files written by the programs in sim/ (packet, sea, guards).
   python figs.py SIMDIR OUTDIR
Symbols are those of the notes: the side of the house is the unit of length, so k_x, k_y (momentum over hbar) are the turns of the clock per step; tau (time), F (push along + x), F_0 (weakest push), x, y (mean place of the packet; y to the left of the push),
Delta k_x, Delta k_y (length and width of the strip between two roads), delta (phase of the strip), Delta y (side step), curvature F of the lowest band, sigma_H (Hall conductivity), n (electrons per house), J (strength of the exchange), s (strength of the
bridge that turns the spin), t_1, t_2 (strong and weak bridge between atoms of one kind), theta, phi (direction of the arrow of the first atom: angle from the normal, angle from x in the sheet), E_F (Fermi level)."""
import sys, json, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from matplotlib.colors import LinearSegmentedColormap
SIM, OUT = sys.argv[1], sys.argv[2]; B, O, G, K, P, S, Y = '#0b5fa5', '#c4470f', '#17845a', '#222222', '#7a4fa3', '#8a9299', '#a8761a'; J = lambda n: json.load(open(f'{SIM}/{n}.json')); pi = np.pi
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'legend.frameon': False, 'legend.fontsize': 9.5, 'lines.linewidth': 1.5, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
PT = dict(ls='', mfc='white', mew=1.2, ms=5); DIV = LinearSegmentedColormap.from_list('d', ['#0b4f8f', '#6fa8d8', '#f7f7f7', '#e3b45c', '#9a6a08']); UNIT = r'$\sigma_H\;/\;(e^2/h)$'


def frame(n, height, w=4.6, gap=.30, **k):
    f, a = plt.subplots(n, 1, figsize=(w, height), squeeze=False, **k); f.subplots_adjust(hspace=gap); return f, a[:, 0]


def mark(a, low=(), right=(), box=()):
    for i, x in enumerate(a): x.text(.982 if i in right else .018, .045 if i in low else .955, f'({"abcd"[i]})', transform=x.transAxes, va='bottom' if i in low else 'top', ha='right' if i in right else 'left', fontsize=11.5, zorder=9, **(dict(bbox=dict(fc='white', ec='none', pad=1.2, alpha=.85)) if i in box else {}))


def save(f, name): f.savefig(f'{OUT}/{name}.pdf', dpi=400); f.savefig(f'{OUT}/{name}.png', dpi=200); plt.close(f)


p, q, g = (J(n) for n in ('packet', 'sea', 'guards'))

# ---- 1: one electron, pushed
f, a = frame(3, 8.6, gap=.32); par = p['par']
for x0, x1 in par['on']: a[0].axvspan(x0, x1, fc='#eef1f4', ec='none', zorder=0)
for k, col, mk, lab, st in (('down', O, 's', 'moment down', 4), ('no turn', G, '^', r'moment up, $s=0$', 6), ('up', B, 'o', 'moment up', 4)):
    z = np.array(p[k]); a[0].plot(z[:, 0], z[:, 5], c=col); a[0].plot(z[::st, 0], z[::st, 3], mk, c=col, **PT, label=lab)
for x0, x1 in par['on']: a[0].text((x0 + x1) / 2, -3.95, 'force on', ha='center', va='center', fontsize=9.5, color='#55606a')
a[0].set(xlim=(0, 300), ylim=(-4.4, 4.4), xlabel=r'time $\tau$', ylabel=r'sideways shift $\Delta y$'); a[0].legend(loc='center', bbox_to_anchor=(.70, .665), handletextpad=.2, labelspacing=.25)
z = np.array(p['fan']); w = np.linspace(-.1, .1, 50); a[1].plot(w, p['up'][-1][3] * w, c=B, label=r'$\Delta y\,\Delta k_y$, $\Delta y$ from (a)'); a[1].plot(*z.T, 'o', c=O, **PT, label='closed strip, states only'); a[1].axhline(0, c=S, lw=.6); a[1].axvline(0, c=S, lw=.6)
a[1].set(xlim=(-.105, .105), ylim=(-.38, .38), xlabel=r'distance of the two paths $\Delta k_y$', ylabel=r'phase of the strip $\delta$'); a[1].legend(loc='upper right')
z = np.array(p['push']); z = np.vstack([z[:1], [[par['F'], *np.array(p['up'])[-1][[1, 3, 5]]]], z[1:]]); F0 = z[0, 0]; a[2].semilogx(z[:, 0] / F0, z[:, 3], c=B, label=r'$\int\mathcal{F}\,\mathrm{d}k_x$'); a[2].semilogx(z[:, 0] / F0, z[:, 2], 'o', c=O, **PT, label="Schrödinger's equation")
a[2].set(xlim=(.8, 20), ylim=(-3.6, -2.6), xlabel=r'strength of the force $F/F_0$', ylabel=r'sideways shift $\Delta y$', xticks=[1, 2, 4, 8, 16]); a[2].set_xticklabels(['1', '2', '4', '8', '16']); a[2].xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter()); a[2].legend(loc='upper right'); mark(a, low=(1,)); save(f, 'packet')

# ---- 2: the whole sea
f, a = frame(2, 6.4, gap=.30); z = np.array(q['curve']); a[0].axhline(0, c=S, lw=.6); a[0].plot(*z.T, c=K, label='sum over the Fermi sea'); z = np.array(q['push']); a[0].plot(z[:, 0], z[:, 1], 's', c=O, **PT, label='all electrons driven'); z = np.array(q['shore']); a[0].plot(z[:, 0], z[:, 1], 'o', c=B, **PT, label='phase round the Fermi surface')
z = np.array(q['low']); m = z[:, 0] <= .16; a[0].plot(z[m, 0], z[m, 1], c=G, lw=1.3, ls=(0, (4, 2)), label='centre of the band alone'); a[0].set(xlim=(0, 2), ylim=(-.36, .36), xlabel=r'electrons per unit cell $n$', ylabel=UNIT); a[0].legend(loc='lower center', bbox_to_anchor=(.5, .0), labelspacing=.25, handlelength=1.6)
z = np.array(q['hole']); w = np.linspace(0, .16, 50); a[1].plot(z[:, 0], z[:, 2], c=K, lw=1.2); a[1].plot(z[:, 0], z[:, 2], 'o', c=K, **PT, label='sum over the Fermi sea'); a[1].plot(z[:, 0], z[:, 3], c=B, lw=1.2); a[1].plot(z[:, 0], z[:, 3], 'D', c=B, **{**PT, 'ms': 4.6}, label='phase round the Fermi surface'); a[1].axhline(0, c=S, lw=.6); a[1].axhline(1, c=S, lw=.6)
a[1].annotate('', (.1, np.interp(.1, z[:, 0], z[:, 2]) - .03), (.1, np.interp(.1, z[:, 0], z[:, 3]) + .03), arrowprops=dict(arrowstyle='<->', color=Y, lw=1.2)); a[1].text(.104, .2, r'$C=1$', color=K, va='center'); a[1].set(xlim=(0, .16), ylim=(-.6, 1.25), xlabel='electrons removed, per unit cell', ylabel=UNIT); a[1].legend(loc='center left', bbox_to_anchor=(.0, .52)); mark(a, low=(1,)); save(f, 'sea')

# ---- 3: who makes the curvature
f, a = frame(3, 9.6, gap=.30); z = np.array(q['profile']); w = np.linspace(-pi, pi, 400); zz = np.vstack([z[::-1] * [-1, 1, 1], z]); a[0].plot(w, -.5 / (w**2 + 1)**1.5, c=B, label='tip of a cone'); a[0].plot(zz[::3, 0], zz[::3, 1], 'o', c=O, **PT, label='crystal'); a[0].axhline(0, c=S, lw=.6)
a[0].set(xlim=(-pi, pi), ylim=(-.62, .62), xlabel=r'$k_x$', ylabel=r'curvature $\mathcal{F}$', xticks=[-pi, -pi / 2, 0, pi / 2, pi]); a[0].set_xticklabels([r'$-\pi$', r'$-\pi/2$', '0', r'$\pi/2$', r'$\pi$']); a[0].legend(loc='upper center')
v = np.array(q['both']['v']); M = np.array(q['both']['s']); c = a[1].contourf(v, v, -M, np.linspace(0, .48, 13), cmap=LinearSegmentedColormap.from_list('b', ['#f7f7f7', '#6fa8d8', '#0b4f8f'])); a[1].contour(v, v, -M, [.1, .2, .3, .4], colors='white', linewidths=.7); f.colorbar(c, ax=a[1], pad=.02, ticks=[0, .12, .24, .36, .48], label=r'$-$' + UNIT); a[1].set(xlabel=r'spin-orbit coupling $s$', ylabel=r'strength of the exchange $J$', xticks=[0, .5, 1, 1.5, 2], yticks=[0, .5, 1, 1.5, 2])
z = np.array(q['turn']); a[2].axhline(0, c=S, lw=.6); a[2].plot(z[:, 0], z[:, 1], c=B, lw=1.2); a[2].plot(*z.T, 'o', c=B, **PT); a[2].set(xlim=(0, 180), ylim=(-.24, .24), xlabel=r'angle of the moment from the normal (degrees)', ylabel=UNIT, xticks=range(0, 181, 45)); mark(a, low=(0,), box=(1,)); save(f, 'make')


# ---- 4: two crystals with opposite arrows
def crystal(x, alter):
    for i in range(-1, 4):
        for j in range(-1, 4):
            for (u, w), first in (((i, j), True), ((i + .5, j + .5), False)):
                horizontal = first or not alter
                x.plot([u - .5, u + .5], [w, w], c='#39434b', lw=3.2 if horizontal else 1., zorder=2, solid_capstyle='butt') if alter else x.plot([u - .5, u + .5], [w, w], c='#39434b', lw=1.8, zorder=2)
                x.plot([u, u], [w - .5, w + .5], c='#39434b', lw=1. if horizontal else 3.2, zorder=2, solid_capstyle='butt') if alter else x.plot([u, u], [w - .5, w + .5], c='#39434b', lw=1.8, zorder=2)
                for du, dw in (((.5, 0), (-.5, 0)) if horizontal else ((0, .5), (0, -.5))) if alter else ((.5, 0), (-.5, 0), (0, .5), (0, -.5)): x.plot(u + du, w + dw, 's', c='#6b757d', ms=5.5, zorder=3)
                x.plot(u, w, 'o', mfc='#d8e6f3' if first else '#f7d6c6', mec=B if first else O, ms=17, mew=1.4, zorder=4)
                x.plot(u, w, 'o', c=B, ms=5, zorder=5) if first else x.plot(u, w, 'x', c=O, ms=9, mew=2., zorder=5)
    x.plot([0, 1, 1, 0, 0], [0, 0, 1, 1, 0], c=G, lw=1.6, ls=(0, (4, 2.4)), zorder=6); x.set(xlim=(-.62, 2.12), ylim=(-.42, 1.86), aspect='equal', xlabel=r'$x$', ylabel=r'$y$', xticks=[0, 1, 2], yticks=[0, 1])


f, a = frame(2, 7.4, gap=.24); crystal(a[0], False); crystal(a[1], True)
for x in a: x.minorticks_off()
mark(a, box=(0, 1)); save(f, 'setup')

# ---- 5: the flower
f, a = frame(3, 11.2, 4.6, gap=.27); an = np.arange(73) * 2 * pi / 72
for i, col, lab in ((0, B, r'spin up'), (1, O, r'spin down')): r = np.array(g['egg'][i] + g['egg'][i][:1]); a[0].fill(r * np.cos(an), r * np.sin(an), fc=col, alpha=.16, ec='none'); a[0].plot(r * np.cos(an), r * np.sin(an), c=col, label=lab)
w = g['par']; e0 = g['par']['mu'] + w['J'] + 2 * (w['t1'] + w['t2']); r = np.sqrt(e0 / (w['t1'] * np.cos(an)**2 + w['t2'] * np.sin(an)**2)); a[0].plot(r * np.cos(an), r * np.sin(an), c=K, lw=1., ls=(0, (3, 2)))
a[0].text(.72, 1.32, 'spin up', fontsize=10); a[0].text(.74, -.9, 'spin down', fontsize=10); a[0].annotate('ellipse', (r[21] * np.cos(an[21]), r[21] * np.sin(an[21])), (-1.62, 1.02), fontsize=10, arrowprops=dict(arrowstyle='-', color=S, lw=.8))
for x, t in ((a[1], 0), (a[2], 12)):
    d = g['film'][t]; F = np.array(d['F']).T; im = x.imshow(F, origin='lower', extent=(-1.8, 1.8, -1.8, 1.8), cmap=DIV, vmin=-.5, vmax=.5, interpolation='bilinear', aspect='equal'); f.colorbar(im, ax=x, pad=.02, shrink=.95, label=r'curvature of the occupied states')
    for r in d['shore']: r = np.array(r + r[:1]); X, Z = r * np.cos(an), r * np.sin(an); out = (abs(X) > 1.8) | (abs(Z) > 1.8); X[out] = np.nan; x.plot(X, Z, c=K, lw=1.1)
for x in a: x.set(xlim=(-1.8, 1.8), ylim=(-1.8, 1.8), xlabel=r'$k_x$', ylabel=r'$k_y$', aspect='equal', xticks=[-1, 0, 1], yticks=[-1, 0, 1])
mark(a, box=(1, 2)); save(f, 'flower')

# ---- 6: guards
f, a = frame(3, 9.8, gap=.31); z = np.array(g['petal'][1]); up = np.array(g['petal'][0])
for d, col, lab in ((up, S, 'upright'), (z, None, 'tilted')):
    for i, c2, axis in ((1, B, 'k_x'), (3, Y, 'k_y')): a[0].plot(d[0], d[i + 1], c=c2, lw=1.5 if col is None else 1., ls='-' if col is None else (0, (4, 2.4))); a[0].plot(d[0][::4], d[i][::4], 'o' if i == 1 else 's', c=c2, **{**PT, 'ms': 5 if col is None else 3.6}, label=rf'along ${axis}$' if col is None else None)
a[0].axhline(0, c=S, lw=.6); a[0].set(xlim=(0, 1.42), ylim=(-3.2, 5.2), xlabel=r'distance from the centre $|\mathbf{k}|$', ylabel=r'curvature $\mathcal{F}$'); a[0].plot([], [], c=K, label=r'tilted by $55^\circ$'); a[0].plot([], [], c=K, lw=1., ls=(0, (4, 2.4)), label='upright'); a[0].legend(loc='upper right', ncol=2, columnspacing=1.)
z = np.array(g['turn']); w = np.linspace(0, 360, 400); a[1].axhline(0, c=S, lw=.6); a[1].plot(w, z[0, 1] * np.cos(2 * np.radians(w)), c=K, lw=1.1, label=r'$\propto\cos2\phi$'); a[1].plot(z[:, 0], z[:, 1], 'o', c=B, **PT, label='sum over the Fermi seas'); a[1].plot(z[:, 0], z[:, 2], 'x', c=O, ms=5, mew=1.2, label='phases round the Fermi surfaces')
a[1].set(xlim=(0, 360), ylim=(-.085, .115), xlabel=r'direction of the tilt $\phi$ (degrees)', ylabel=UNIT, xticks=range(0, 361, 90)); a[1].legend(loc='upper right', ncol=2, columnspacing=.9, handletextpad=.3, handlelength=1.3)
M = np.array(g['fine']); M = np.hstack([M, M[:, :1]]); th, ph = np.linspace(0, 180, M.shape[0]), np.linspace(0, 360, M.shape[1]); c = a[2].contourf(ph, th, M, np.linspace(-.07, .07, 15), cmap=DIV); a[2].axhline(90, c=K, lw=1., ls=(0, (4, 2.4))); [a[2].axvline(w, c=K, lw=1., ls=(0, (4, 2.4))) for w in (45, 135, 225, 315)]; f.colorbar(c, ax=a[2], pad=.02, ticks=[-.06, -.03, 0, .03, .06], label=UNIT); a[2].set(xlabel=r'$\phi$ (degrees)', ylabel=r'$\theta$ (degrees)', xticks=range(0, 361, 90), yticks=range(0, 181, 45), ylim=(180, 0)); mark(a, low=(0,), right=(0,), box=(2,)); save(f, 'guards')

# ---- 7: three magnets
f, a = frame(1, 3.1); a = a[0]; d = g['level']; m = np.array(d['mu']); a.axhline(0, c=S, lw=.6)
for k, col, mk, lab in (('alter', B, 'o', 'altermagnet, tilted'), ('ferro', O, 's', 'ferromagnet'), ('antiferro', G, '^', 'antiferromagnet'), ('straight', P, 'x', 'altermagnet, upright')): z = np.array(d[k]); a.plot(m, z, c=col, lw=1.2); a.plot(m[::3], z[::3], mk, c=col, **({**PT, 'mfc': 'white'} if mk != 'x' else dict(ls='', ms=5, mew=1.2)), label=lab)
a.set(xlim=(-5.4, -3.6), ylim=(-.05, .125), xlabel=r'Fermi level $E_F/t_1$', ylabel=UNIT); a.legend(loc='upper left', ncol=2, columnspacing=1., handletextpad=.2); save(f, 'three')
