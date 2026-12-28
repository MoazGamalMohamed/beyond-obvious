"""figs.py: all figures of the notes of Lecture 11, drawn from the files written by the programs in sim/ (orbit, seats, stairs).
   python figs.py SIMDIR OUTDIR
Symbols are those of the notes: x, y (place on the sheet), l (magnetic length, sqrt(hbar / e B)), omega_c (cyclotron frequency), E (energy), n (number of a level, from 0), s (strength of the dirt),
alpha (flux through one small square of the lattice, in units of h/e), t (hopping), r (distance from the centre), nu (electrons per seat = filling factor), R_H (Hall resistance)."""
import sys, json, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
SIM, OUT = sys.argv[1], sys.argv[2]; B, O, G, K, P = '#0b5fa5', '#c4470f', '#17845a', '#222222', '#7a4fa3'; J = lambda n: json.load(open(f'{SIM}/{n}.json')); pi = np.pi
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'legend.frameon': False, 'legend.fontsize': 9.5, 'lines.linewidth': 1.5, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
PT = dict(ls='', mfc='white', mew=1.2, ms=5)


def frame(n, height, w=4.6, side='lll', **k):
    f, a = plt.subplots(n, 1, figsize=(w, height), squeeze=False, **k); a = a[:, 0]
    if n > 1:
        f.subplots_adjust(hspace=.30)
        for i, x in enumerate(a): x.text(.982 if side[i] == 'r' else .018, .955, f'({"abcd"[i]})', transform=x.transAxes, va='top', ha='right' if side[i] == 'r' else 'left', fontsize=11.5, zorder=9)
    return f, a


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


o, s, st = J('orbit'), J('seats'), J('stairs')

# ---- 1: three speeds, one period; the walk across the push
f, a = frame(2, 6.6, 4.4)
for t, c, m in zip(o['turns'], (B, O, G), 'os^'):
    p = np.array(t['path']); p = p - (p.max(0) + p.min(0)) / 2; a[0].plot(*p.T, c=c, label=rf"$v/(\ell\omega_c)={t['v']:.0f}$"); n = len(p) - 1; q = p[[0, n // 4, n // 2]]; a[0].plot(*q.T, m, c=c, **PT)
a[0].set(xlim=(-7.4, 13.6), ylim=(-7.4, 7.4), xlabel=r'$x/\ell$', ylabel=r'$y/\ell$', aspect='equal'); a[0].legend(loc='upper right', handlelength=1.2)
for t, c in zip(o['drift'][:3], (K, B, O)):
    p = np.array(t['path']); q = np.stack([-(p[:, 1] - p[0, 1]), p[:, 0] - p[0, 0]], 1); a[1].plot(*q.T, c=c, label=rf"$v/(\ell\omega_c)={t['v']:.0f}$")      # turned by a quarter: the electric push points down, the walk goes to the right
yl = a[1].get_ylim(); a[1].set(xlabel=r'$x/\ell$', ylabel=r'$y/\ell$', ylim=(yl[0], yl[1] + .42 * (yl[1] - yl[0]))); a[1].legend(loc='upper right', ncol=3, handlelength=1.1, columnspacing=.9); save(f, 'turns')

# ---- 2: the seats counted; dirt makes the level wide and keeps the number
f, a = frame(2, 6.2); C = s['count']
for c, col, m, lab in ((C[0], B, 'o', r'$N_\Phi=6$'), (C[1], O, 's', r'$N_\Phi=12$, twice the field'), (C[2], G, '^', r'$N_\Phi=12$, twice the area'), (C[3], P, 'D', r'$N_\Phi=6$, half the mass')):
    E = np.array(c['E'])[:36] / c['w']; i = (np.arange(len(E)) + .5) / c['NF']; a[0].plot(i, E + {'o': 0, 's': .0, '^': 0, 'D': 0}[m], m, c=col, **{**PT, 'ms': 7.5 if m == 'o' else 4 if m == 's' else 5.5 if m == '^' else 3}, label=lab)
for n in range(3): a[0].plot([n, n + 1], [n + .5] * 2, c=K, lw=.8, zorder=0)
a[0].set(xlim=(0, 3), ylim=(0, 3.1), xlabel=r'(number of the state $-\,\frac{1}{2}$) / $N_\Phi$', ylabel=r'$E/\hbar\omega_c$'); a[0].legend(loc='upper left', bbox_to_anchor=(.06, 1.0))
for d, c, m in zip(s['dirt'], (K, B, G, O), 'osD^'): E = np.array(d['E'])[:16]; a[1].plot((np.arange(16) + .5) / 8, E, m, c=c, **PT, label=rf"$s={d['s']:g}$")
for n in range(2): a[1].plot([n, n + 1], [n + .5] * 2, c=K, lw=.8, zorder=0)
a[1].set(xlim=(0, 2), ylim=(0, 2.05), xlabel=r'(number of the state $-\,\frac{1}{2}$) / $N_\Phi$,  $N_\Phi=8$', ylabel=r'$E/\hbar\omega_c$'); a[1].legend(loc='upper left', bbox_to_anchor=(.06, 1.0), ncol=2); save(f, 'seats')

# ---- 3: the energies against the field
f, a = frame(1, 3.2); a = a[0]; al = np.array([q['b'] for q in s['fan']]) / 2 / pi; E = np.array([q['e'] for q in s['fan']]); u = np.linspace(0, .0215, 50)
for n, c in zip(range(5), (B, O, G, P, K)): a.plot(1e3 * u, 4 * pi * u * (n + .5), c=c, lw=1); a.plot(1e3 * al, E[:, n], 'o', c=c, **PT); a.text(21.9, 4 * pi * .0215 * (n + .5), rf'$n={n}$', color=c, va='center', fontsize=10)
a.set(xlim=(0, 21.5), ylim=(0, 1.25), xlabel=r'$10^3\,\alpha$', ylabel=r'$E/t$'); save(f, 'fan')

# ---- 4: the rings and the sea
f, a = frame(1, 3.0); a = a[0]; R = s['rings']; r = np.array(R['r']); x = np.linspace(0, 9, 400); fac = 1.
for l, q in enumerate(R['one']): a.plot(r, q, c=B, lw=.9, alpha=.8, label='one state' if l == 0 else None)
for l in range(20): fac = 1 if l == 0 else fac * l; a.plot(x, (x * x / 2)**l / fac * np.exp(-x * x / 2), c=O, lw=.8, ls=(0, (4, 4)), label=r'$(r^2/2\ell^2)^l\,e^{-r^2/2\ell^2}/l!$' if l == 0 else None)
a.plot(r, R['sea'], c=K, lw=2, label='the 20 states together'); a.set(xlim=(0, 9), ylim=(0, 1.55), xlabel=r'$r/\ell$', ylabel=r'electrons per flux quantum'); a.legend(loc='upper right'); save(f, 'rings')

# ---- 5: the straight line and the staircase
f, a = frame(1, 3.5); a = a[0]; nu, m, e, md = (np.array(st[k]) for k in ('nu', 's', 'err', 'mid')); u = np.linspace(0, 3.6, 9); a.plot(u, u, c=K, lw=1.1, label=r'clean sheet: $\nu$'); a.step(nu, md, where='mid', c=B, lw=1.6, label='with impurities: median of the samples'); a.errorbar(nu, m, e, c=O, marker='o', **{**PT, 'ms': 3.8, 'mew': 1}, elinewidth=.9, label='with impurities: mean value')
a.set(xlim=(0, 3.6), ylim=(-.1, 4.3), xlabel=r'$\nu$', ylabel=r'$(h/e^2)/R_H$'); a.legend(loc='upper left'); save(f, 'stairs'); print('5 figures')
