"""figs.py: the data figures of the notes of Lecture 8, drawn from the files that the simulation writes.
   python figs.py OUTDIR          (reads magnet.json in OUTDIR)
Symbols are those of the notes: p_x, m v, e A, A_phi, Phi, Phi_0, P, r. No curve is fitted to the theory; the only line from a formula is the limit in figure earth (b)."""
import json, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
OUT = sys.argv[1]; D = json.load(open(f'{OUT}/magnet.json')); B, O, G, K, P = '#0b5fa5', '#c4470f', '#17845a', '#222222', '#7a4fb5'
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True,
                     'ytick.right': True, 'xtick.minor.visible': True, 'ytick.minor.visible': True, 'xtick.major.size': 5, 'ytick.major.size': 5, 'xtick.minor.size': 2.5, 'ytick.minor.size': 2.5, 'legend.frameon': False, 'legend.fontsize': 9.5,
                     'legend.handlelength': 1.8, 'lines.linewidth': 1.5, 'lines.markersize': 4.2, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})


def frame(n, height, share=True, side='left', **k):
    f, a = plt.subplots(n, 1, figsize=(4.6, height), sharex=share, squeeze=False, **k); a = a[:, 0]
    for i, x in enumerate(a if n > 1 else []): x.text(.975 if side[i:i + 1] == 'r' else .018, .955, f'({"abc"[i]})', transform=x.transAxes, va='top', ha='right' if side[i:i + 1] == 'r' else 'left', fontsize=11.5)
    return f, a


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


Y = '#b8860b'

# 1. the two parts of p_x and their sum; the same sum with three vector potentials
S = D['circle']; t = np.linspace(0, 2, 401); mv = np.array(S['mv'][0]); px = np.array(S['p_flat'][0]); f, (p, q) = frame(2, 5.6); f.subplots_adjust(hspace=.08)
p.plot(t, mv, c=B, label=r'$m\dot x$'); p.plot(t, px - mv, c=O, ls='--', label=r'$eA_x$'); p.plot(t, px, c=K, lw=2.4, label=r'$p_x$'); p.set(ylim=(-1.6, 3.9), ylabel='momentum'); p.legend(loc='upper center', ncol=3)
for k, c, s, n in (('flat', K, '-', r'$\vec A=(-By,0)$'), ('up', B, '--', r'$\vec A=(0,Bx)$'), ('round', O, '-.', r'$\vec A=\frac{B}{2}(-y,x)$')): q.plot(t, S['p_' + k][0], c=c, ls=s, lw=1.9, label=n)
q.set(xlim=(0, 2), ylim=(-1.6, 4.6), xlabel='time (turns)', ylabel='$p_x$'); q.legend(loc='upper center', ncol=2, columnspacing=1); f.align_ylabels(); save(f, 'circle')

# 2. drift
S = D['drift']; f, (p,) = frame(1, 3.0); p.plot(*S['rest'], c=B, label='from rest'); p.plot(*S['go'], c=O, ls='--', label='from a speed'); p.plot([0], [0], 'o', c=K, ms=5); p.set(xlabel='$x$', ylabel='$y$', xlim=(-21, 2), ylim=(-2, 4.2)); p.legend(loc='upper center', ncol=2); save(f, 'drift')

# 3. coil and disk
S = D['disk']; f, (p, q) = frame(2, 6.2, share=False, side='lr'); f.subplots_adjust(hspace=.3); p.plot(np.array(S['r']) * 100, S['A'], c=B, label=r'$A_\varphi$ from the current'); p.plot(np.array(S['r']) * 100, S['kick'], 'o', c=O, ms=6, mfc='none', mew=1.5, label=r"$mv_\varphi/e$ from Faraday's law"); p.set(xlabel='$r$ (cm)', ylabel=r'$10^{-6}$ T m', xlim=(3, 27), ylim=(0, 150)); p.legend(loc='upper right')
q.plot(*S['fast'], c=O, label='current off in 10 ms'); q.plot(*S['slow'], c=B, ls='--', label='current off in 80 ms'); q.axhline(S['A'][2], c=K, lw=.9, ls=':'); q.text(118, S['A'][2] + 3, r'$A_\varphi$', ha='right', fontsize=10); q.set(xlabel='$t$ (ms)', ylabel=r'$mv_\varphi/e$ ($10^{-6}$ T m)', xlim=(0, 120), ylim=(0, 100)); q.legend(loc='lower right'); f.align_ylabels(); save(f, 'kick')

# 4. the wave on the screen
S = D['wave']; y = (np.arange(S['ny']) - S['ny'] / 2 + .5) / 11; f, (p,) = frame(1, 3.6); p.plot(y, S['s0'], c=B, label=r'$\Phi=0$'); p.plot(y, S['s5'], c=O, label=r'$\Phi=\Phi_0/2$'); p.plot(y[::4], S['s1'][::4], 'o', c=K, mfc='none', ms=3.5, label=r'$\Phi=\Phi_0$'); p.set(xlim=(-15, 15), ylim=(0, 1.35), xlabel=r'place on the screen $y/\lambda$', ylabel='intensity (largest = 1)'); p.legend(loc='upper center', ncol=3, columnspacing=1.1); save(f, 'wave')

# 5. the Earth
S = D['earth']; Q = S['pphi']; f, (p, q) = frame(2, 6.6, share=False, side='lr'); f.subplots_adjust(hspace=.3); t = np.array(Q['t']); a, b = -np.array(Q['one']), -np.array(Q['two'])       
# (phi is counted along the arrow A, as in the notes)
p.plot(t, a, c=B, label=r'$q\,r\cos\lambda$'); p.plot(t, b, c=O, ls='--', label=r'$C^2\cos^2\lambda/r$'); p.plot(t, a + b, c=K, lw=2.2, label='sum'); p.set(xlabel='way along the track (radii of the Earth)', ylabel=r'$p_\varphi/P$ (radii of the Earth)', xlim=(0, t[-1])); lo, hi = min(a.min(), b.min()), max(a.max(), b.max()); p.set_ylim(lo - .5, hi + .38 * (hi - lo)); p.legend(loc='upper right', ncol=3, columnspacing=1)
la = np.array(S['lat']); rg = np.array(S['rig']); Z = np.array([[c == '1' for c in r] for r in S['open']]); X, Y_ = np.meshgrid(la, rg, indexing='ij'); q.plot(X[Z], Y_[Z], 'o', c=O, ms=2.8, label='arrived'); q.plot(X[~Z], Y_[~Z], '.', c='#9a9a9a', ms=1.8, label='did not arrive'); l = np.linspace(0, 70, 200); q.plot(l, S['G0'] / 4 * np.cos(np.radians(l)) ** 4, c=K, lw=1.6, label='limit from $p_\\varphi$'); q.set_yscale('log'); q.set(xlabel=r'magnetic latitude $\lambda$ (degrees)', ylabel='$Pc/e$ (GV)', xlim=(-1, 70), ylim=(.18, 130)); q.legend(loc='upper right', ncol=3, columnspacing=.8, handletextpad=.4); q.texts[0].set_position((.018, .07)); q.texts[0].set_ha('left'); q.texts[0].set_va('bottom'); save(f, 'earth')
