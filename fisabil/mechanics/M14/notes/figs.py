"""figs.py: the data figures of the notes of Lecture 14, drawn from the file that the simulation writes.
   python figs.py OUTDIR          (reads upside.json in OUTDIR)
Symbols are those of the notes: phi, theta, xi, a, l, s, omega, omega_0, U_eff, V, f_z, f_r. Points are results of the program or measurements; a line from a formula is named in the caption."""
import json, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
OUT = sys.argv[1]; D = json.load(open(f'{OUT}/upside.json')); B, O, G, K, P = '#0b5fa5', '#c4470f', '#17845a', '#222222', '#7a4fb5'
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True,
                     'ytick.right': True, 'xtick.minor.visible': True, 'ytick.minor.visible': True, 'xtick.major.size': 5, 'ytick.major.size': 5, 'xtick.minor.size': 2.5, 'ytick.minor.size': 2.5, 'legend.frameon': False, 'legend.fontsize': 9.5,
                     'legend.handlelength': 1.8, 'lines.linewidth': 1.5, 'lines.markersize': 4.2, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})


def col(n, h, share=False, s=.28): f, a = plt.subplots(n, 1, figsize=(4.6, h), sharex=share, squeeze=False); f.subplots_adjust(hspace=s); return f, a[:, 0]
def tag(x, t, y=.955): x.text(.018, y, t, transform=x.transAxes, va='top', fontsize=11.5)
def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


deg = 180 / np.pi; g, l, a = 9.81, .2, .01
# 1. the child on the swing; the hanging pendulum whose nail shakes near twice its tone
S = D['child']; f, (p, q) = col(2, 7.0, False, .3); p.plot(np.arange(len(S['th'])) * S['dt'], np.array(S['th']) * deg, c=B); n = np.arange(len(S['A'])); e = .1 * S['law'] ** n * deg
for s in (1, -1): p.plot(S['t'], s * e, '--', c=O, lw=1)
p.set(xlim=(0, 20), ylim=(-50, 50), xlabel='$t$ (s)', ylabel='angle (degrees)'); S = D['twice']; q.axvspan(2 * (1 - a / l), 2 * (1 + a / l), color=G, alpha=.15, lw=0); q.semilogy(S['q'], np.array(S['A']) * deg, 'o-', c=B, lw=.9); q.set(xlim=(1.5, 2.5), ylim=(.05, 500), xlabel=r'$\omega/\omega_0$', ylabel='largest angle (degrees)'); tag(p, '(a)'); tag(q, '(b)'); save(f, 'pump')

# 2. lean and jitter; the average twist at every angle
S = D['zoom']; t = np.array(S['t']); y = np.array(S['th']) * deg; h = int(round(.02 / t[1])); m = np.convolve(y, np.r_[.5, np.ones(h - 1), .5] / h, 'valid'); f, (p, q) = col(2, 7.0, False, .3); p.plot(t, y, c=B, lw=1.1, label=r'$\varphi$'); p.plot(t[h // 2:h // 2 + len(m)], m, c=O, label=r'$\theta$'); p.set(xlim=(0, .8), ylim=(-34, 42), xlabel='$t$ (s)', ylabel='angle (degrees)'); p.legend(loc='upper right', ncols=2)
S = D['force']; u = np.linspace(0, np.pi, 300); w = 100 * np.pi; q.axhline(0, c=K, lw=.8); q.plot(u * deg, g / l * np.sin(u) - (a * w / l) ** 2 / 2 * np.sin(u) * np.cos(u), c=P); q.plot(S['phi'], S['N'], 'o', c=K); q.set(xlim=(0, 180), ylim=(-40, 110), xlabel=r'$\theta$ (degrees)', ylabel=r'mean $\ddot\theta$ (s$^{-2}$)'); tag(p, '(a)'); tag(q, '(b)'); save(f, 'average')

# 3. the effective potential; slow tone and widest start
f, (p, q, z) = col(3, 9.6, False, .32); u = np.linspace(-np.pi, np.pi, 500)
for k, c, ls in ((0, K, ':'), (1, O, '--'), (2.5, G, '-.'), (5, P, '-')): p.plot(u * deg, np.cos(u) + k / 2 * np.sin(u) ** 2, c=c, ls=ls, label=f'{k:g}')
p.set(xlim=(-180, 180), ylim=(-1.2, 4.3), xlabel=r'$\theta$ (degrees)', ylabel=r'$U_{\rm eff}/mgl$', xticks=(-180, -90, 0, 90, 180)); p.legend(title=r'$a^2\omega^2/2gl$', loc='upper right', ncols=2, title_fontsize=9.5)
S = D['stand']; x = np.linspace(31.6, 105, 400); k = (a * 2 * np.pi * x) ** 2 / (2 * g * l); q.plot(x, np.sqrt(g / l * (k - 1)) / 2 / np.pi, c=P); q.plot(S['f'], S['slow'], 'o', c=K); q.set(xlim=(30, 105), ylim=(0, 4), xlabel=r'$\omega/2\pi$ (Hz)', ylabel=r'$\Omega/2\pi$ (Hz)'); z.plot(x, np.arccos(1 / k) * deg, c=P); z.plot(S['f'], S['wide'], 'o', c=K); z.set(xlim=(30, 105), ylim=(0, 95), xlabel=r'$\omega/2\pi$ (Hz)', ylabel=r'$\theta_{\max}$ (degrees)'); [tag(x_, f'({n})') for x_, n in zip((p, q, z), 'abc')]; save(f, 'potential')

# 4. the map with the measurements of 1997
S = D['map']; d = np.array(S['data'], float); x = np.linspace(.05, .7, 300); f, (p,) = col(1, 4.1); p.plot(x, 2 ** .5 / x, c=O, ls='--', label=r'$a\omega/l\omega_0=\sqrt{2}$'); p.plot(S['lo'], S['W'], c=G, label='full equation, lower'); p.plot(S['up'], S['W'], c=P, label='full equation, upper'); p.errorbar(d[:, 0], d[:, 1], xerr=d[:, 2], yerr=d[:, 3], fmt='o', c=K, ms=3.6, lw=.8, label='Shew (1997)'); p.text(.33, 9.2, 'stands', fontsize=11); p.text(.03, 2.4, 'falls', fontsize=11); p.set(xlim=(0, .7), ylim=(1, 16), xlabel='$a/l$', ylabel=r'$\omega/\omega_0$'); p.legend(loc='upper right', fontsize=9); save(f, 'map')

# 5. the ion
S = D['ion']; d = np.array(S['data'], float); f, (p, q) = col(2, 7.0, False, .3); y = np.array(S['jit'][:900]); p.plot(np.arange(len(y)) * S['jdt'], y, c=B, lw=.9); p.set(xlim=(0, 11), ylim=(-1.35, 1.35), xlabel=r'$t$ ($\mu$s)', ylabel=r'$z-z_0$ ($\mu$m)')
for n, c, j, lb in (('axial', P, 1, '$f_z$'), ('radial', G, 2, '$f_r$')): q.plot(S['V'], S[n], c=c, label=lb + ', calculation'); q.plot(d[:, 0], d[:, j], 'o' if j == 1 else 's', c=c, ms=4, label=lb + ', measured')
q.set(xlim=(80, 520), ylim=(0, 900), xlabel='$V$ (V)', ylabel='frequency (kHz)'); q.legend(loc='upper left', ncols=2, bbox_to_anchor=(.06, 1)); tag(p, '(a)'); tag(q, '(b)'); save(f, 'ion')
