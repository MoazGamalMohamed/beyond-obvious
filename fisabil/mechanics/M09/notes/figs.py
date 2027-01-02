"""figs.py: the data figures of the notes of Lecture 9, drawn from the file that the simulation writes.
   python figs.py OUTDIR          (reads orbits.json in OUTDIR)
Symbols are those of the notes: m_1, m_2, mu, r, phi, l, U_eff, E, e, a, tau, u. Points are results of the program or measurements; a line from a formula is named in the caption."""
import json, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
OUT = sys.argv[1]; D = json.load(open(f'{OUT}/orbits.json')); B, O, G, K, P = '#0b5fa5', '#c4470f', '#17845a', '#222222', '#7a4fb5'
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True,
                     'ytick.right': True, 'xtick.minor.visible': True, 'ytick.minor.visible': True, 'xtick.major.size': 5, 'ytick.major.size': 5, 'xtick.minor.size': 2.5, 'ytick.minor.size': 2.5, 'legend.frameon': False, 'legend.fontsize': 9.5,
                     'legend.handlelength': 1.8, 'lines.linewidth': 1.5, 'lines.markersize': 4.2, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})


def frame(n, height, share=True, side='left', **k):
    f, a = plt.subplots(n, 1, figsize=(4.6, height), sharex=share, squeeze=False, **k); a = a[:, 0]
    for i, x in enumerate(a if n > 1 else []): x.text(.975 if side[i:i + 1] == 'r' else .018, .955, f'({"abc"[i]})', transform=x.transAxes, va='top', ha='right' if side[i:i + 1] == 'r' else 'left', fontsize=11.5)
    return f, a


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)



# 1. two bodies and the one body of the reduced mass
S = D['pair']; f, (p, q) = plt.subplots(2, 1, figsize=(4.6, 7.4), gridspec_kw={'height_ratios': [1.05, 1]}); f.subplots_adjust(hspace=.24)
p.plot(*S['a'], c=B, label='body 1'); p.plot(*S['b'], c=O, label='body 2'); p.plot(*S['c'], c=K, ls='--', lw=1.2, label='centre of mass'); p.set(xlabel='$x$', ylabel='$y$', xlim=(-5.4, .6), ylim=(-1.4, 4.2)); p.set_aspect('equal'); p.legend(loc='upper right'); p.text(.02, .965, '(a)', transform=p.transAxes, va='top')
q.plot(*S['d'], c=B, label=r'$\vec r=\vec r_1-\vec r_2$'); k = slice(0, None, 9); q.plot(np.array(S['one'][0])[k], np.array(S['one'][1])[k], 'o', c=O, ms=3.4, label=r'one body, mass $\mu$'); q.plot([0], [0], '+', c=K, ms=9); q.set(xlabel=r'$x_1-x_2$', ylabel=r'$y_1-y_2$', xlim=(-3.2, 2.2), ylim=(-2.1, 3.3)); q.set_aspect('equal'); q.legend(loc='upper right'); q.text(.02, .965, '(b)', transform=q.transAxes, va='top'); save(f, 'pair')

# 2. the Earth in 2027: change of distance, speed and swept area in percent of their mean
S = D['earth']; d = np.arange(len(S['r'])) + 1; c = lambda a: (np.array(a) / np.mean(a) - 1) * 100; f, (p, q) = frame(2, 5.0); f.subplots_adjust(hspace=.08); p.plot(d, c(S['r']), c=B, label='distance $r$'); p.plot(d, c(S['v']), c=O, ls='--', label='speed $v$'); p.plot(d, c(S['area']), c=G, lw=2, label='area in a day'); p.set(ylabel='change (%)', ylim=(-2.2, 3.4)); p.legend(loc='upper center', ncol=3, columnspacing=.9, handlelength=1.4)
q.plot(d, c(S['area']), c=G, lw=2); q.set(xlim=(1, 366), ylim=(-.09, .09), xlabel='day of the year 2027', ylabel='area in a day, change (%)'); f.align_ylabels(); save(f, 'earth')

# 3. the valley, and the trap of the sign
S = D['valley']; L, mu, k, E = S['L'], S['mu'], S['k'], S['E']; x = np.linspace(.25, 5, 600); f, (p, q) = plt.subplots(2, 1, figsize=(4.6, 6.0)); f.subplots_adjust(hspace=.3); U, R = -k / x, L ** 2 / (2 * mu * x ** 2)
p.plot(x, R, c=G, ls='--', label=r'$\ell^2/2\mu r^2$'); p.plot(x, U, c=O, ls='-.', label='$U(r)$'); p.plot(x, U + R, c=P, lw=2.3, label=r'$U_{\mathrm{eff}}(r)$'); p.axhline(0, c=K, lw=.6); r = np.array(S['r']); p.plot([r.min(), r.max()], [E, E], c=K, lw=1.4, marker='o', ms=4, label='$E$'); p.set(xlim=(0, 5), ylim=(-3, 3), xlabel='$r$', ylabel='energy'); p.legend(loc='upper right', ncol=2); p.text(.02, .955, '(a)', transform=p.transAxes, va='top')
t = np.linspace(0, 20, len(r)); q.plot(t, S['ball'], c=P, label=r'ball in $U_{\mathrm{eff}}$'); k = slice(0, None, 12); q.plot(t[k], r[k], 'o', c=B, ms=3.4, label='two bodies'); q.plot(np.linspace(0, S['t_trap'], len(S['trap'])), S['trap'], c=O, ls='--', label='wrong sign'); q.set(xlim=(0, 20), ylim=(0, 3.1), xlabel='time', ylabel='$r$'); q.legend(loc='upper center', ncol=3, columnspacing=.9, handlelength=1.4); q.text(.02, .955, '(b)', transform=q.transAxes, va='top'); save(f, 'valley')

# 4. shapes of the orbits; a changed law of gravity
S = D['shape']; f, (p, q) = plt.subplots(2, 1, figsize=(4.6, 8.0)); f.subplots_adjust(hspace=.22)
for l, c_, s in zip(S['L'], (K, B, G, P, O), ('-', '-', '-', '--', '-.')):
    X = np.array(l['p']); p.plot(*X, c=c_, ls=s, label='$e=%s$' % ('%.2f' % l['e']).rstrip('0').rstrip('.')); th = np.linspace(0, 2 * np.pi, 40, endpoint=False) if l['e'] < .99 else np.linspace(0, 2.0, 12); rr = (1 + l['e']) / (1 + l['e'] * np.cos(th)); p.plot(rr * np.cos(th), rr * np.sin(th), '.', c=c_, ms=4)
p.plot([0], [0], '+', c=K, ms=9); p.set(xlim=(-6, 2.4), ylim=(-4.3, 4.2), xlabel='$x$', ylabel='$y$'); p.set_aspect('equal'); p.legend(loc='lower center', ncol=3, columnspacing=1); p.text(.015, .965, '(a)', transform=p.transAxes, va='top')
q.plot(*S['same'], c=K, lw=1.8, label=r'$F\propto1/r^{2}$'); q.plot(*S['rose'], c=O, lw=1, label=r'$F\propto1/r^{2.1}$'); q.plot([0], [0], '+', c=K, ms=9); q.set(xlim=(-5.4, 3.4), ylim=(-5.2, 3.6), xlabel='$x$', ylabel='$y$'); q.set_aspect('equal'); q.legend(loc='upper right'); q.text(.015, .965, '(b)', transform=q.transAxes, va='top'); save(f, 'shape')

# 5. the eight planets: third law, and what is left of it
S = D['planets']; a, T = np.array(S['a']), np.array(S['t']); f, (p, q) = frame(2, 5.2); f.subplots_adjust(hspace=.08); x = np.array([.25, 50]); p.loglog(x, x ** 1.5, c=K, lw=1.1, label=r'$\tau^2=a^3$'); p.loglog(a, T, 'o', c=B, ms=5.5)
for n, i, j in zip(S['name'], a, T): p.annotate(n, (i, j), textcoords='offset points', xytext=(7, -9), fontsize=9)
p.set(ylabel=r'$\tau$ (years)', ylim=(.1, 500)); p.legend(loc='lower right'); y = (a ** 3 / T ** 2 - 1) * 1e3; q.axhline(0, c=K, lw=.9); q.semilogx(a, y, 'o', c=B, ms=5.5); q.set(xlim=(.25, 50), ylim=(-.6, 2.1), xlabel='$a$ (astronomical units)', ylabel=r'$(a^3/\tau^2-1)\times10^{3}$'); f.align_ylabels(); save(f, 'planets')

# 6. 51 Pegasi: search for the period, and the folded measurements
S = D['star']; f, (p, q) = plt.subplots(2, 1, figsize=(4.6, 6.0)); f.subplots_adjust(hspace=.3); w, h = np.array(S['search']); p.plot(1 / w, h, c=B, lw=.9); p.set(xlim=(1.5, 30), ylim=(0, 1.05), xlabel='period tried (days)', ylabel='part explained'); p.set_xscale('log'); p.set_xticks([2, 3, 4, 5, 7, 10, 20, 30]); p.set_xticklabels(['2', '3', '4', '5', '7', '10', '20', '30']); p.minorticks_off(); p.text(.02, .955, '(a)', transform=p.transAxes, va='top')
x = np.linspace(0, 1, 200); q.errorbar(S['phase'], S['v'], S['s'], fmt='o', c=B, ms=2.8, lw=.7, label='measurements'); q.plot(x, S['K'] * np.cos(2 * np.pi * x), c=O, lw=2, label='best circle orbit'); q.set(xlim=(0, 1), ylim=(-105, 128), xlabel='part of the period', ylabel='speed of the star (m/s)'); q.legend(loc='upper right', ncol=2, columnspacing=.9); q.text(.02, .955, '(b)', transform=q.transAxes, va='top'); save(f, 'star')
