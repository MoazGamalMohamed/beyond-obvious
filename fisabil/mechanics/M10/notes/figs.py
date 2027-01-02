"""figs.py: the data figures of the notes of Lecture 10, drawn from the file that the simulation writes.
   python figs.py OUTDIR          (reads turning.json in OUTDIR)
Symbols are those of the notes: v, e, p, Delta phi, varpi, m, a, a', r_s, r_0. Points are results of the program or measurements; a line from a formula is named in the caption."""
import json, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
OUT = sys.argv[1]; D = json.load(open(f'{OUT}/turning.json')); B, O, G, K, P = '#0b5fa5', '#c4470f', '#17845a', '#222222', '#7a4fb5'
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True,
                     'ytick.right': True, 'xtick.minor.visible': True, 'ytick.minor.visible': True, 'xtick.major.size': 5, 'ytick.major.size': 5, 'xtick.minor.size': 2.5, 'ytick.minor.size': 2.5, 'legend.frameon': False, 'legend.fontsize': 9.5,
                     'legend.handlelength': 1.8, 'lines.linewidth': 1.5, 'lines.markersize': 4.2, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})


def frame(n, height, share=True, side='left', **k):
    f, a = plt.subplots(n, 1, figsize=(4.6, height), sharex=share, squeeze=False, **k); a = a[:, 0]
    for i, x in enumerate(a if n > 1 else []): x.text(.975 if side[i:i + 1] == 'r' else .018, .955, f'({"abc"[i]})', transform=x.transAxes, va='top', ha='right' if side[i:i + 1] == 'r' else 'left', fontsize=11.5)
    return f, a


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


def two(h=7.6, r=(1, 1), s=.24): f, (p, q) = plt.subplots(2, 1, figsize=(4.6, h), gridspec_kw={'height_ratios': r}); f.subplots_adjust(hspace=s); return f, p, q
def tag(x, t, y=.962): x.text(.018, y, t, transform=x.transAxes, va='top', fontsize=11.5)


# 1. the orbit and the circle of the velocity, for the pulls 1/r^2 and 1/r^2.1
S = D['circle']; N = S['near']; f, p, q = two(8.0, (1, 1.12)); k = slice(0, None, 10)
p.plot(N['x'], N['y'], c=O, lw=.9, label=r'$F\propto1/r^{2.1}$'); p.plot(S['x'], S['y'], c=B, lw=2, label=r'$F\propto1/r^{2}$'); p.plot([0], [0], 'o', c=K, ms=6)
p.set(xlabel='$x$', ylabel='$y$', xlim=(-1.0, 1.25), ylim=(-.95, 1.5)); p.set_aspect('equal'); p.legend(loc='upper right', ncol=2, columnspacing=1); tag(p, '(a)')
t = np.linspace(0, 2 * np.pi, 400); q.plot(N['vx'], N['vy'], c=O, lw=.9, label=r'$F\propto1/r^{2.1}$'); q.plot(np.array(S['vx'])[k], np.array(S['vy'])[k], 'o', c=B, label=r'$F\propto1/r^{2}$'); q.plot(S['c'][0] + S['rad'] * np.cos(t), S['c'][1] + S['rad'] * np.sin(t), c=K, lw=1, label='circle')
q.plot([0], [0], '+', c=K, ms=10); q.plot(*[[i] for i in S['c']], 'x', c=K, ms=7); q.set(xlabel='$v_x$', ylabel='$v_y$', xlim=(-2.1, 2.1), ylim=(-2.75, 2.0)); q.set_aspect('equal'); q.legend(loc='upper center', ncol=3, columnspacing=.9, handlelength=1.3); tag(q, '(b)'); save(f, 'circle')

# 2. angle between two nearest points against the power p
S = D['power']; x = np.linspace(.8, 2.75, 300); f, (p,) = frame(1, 3.5); deg = lambda p_: 360 / np.sqrt(3 - p_); p.axhline(360, c=K, lw=.6); p.axvline(2, c=K, lw=.6)
p.plot(x, deg(x), c=K, label=r'$2\pi/\sqrt{3-p}$'); p.plot(S['p'], S['sim'], 'o', c=B, ms=5.5, label='almost a circle'); p.plot(S['p'], S['far'], 's', c=O, mfc='none', ms=6, label='long orbit'); p.set(xlim=(.8, 2.7), ylim=(220, 600), xlabel='$p$', ylabel=r'$\Delta\varphi$ (degrees)'); p.legend(loc='upper left'); save(f, 'power')

# 3. the share of the planets: each alone, and the direction of the nearest point for 200 years
S = D['planets']; names = S['names']; f, p, q = two(7.0, (1, 1.05), .36); i = np.arange(len(names)); CL = [277.856, 90.038, 2.536, 153.584, 7.302, .141, .042]                              # the last list: Clemence 1947
p.semilogy(i, CL, '_', c=K, ms=22, mew=1.4, label='Clemence (1947)'); p.semilogy(i, S['each'], 'o', c=B, ms=6, label='our calculation'); p.semilogy(i, S['ring'], '^', c=O, mfc='none', ms=8, label='ring')
p.set_xticks(i); p.set_xticklabels([n[:7] for n in names], fontsize=9.5); p.tick_params(axis='x', which='minor', bottom=False, top=False); p.set(xlim=(-.6, len(names) - .4), ylim=(.02, 1e3), ylabel='turn (arcsec in a century)'); p.legend(loc='lower left'); tag(p, '(a)'); p.texts[-1].set_position((.93, .962))
t = np.array(S['t']); q.plot(t, S['wf'], c=B, lw=2.2, label='with the new term'); q.plot(t[::5], S['wj'][::5], 'o', c=K, mfc='none', ms=5, label='NASA/JPL'); q.plot(t, S['wn'], c=O, ls='--', label='Newton alone'); q.set(xlim=(1900, 2100), ylim=(0, 1300), xlabel='year', ylabel=r'$\varpi(t)-\varpi(1900)$ (arcsec)'); q.legend(loc='upper left', bbox_to_anchor=(.06, 1)); tag(q, '(b)'); save(f, 'planets')

# 4. free fall near a mass: the turn in one round over its first formula, and an orbit very near
S = D['einstein']; x, y = np.array(S['x']), np.array(S['turn']); f, p, q = two(7.6, (1, 1.35), .3); p.axhline(1, c=K, lw=1, label=r'$\Delta\varpi=3\pi r_s/r_0$'); p.semilogx(x, y / (3 * np.pi * x), 'o', c=B, ms=5.5, label='free fall'); p.set(xlim=(7e-5, .15), ylim=(.9, 1.85), xlabel='$r_s/r_0$', ylabel=r'$\Delta\varpi\,/\,(3\pi r_s/r_0)$'); p.legend(loc='upper left', bbox_to_anchor=(.07, 1)); tag(p, '(a)')
q.plot(*S['rose'], c=B, lw=1.3); q.add_patch(plt.Circle((0, 0), .06, color=K)); q.set(xlabel='$x/r_0$', ylabel='$y/r_0$', xlim=(-2.2, 2.2), ylim=(-2.2, 2.2)); q.set_aspect('equal'); tag(q, '(b)', .975); save(f, 'einstein')
