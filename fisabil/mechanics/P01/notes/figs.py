"""figs.py: the five data figures of the written solutions of problem session 1, drawn from the file that sim/park.py writes.
   python figs.py OUTDIR          (reads park.json in OUTDIR)
Symbols are those of the notes: t, y, a, S, x, h, alpha, tau, epsilon, theta, r_1, r_2. Lines are formulas, points are simulations."""
import json, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
OUT = sys.argv[1]; D = json.load(open(f'{OUT}/park.json')); B, O, G, K, P = '#0b5fa5', '#c4470f', '#17845a', '#222222', '#7a4fb5'; g = 10.
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True,
                     'ytick.right': True, 'xtick.minor.visible': True, 'ytick.minor.visible': True, 'xtick.major.size': 5, 'ytick.major.size': 5, 'xtick.minor.size': 2.5, 'ytick.minor.size': 2.5, 'legend.frameon': False, 'legend.fontsize': 9.5,
                     'legend.handlelength': 1.8, 'lines.linewidth': 1.5, 'lines.markersize': 4.2, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})


def frame(n, height, share=False, side='lll', **k):
    f, a = plt.subplots(n, 1, figsize=(4.6, height), sharex=share, squeeze=False, **k); a = a[:, 0]
    for i, x in enumerate(a if n > 1 else []): x.text(.975 if side[i] == 'r' else .02, .955, f'({"abc"[i]})', transform=x.transAxes, va='top', ha='right' if side[i] == 'r' else 'left', fontsize=11.5)
    return f, a


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


# 1. the trampoline: the action as a function of a, and the three paths
m, tau = 40., 1.; T = D['tramp']; f, (p, q) = frame(2, 6.0, side='ll'); f.subplots_adjust(hspace=.3); a = np.linspace(0, 10, 300); p.plot(a, m * tau ** 3 / 6 * (a * a - g * a), c=B, label=r'$S=m\tau^3(a^2-ga)/6$'); p.plot(T['a'], T['S'], 'o', c=K, label='sum over small steps')
p.plot([g / 2], [-m * g ** 2 / 24], 's', c=O, ms=6, label='$a=g/2$'); p.set(xlim=(0, 10), ylim=(-190, 60), xlabel='$a$ (m/s$^2$)', ylabel='$S$ (J s)'); p.legend(loc='upper center')
t = np.linspace(0, 1, 300); q.plot(t, g / 2 * t * (1 - t), c=B, label='$y=at(\\tau-t)$, $a=g/2$'); q.plot(t, T['sine'][0] * np.sin(np.pi * t), c=O, ls='--', label=r'$y=b\,\sin(\pi t/\tau)$, best $b$'); q.plot(T['t'][::2], T['y'][::2], 'o', c=K, label='39 free heights, smallest $S$'); q.set(xlim=(0, 1), ylim=(0, 2.1), xlabel='$t$ (s)', ylabel='$y$ (m)'); q.legend(loc='upper right'); save(f, 'tramp')

# 2. the slide: the force in weights, from Newton's law, against the formula 2 cos(slope angle from the vertical ...) = 2 sin(phi/2)
S = D['slide']; t = np.array(S['t']); phi = t * np.sqrt(g / 2.); f, (p,) = frame(1, 3.3); u = np.linspace(0, S['T'], 300); p.plot(u, 2 * np.sin(u * np.sqrt(g / 2.) / 2), c=B, label=r'$N/mg=2\,\sin(\varphi/2)$'); p.plot(t[::14], S['N'][::14], 'o', c=K, label="Newton's law"); p.set(xlim=(0, S['T']), ylim=(0, 2.4), xlabel='$t$ (s)', ylabel='$N/mg$'); p.legend(loc='upper left')
save(f, 'slide'); assert np.abs(2 * np.sin(phi / 2) - S['N']).max() < .02

# 3. the road: the ray from the sky to the eye
R = D['road']; x, h = np.array(R['x']), np.array(R['h']); f, (p,) = frame(1, 3.3); p.plot(x, h, c=O, label='ray equation'); i = h.argmin(); u = np.array([0, 1.6 / R['al']]); p.plot(u, 1.6 - R['al'] * u, c=B, ls='--', label=r'straight line, $\alpha=7\times10^{-3}$'); p.plot([0], [1.6], 'o', c=K, ms=6); p.text(9, 1.62, 'eye', fontsize=10.5)
p.set(xlim=(-8, x[-1]), ylim=(0, 2.3), xlabel='$x$ (m)', ylabel='$h$ (m)'); p.legend(loc='upper center', ncol=2, columnspacing=1.1); save(f, 'road')

# 4. smallest or not
L = D['least']; e = np.array(L['eps']); l = 2.5; f, (p,) = frame(1, 3.5); u = np.linspace(-.1, .1, 200)
for T_, c, mk, k in ((1., G, 'o', 't1'), (3., O, 's', 't3')): p.plot(u, .25 * u * u * l * l * T_ * ((np.pi / T_) ** 2 - g / l), c=c, label=r'$\tau=%g$ s' % T_); p.plot(e, L[k], mk, c=c)
p.axhline(0, c='#aaaaaa', lw=.7); p.set(xlim=(-.105, .105), ylim=(-.17, .17), xlabel=r'$\varepsilon$ (rad)', ylabel=r'$\Delta S/m$ (m$^2$/s)'); p.legend(loc='upper left', bbox_to_anchor=(.33, 1.)); save(f, 'least')

# 5. the swing
W = D['swing']; A = np.array(W['A']); n = np.arange(len(A)); k = (2.5 / 2.25) ** 3; th = np.array(W['path']); tt = np.arange(len(th)) * W['dt']; f, (p, q) = frame(2, 6.0, side='ll'); f.subplots_adjust(hspace=.3)
p.plot(tt, np.degrees(th[:, 0]), c=B); p.set(xlim=(0, tt[-1]), ylim=(-85, 85), xlabel='$t$ (s)', ylabel=r'$\theta$ (deg)')
u = np.linspace(0, 12, 200); q.semilogy(u, k ** u * (1 - np.cos(np.radians(10))), c=O, label=r'$(r_1/r_2)^{3n}\,(1-\cos\theta_0)$'); q.semilogy(n, 1 - np.cos(np.radians(A)), 'o', c=K, label="Newton's law"); q.set(xlim=(0, 12.3), ylim=(1e-2, 2), xlabel='number of half periods $n$', ylabel=r'$1-\cos\theta_n$'); q.legend(loc='lower right'); save(f, 'swing'); print('five figures written')
