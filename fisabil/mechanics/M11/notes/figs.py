"""figs.py: the data figures of the notes of Lecture 11, drawn from the file that the simulation writes.
   python figs.py OUTDIR          (reads scatter.json in OUTDIR)
Symbols are those of the notes: b, theta, d, v, k, l, N, E, R, sigma. Points are results of the program or measurements; a line from a formula is named in the caption."""
import json, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.ticker; import matplotlib.pyplot as plt
OUT = sys.argv[1]; D = json.load(open(f'{OUT}/scatter.json')); B, O, G, K, P = '#0b5fa5', '#c4470f', '#17845a', '#222222', '#7a4fb5'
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


# 1. one shot: angle against impact parameter, and the tip of the velocity
S = D['one']; f, p, q = two(7.6, (1, 1), .3); x = np.logspace(-1.3, 1.3, 300); p.semilogx(x, 2 * np.degrees(np.arctan(1 / (2 * x))), c=K, lw=1.2, label=r'$\tan(\theta/2)=d/2b$'); p.semilogx(S['b'], S['theta'], 'o', c=B, ms=6, label='program'); p.set(xlim=(.05, 20), ylim=(0, 185), xlabel='$b/d$', ylabel=r'$\theta$ (degrees)'); p.legend(loc='upper right'); tag(p, '(a)', .1)
u, w = np.array(S['hodo'][0]), np.array(S['hodo'][1]); r = .5 / .8; t = np.linspace(0, 2 * np.pi, 400); q.plot(1 + r * np.cos(t), r + r * np.sin(t), c=K, lw=1, label=r'circle, radius $k/\ell v$'); q.plot(u[::6], w[::6], 'o', c=B, label='tip of the velocity')
for a, b_ in ((u[0], w[0]), (u[-1], w[-1])): q.annotate('', (a, b_), (0, 0), arrowprops=dict(arrowstyle='-|>', color=O, lw=1.6))
q.plot([0], [0], '+', c=K, ms=10); q.set(xlabel='$v_x/v$', ylabel='$v_y/v$', xlim=(-.2, 1.8), ylim=(-.15, 1.75)); q.set_aspect('equal'); q.legend(loc='upper left', bbox_to_anchor=(.06, 1), handlelength=1.2); tag(q, '(b)'); save(f, 'one')

# 2. counting: 200 000 shots of the program, and the flashes of 1913
S = D['rain']; f, p, q = two(7.6, (1, 1), .3); x = np.linspace(9, 180, 400); p.semilogy(x, 1 / 16 / np.sin(np.radians(x / 2)) ** 4, c=K, lw=1.2, label='Rutherford formula'); p.errorbar(S['mid'], S['sig'], S['err'], fmt='o', c=B, ms=5, capsize=2, label=r'$2\times10^5$ shots'); p.set(xlim=(0, 180), ylim=(3e-2, 2e3), xlabel=r'$\theta$ (degrees)', ylabel=r'$(d\sigma/d\Omega)/d^2$'); p.legend(loc='upper right'); tag(p, '(a)', .1)
G = D['gm']; s2 = np.sin(np.radians(np.array(G['angle']) / 2)); y = np.logspace(-1, 0, 50); q.loglog(y, G['A'] / y ** 4, c=K, lw=1.2, label=r'$\sin^{-4}(\theta/2)$'); q.loglog(s2, G['N'], 's', c=O, ms=5.5, label='gold, 1913'); q.set(xlim=(.1, 1), ylim=(15, 4e5), xlabel=r'$\sin(\theta/2)$', ylabel='$N$ (flashes)'); q.set_xticks([.1, .2, .5, 1], ['0.1', '0.2', '0.5', '1']); q.xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter()); q.legend(loc='upper right'); tag(q, '(b)', .1); save(f, 'count')

# 3. a nucleus with an edge: count over the formula against the energy
S = D['size']; f, (p,) = frame(1, 3.5); p.axhline(1, c=K, lw=1, label='Rutherford formula'); p.plot(S['E'], S['ratio'], 'o-', c=B, ms=5.5, lw=1, label='nucleus with an edge'); p.set(xlim=(12, 46), ylim=(0, 1.6), xlabel='$E$ (MeV)', ylabel=r'count / formula at $60^\circ$'); p.legend(loc='upper right'); z = p.secondary_xaxis('top', functions=(lambda e: 82 * 1.43996 * 3 / np.maximum(e, 1e-6), lambda r: 82 * 1.43996 * 3 / np.maximum(r, 1e-6))); z.set_xticks([25, 20, 15, 12, 10, 8]); z.minorticks_off(); p.tick_params(top=False, which='both'); z.set_xlabel(r'$r_{\min}$ (fm)'); save(f, 'size')

# 4. the rainbow: angle against impact parameter, and the number of rays
S = D['bow']; f, p, q = two(7.2, (1, 1), .3); p.plot(S['b'], S['angle'], c=B, label='ray in water'); p.axhline(max(S['angle']), c=K, lw=.8, ls='--'); p.set(xlim=(0, 1), ylim=(0, 48), xlabel='$b/R$', ylabel='angle (degrees)'); p.legend(loc='lower center'); tag(p, '(a)')
for c, k, n in ((O, 'red', '1.331'), (P, 'violet', '1.343')): h_ = S[k]['h']; q.stairs(h_, np.arange(0, .5 * len(h_) + .1, .5), color=c, lw=1.4, label=k + ', $n=' + n + '$')
q.set(xlim=(30, 45), ylim=(0, 1.15), xlabel='angle (degrees)', ylabel='number of rays (largest = 1)'); q.legend(loc='upper left', bbox_to_anchor=(.07, 1)); tag(q, '(b)'); save(f, 'bow')
