"""figs.py: the data figures of the notes of Lecture 15, drawn from the file that the simulation writes.
   python figs.py OUTDIR          (reads chain.json in OUTDIR)
Symbols are those of the notes: u_n, phi, omega, omega_0, c, v_g, v_p, N, m_1, m_2. Points are results of the program or measurements; a line from a formula is named in the caption."""
import json, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
OUT = sys.argv[1]; D = json.load(open(f'{OUT}/chain.json')); B, O, G, K, P = '#0b5fa5', '#c4470f', '#17845a', '#222222', '#7a4fb5'; pi = np.pi
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True,
                     'ytick.right': True, 'xtick.minor.visible': True, 'ytick.minor.visible': True, 'xtick.major.size': 5, 'ytick.major.size': 5, 'xtick.minor.size': 2.5, 'ytick.minor.size': 2.5, 'legend.frameon': False,
                     'legend.handlelength': 1.8, 'lines.linewidth': 1.5, 'lines.markersize': 4.2, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})


def col(n, h, share=False, s=.3): f, a = plt.subplots(n, 1, figsize=(4.6, h), sharex=share, squeeze=False); f.subplots_adjust(hspace=s); return f, a[:, 0]
def tag(x, t, y=.955, X=.018): x.text(X, y, t, transform=x.transAxes, va='top', fontsize=11.5)
def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)
def turn(x): x.set(xlim=(0, pi), xticks=(0, pi / 2, pi), xticklabels=('$0$', r'$\pi/2$', r'$\pi$')); x.set_xlabel(r'$\varphi$', labelpad=1)


# 1. the dispersion relation below the ceiling, the loss above it
S = D['tones']; s, q, a = (np.array(S[k]) for k in ('s', 'q', 'loss')); b = s < 1; f, (p, z) = col(2, 7.0); x = np.linspace(0, pi, 300)
p.plot(x, 2 * np.sin(x / 2), c=O); p.plot(x, x, ':', c=K, lw=1); p.plot(q[b] * pi, 2 * s[b], 'o', c=K); p.axhline(2, c=P, ls='--', lw=1); turn(p); p.set(ylim=(0, 2.4), ylabel=r'$\omega/\omega_0$'); tag(p, '(a)')
y = np.linspace(1, 1.6, 300); z.plot(2 * y, np.exp(-2 * np.arccosh(y)), c=O); z.plot(2 * s[~b], a[~b], 'o', c=K); z.set(xlim=(2, 3.1), ylim=(0, 1), xlabel=r'$\omega/\omega_0$', ylabel=r'$|u_{n+1}/u_n|$'); tag(z, '(b)', X=.93); save(f, 'dispersion')

# 2. two speeds, one blow
S = D['packet']['list']; f, (p, z) = col(2, 7.0); x = np.linspace(1e-3, pi, 300); p.plot(x, np.cos(x / 2), c=O, label='$v_g$'); p.plot(x, 2 * np.sin(x / 2) / x, '--', c=P, label='$v_p$'); p.plot([v['s'] * pi for v in S], [v['vg'] for v in S], 'o', c=K); p.plot([v['s'] * pi for v in S], [v['vph'] for v in S], 's', c=K, mfc='w')
turn(p); p.set(ylim=(-.05, 1.1), ylabel='speed$/c$'); p.legend(loc='lower left', bbox_to_anchor=(.02, .08)); tag(p, '(a)', X=.93)
S = D['blow']; V = np.array(S['v']); i = int(round(5 / S['dt'])); z.axvline(100, c=O, ls='--', lw=1); z.plot(np.arange(V.shape[1]), V[i], 'o-', c=B, ms=2.2, lw=.8); z.axhline(0, c=K, lw=.6); z.set(xlim=(0, 129), ylim=(-.16, .2), xlabel='$n$', ylabel=r'$\dot u_n/\dot u_0(0)$'); tag(z, '(b)'); save(f, 'speeds')

# 3. from balls to a rope
S = D['string']; f, (p, z) = col(2, 7.0); x = np.linspace(0, 1, 800); p.plot(x, np.exp(-((x - .7) / .05) ** 2), c=O, lw=2.4, label='$u(x,t)$')
for k, c, m in ((0, P, '^'), (2, B, 'o')): p.plot(np.arange(S['N'][k] + 1) / S['N'][k], S['snap'][k], m + '-', c=c, ms=3.4, lw=.8, label='$N=%d$' % S['N'][k])
p.set(xlim=(0, 1), ylim=(-.45, 1.1), xlabel=r'$x/\ell$', ylabel='$u$'); p.legend(loc='upper left', bbox_to_anchor=(.07, 1)); tag(p, '(a)')
n = np.array(S['N'], float); z.loglog(n, S['err'], 'o', c=K); z.loglog(n[2:], S['err'][-1] * (n[-1] / n[2:]) ** 2, '--', c=O, lw=1); z.set(xlim=(8, 420), ylim=(2e-3, 2), xlabel='$N$', ylabel='largest difference'); tag(z, '(b)', X=.93); save(f, 'rope')

# 4. argon
S = D['argon']; f, ax = col(2, 7.0); s = np.array(S['s']) * pi
for x, d, t in ((ax[0], '100', '(a)'), (ax[1], '111', '(b)')):
    for l, c, m, nm in (('L', B, 'o', 'along'), ('T', G, 's', 'across')): v = S[d + l]; w = np.array(v['data']); x.plot(s, v['calc'], c=c, label=nm); x.plot(w[:, 0] * pi, w[:, 1], m, c=c, ms=4); x.plot(s, S['top'][d + l] * np.sin(s / 2), ':', c=K, lw=1)
    turn(x); x.set(ylim=(0, 2.4), ylabel=r'$\omega/2\pi$ ($10^{12}$ s$^{-1}$)'); x.legend(loc='upper left', bbox_to_anchor=(.07, 1), ncols=2); tag(x, t)
save(f, 'argon')

# 5. the gap
S = D['gap']; e = S['edges']; f, (p, z) = col(2, 7.0); x = np.array(S['q']) * pi; p.axhspan(e[0], e[1], color=O, alpha=.14, lw=0); p.plot(x, S['low'], c=P); p.plot(x, S['up'], c=B); p.set(xlim=(0, pi), xticks=(0, pi / 2, pi), xticklabels=('$0$', r'$\pi/2$', r'$\pi$'), ylim=(0, 6.5), ylabel=r'$\omega/2\pi$ (s$^{-1}$)'); p.set_xlabel(r'$\Phi$', labelpad=1); tag(p, '(a)')
w = 2 * pi * np.linspace(.3, 9, 1200); k, a, b = 40., S['m1'], S['m2']; c = (2 * k - a * w * w) * (2 * k - b * w * w) / (2 * k * k) - 1; z.axvspan(e[0], e[1], color=O, alpha=.14, lw=0); z.plot(w / 2 / pi, np.where(np.abs(c) > 1, np.exp(-np.arccosh(np.maximum(1, np.abs(c)))), 1), c=O); g = np.array(S['f']); r = np.array(S['pair']); u = (g > e[0] + .12) & (g < e[1] - .12) | (g > e[2] + .2)
z.plot(g[u], r[u], 'o', c=K); z.set(xlim=(0, 9), ylim=(0, 1.1), xlabel=r'$\omega/2\pi$ (s$^{-1}$)', ylabel=r'$|u_{j+1}/u_j|$'); tag(z, '(b)', .17); save(f, 'gap')
