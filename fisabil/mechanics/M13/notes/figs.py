"""figs.py: the data figures of the notes of Lecture 13, drawn from the file that the simulation writes.
   python figs.py OUTDIR          (reads resonance.json in OUTDIR)
Symbols are those of the notes: x, F0, k, omega, omega_0, Q, delta, tau, sigma, E, N_nu, v, v_c, theta. Points are results of the program or measurements; a line from a formula is named in the caption."""
import json, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
OUT = sys.argv[1]; D = json.load(open(f'{OUT}/resonance.json')); B, O, G, K, P = '#0b5fa5', '#c4470f', '#17845a', '#222222', '#7a4fb5'
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True,
                     'ytick.right': True, 'xtick.minor.visible': True, 'ytick.minor.visible': True, 'xtick.major.size': 5, 'ytick.major.size': 5, 'xtick.minor.size': 2.5, 'ytick.minor.size': 2.5, 'legend.frameon': False, 'legend.fontsize': 9.5,
                     'legend.handlelength': 1.8, 'lines.linewidth': 1.5, 'lines.markersize': 4.2, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})


def col(n, h, share=False, s=.28): f, a = plt.subplots(n, 1, figsize=(4.6, h), sharex=share, squeeze=False); f.subplots_adjust(hspace=s); return f, a[:, 0]
def tag(x, t, y=.955): x.text(.018, y, t, transform=x.transAxes, va='top', fontsize=11.5)
def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


# 1. the swing: pushed in step, out of step, without friction
S = D['swing']; f, a = col(3, 6.6, True, .1)
for x, n, c, l in zip(a, ('free', 'step', 'off'), (P, G, O), ('no friction, every 3 s', r'$Q=15$, every 3 s', r'$Q=15$, every 3.6 s')): y = np.array(S[n]); x.plot(np.arange(len(y)) * S['dt'], y, c=c, lw=1.1, label=l); m = 1.08 * max(np.abs(y).max(), 5.3 if n == 'step' else 2); x.set(xlim=(0, 45), ylim=(-m, 1.5 * m), ylabel=r'$x/x_1$'); x.legend(loc='upper right')
for s in (1, -1): a[1].axhline(s * S['top_law'], c=K, lw=.9, ls='--')
a[2].set_xlabel('$t$ (s)'); [tag(x, f'({n})') for x, n in zip(a, 'abc')]; save(f, 'swing')

# 2. size and delay
S = D['curve']; w = np.array(S['w']); u = np.linspace(.05, 2.5, 1500); f, (p, q) = col(2, 7.0, True, .1)
for Q, c in ((3, O), (10, B), (30, G)): p.semilogy(u, 1 / np.sqrt((1 - u * u) ** 2 + (u / Q) ** 2), c=c, lw=1.2, label=f'$Q={Q}$'); p.semilogy(w, S[str(Q)]['size'], 'o', c=c); q.plot(u, np.arctan2(u / Q, 1 - u * u) / np.pi, c=c, lw=1.2); q.plot(w, np.array(S[str(Q)]['delay']) / np.pi, 'o', c=c)
p.set(ylim=(.15, 60), ylabel=r'$Ak/F_0$'); p.legend(loc='upper right'); q.axvline(1, c=K, lw=.8, ls=':'); q.axhline(.5, c=K, lw=.8, ls=':'); q.set(xlim=(0, 2.5), ylim=(0, 1.08), xlabel=r'$\omega/\omega_0$', ylabel=r'$\delta/\pi$'); tag(p, '(a)'); tag(q, '(b)'); save(f, 'curve')

# 3. memory: the sum of kicks; the glass
S = D['kicks']; f, (p, q) = col(2, 7.0, False, .3); t = np.arange(len(S['x'])) * S['dt']; p.step(np.arange(160) * .5, S['f'], c=O, lw=.8, alpha=.7, where='post', label='force $F/k$'); p.plot(t, S['x'], c=B, label='direct motion'); p.plot(t[::4], np.array(S['sum'])[::4], 'o', c=K, ms=3, label='sum of kicks'); p.set(xlim=(0, 80), ylim=(-3.2, 5.2), xlabel=r'$\omega_0 t$', ylabel='$x$'); p.legend(loc='upper right', ncols=2); tag(p, '(a)')
S = D['glass']
for e, c, l in zip(S['env'], (G, B, O), ('0', '0.5 Hz', '5 Hz')): q.plot((np.arange(len(e)) + .5) * S['dt'], np.array(e) / 1e3, c=c, label='error ' + l)
q.axhline(3.9, c=K, lw=.9, ls='--'); q.axvline(S['memory'], c=K, lw=.8, ls=':'); q.text(S['memory'] + .08, 4.25, r'$\tau$'); q.set(xlim=(0, 6), ylim=(0, 5.6), xlabel='$t$ (s)', ylabel=r'envelope of $xk/F_0$ ($10^3$)'); q.legend(loc='upper right', ncols=3, columnspacing=1); tag(q, '(b)'); save(f, 'memory')

# 4. the Z boson
S = D['z']; P_ = np.array(S['pts']); f, (p,) = col(1, 4.1)
for n, c, l in (('2', O, '--'), ('3', G, '-'), ('4', P, '-.')): p.plot(S['E'], S['curves'][n], c=c, ls=l, label=rf'$N_\nu={n}$')
p.plot(S['E'], S['bare'], c=K, lw=.9, ls=':', label=r'$N_\nu=3$, no light lost'); p.errorbar(P_[:, 0], P_[:, 1], P_[:, 2], fmt='o', c=K, ms=4, label='OPAL'); p.set(xlim=(87.5, 95), ylim=(0, 46), xlabel='$E$ (GeV)', ylabel=r'$\sigma$ (nb)'); p.legend(loc='upper right', fontsize=9); save(f, 'zpeak')

# 5. the bridge: growth against the wind, and the twist at 19 m/s
S = D['bridge']; f, (p, q) = col(2, 7.0, False, .3); T = np.array(S['tunnel']); p.axhline(0, c=K, lw=.8); p.plot(S['v'], S['growth'], c=B, label='model (one scale factor)'); p.plot(T[:, 0], T[:, 1], 'o', c=K, label='wind tunnel, 1941'); p.axvline(S['vc_law'], c=O, lw=1.1, ls='--'); p.text(S['vc_law'] + .4, 2.3, '$v_c$', color=O); p.set(xlim=(0, 28), ylim=(-1.1, 3.4), xlabel='$v$ (m/s)', ylabel='growth (a.u.)'); p.legend(loc='lower right'); tag(p, '(a)')
y = np.array(S['a19'][:2400]); q.plot(np.arange(len(y)) * .1 / 60, y, c=O, lw=.7); q.set(xlim=(0, 4), ylim=(-50, 50), xlabel='$t$ (min)', ylabel=r'$\theta$ (degrees)'); tag(q, '(b)'); save(f, 'bridge')
