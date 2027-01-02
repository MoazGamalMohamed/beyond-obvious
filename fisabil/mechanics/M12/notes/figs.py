"""figs.py: the data figures of the notes of Lecture 12, drawn from the file that the simulation writes.
   python figs.py OUTDIR          (reads modes.json in OUTDIR)
Symbols are those of the notes: x1, x2, k, m, tau, omega, P, L, E. Points are results of the program or measurements; a line from a formula is named in the caption."""
import json, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.ticker; import matplotlib.pyplot as plt
OUT = sys.argv[1]; D = json.load(open(f'{OUT}/modes.json')); B, O, G, K, P = '#0b5fa5', '#c4470f', '#17845a', '#222222', '#7a4fb5'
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


CY = '#0f8aa8'

# 1. one of two equal pendulums is pushed: displacements and energies
S = D['pair']; t = np.arange(len(S['x1'])) * S['dt']; w1, w2 = 2 * np.pi / S['tau1_law'], 2 * np.pi / S['tau2_law']; f, a = plt.subplots(3, 1, figsize=(4.6, 7.4), sharex=True); f.subplots_adjust(hspace=.1)
for x, c, n, k in ((a[0], G, 'x1', '$x_1$'), (a[1], B, 'x2', '$x_2$')): x.plot(t, S[n], c=c, lw=1, label=k); x.set(ylim=(-1.45, 1.45), ylabel=k + '$/A$')
for x, e in ((a[0], np.cos), (a[1], np.sin)): q = np.abs(e((w2 - w1) / 2 * t)); x.plot(t, q, c=K, lw=1, ls='--', label='envelope'); x.plot(t, -q, c=K, lw=1, ls='--')
for x in a[:2]: x.legend(loc='upper right', ncols=2)
te = np.arange(len(S['e1'])) * .2; a[2].plot(te, S['e1'], c=G, label='first'); a[2].plot(te, S['e2'], c=B, label='second'); a[2].axvline(S['swap_law'], c=K, lw=.8, ls=':'); a[2].text(S['swap_law'] + .4, .5, r'$\tau_{12}$'); a[2].set(xlim=(0, 62), ylim=(0, 1.3), xlabel='$t$ (s)', ylabel='energy / total'); a[2].legend(loc='upper right', ncols=2)
for x, n in zip(a, 'abc'): tag(x, f'({n})', .95)
save(f, 'beats')

# 2. what the spring decides and what the equality decides
f, p, q = two(7.4, (1, 1), .3); T = np.array(D['tie']); x = np.logspace(-1.1, .5, 60); p.loglog(x, np.pi / (np.sqrt(9.81 + 2 * x) - np.sqrt(9.81)), c=K, lw=1.2, label=r'$\pi/(\omega_2-\omega_1)$'); p.loglog(T[:, 0], T[:, 1], 'o', c=B, ms=6, label='program'); p.set(xlim=(.08, 3), ylim=(3, 130), xlabel='$k$ (N/m)', ylabel=r'$\tau_{12}$ (s)'); p.set_xticks([.1, .3, 1, 3], ['0.1', '0.3', '1', '3']); p.set_yticks([5, 10, 50, 100], ['5', '10', '50', '100']); p.legend(loc='upper right'); tag(p, '(a)', .1)
p.xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter()); p.yaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
S = D['unequal']; u = np.linspace(-.12, .12, 400); dl = 9.81 - 9.81 / (1 + u); q.plot(100 * u, 4 * S['k'] ** 2 / (4 * S['k'] ** 2 + dl ** 2), c=K, lw=1.2, label=r'$(2k/m)^2/[(2k/m)^2+\Delta^2]$'); q.plot(100 * np.array(S['dl']), S['share'], 'o', c=O, ms=5, label='program'); q.set(xlim=(-12, 12), ylim=(0, 1.3), xlabel=r'$\ell_2-\ell_1$ (cm)', ylabel='largest share $E_2/E$'); q.legend(loc='upper right'); tag(q, '(b)'); save(f, 'rule')

# 3. three beads pushed at random: three frequencies only
S = D['beads']; f, a = plt.subplots(3, 1, figsize=(4.6, 5.6), sharex=True); f.subplots_adjust(hspace=.1); h4 = .2
for i, (x, R) in enumerate(zip(a, S['runs'])):
    for j, c in enumerate((B, O, G)): x.plot(np.arange(len(R['x'])) * h4, np.array(R['x'])[:, j] + 0, c=c, lw=1, label=f'$x_{j+1}$')
    m = np.abs(R['x']).max(); x.set(xlim=(0, 60), ylim=(-1.15 * m, 1.6 * m), ylabel='$x$ (a.u.)'); tag(x, '(' + 'abc'[i] + ')', .95); x.text(.98, .95, r'$\omega/\omega_0=$ ' + ', '.join('%.2f' % v for v in R['peaks']), transform=x.transAxes, ha='right', va='top', fontsize=9.5)
a[0].legend(loc='upper center', ncols=3, handlelength=1, columnspacing=.8, bbox_to_anchor=(.33, 1.03)); a[2].set_xlabel(r'$t\sqrt{k/m}$'); save(f, 'beads')

# 4. KamLAND
S = D['nu']; P = np.array(S['pts']); f, (p,) = frame(1, 3.9); p.errorbar(P[:, 0], P[:, 1], P[:, 2], fmt='o', c=K, ms=5, capsize=2, label='KamLAND'); p.plot(S['x'], S['curve'], c=B, label='two modes, 20 stations'); p.plot(S['x'], S['one'], c=G, lw=1, ls='--', label='two modes, 180 km only'); p.axhline(1, c=O, lw=1.1, ls=':', label='no oscillation'); p.axhline(S['flat'], c=O, lw=1.1, ls='-.', label='the same loss at all energies'); p.set(xlim=(20, 100), ylim=(0, 1.9), xlabel='$L/E$ (km/MeV), $L=180$ km', ylabel='counted / expected'); p.legend(loc='upper right', fontsize=8.8); save(f, 'kamland')
