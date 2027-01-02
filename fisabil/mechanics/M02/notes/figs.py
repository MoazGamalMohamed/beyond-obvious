"""figs.py: the data figures of the notes of Lecture 2, drawn from the files that the three simulations write.
   python figs.py OUTDIR          (reads slide.json, light.json and lowest.json in OUTDIR)
Symbols are those of the notes: x, y (depth), t, tau, s, theta, r, alpha_1, alpha_2, eps, eta, S. Lines are formulas, points are simulations."""
import json, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
OUT = sys.argv[1]; SL, LI, LO = (json.load(open(f'{OUT}/{k}.json')) for k in ('slide', 'light', 'lowest')); B, O, G, K, P = '#0b5fa5', '#c4470f', '#17845a', '#222222', '#7a4fb5'
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True,
                     'ytick.right': True, 'xtick.minor.visible': True, 'ytick.minor.visible': True, 'xtick.major.size': 5, 'ytick.major.size': 5, 'xtick.minor.size': 2.5, 'ytick.minor.size': 2.5, 'legend.frameon': False, 'legend.fontsize': 9.5,
                     'legend.handlelength': 1.8, 'lines.linewidth': 1.5, 'lines.markersize': 4.6, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
g, r, th1, A1, B1 = SL['g'], SL['r'], SL['theta1'], SL['A'], SL['B']; th = np.linspace(0, th1, 400); cx, cy = r * (th - np.sin(th)), r * (1 - np.cos(th))


def frame(n, height, share=True, side='left', **k):
    f, a = plt.subplots(n, 1, figsize=(4.6, height), sharex=share, squeeze=False, **k); a = a[:, 0]
    for i, x in enumerate(a if n > 1 else []): x.text(.975 if side[i:i + 1] == 'r' else .018, .955, f'({"abc"[i]})', transform=x.transAxes, va='top', ha='right' if side[i:i + 1] == 'r' else 'left', fontsize=11.5)
    return f, a


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


# 1. the race: shapes of the ramps, and the distance still to go in the direction x
R = SL['ramps']; dt = SL['dt']; f, (a, b) = frame(2, 6.0, share=False, side='rl', gridspec_kw={'height_ratios': [1.15, 1]}); f.subplots_adjust(hspace=.27)
for k, c, ls, lab in (('line', O, '--', 'straight'), ('circle', P, '-.', 'arc of a circle'), ('cycloid', B, '-', 'cycloid')):
    q = np.array(R[k]['shape']); a.plot(q[:, 0], q[:, 1], c=c, ls=ls, label=lab); p = np.array(R[k]['pos']); t = np.arange(len(p)) * dt; b.plot(np.r_[t, R[k]['T']], np.r_[p[:, 0], A1], c=c, ls=ls, label=r'%s, $\tau=%.2f$ s' % (lab, R[k]['T'])); b.plot(R[k]['T'], A1, 'o', c=c, clip_on=False, zorder=5)
a.plot([0, A1], [0, B1], 'o', c=K); a.set(xlim=(-.03, 1.55), ylim=(1.3, -.05), xlabel='$x$ (m)', ylabel='depth $y$ (m)'); a.legend(loc='upper right', bbox_to_anchor=(1, .9)); b.set(xlim=(0, .85), ylim=(0, 1.62), xlabel='$t$ (s)', ylabel='$x$ (m)'); b.legend(loc='upper left', bbox_to_anchor=(0, .9)); save(f, 'race')

# 2. the search of the computer
S = {q['n']: q for q in SL['steps']}; x = np.array(SL['x']); ks = sorted(S); f, (a, b) = frame(2, 6.0, share=False, side='rr', gridspec_kw={'height_ratios': [1.25, 1]}); f.subplots_adjust(hspace=.27)
for k, c, mk in ((0, '#9a9a9a', '.'), (5, O, 's'), (20, G, '^'), (ks[-1], B, 'o')): a.plot(x, S[k]['y'], mk + '-', c=c, lw=.8 if k < ks[-1] else 0, ms=3.8, label='start' if k == 0 else f'step {k}')
a.plot(cx, cy, c=K, lw=1.2, label='cycloid'); a.set(xlim=(-.03, 1.55), ylim=(1.12, -.05), xlabel='$x$ (m)', ylabel='depth $y$ (m)'); a.legend(loc='upper right', bbox_to_anchor=(1, .9)); H = np.array(SL['hist']); b.semilogy(H, c=B, label='search'); b.axhline(th1 * np.sqrt(r / g), c=G, ls='--', lw=1.3, label=r'$\theta_1\sqrt{r/g}$')
b.set(xlim=(0, len(H) - 1), ylim=(.6, 3), xlabel='step', ylabel=r'$\tau$ (s)', yticks=(.6, 1, 2, 3), yticklabels=('0.6', '1', '2', '3')); b.yaxis.set_minor_formatter(matplotlib.ticker.NullFormatter()); b.legend(loc='upper center'); save(f, 'search')

# 3. the same time from every place
f, (a,) = frame(1, 3.3); te = np.pi * np.sqrt(r / g)
for q, c, mk in zip(SL['taut'], (B, O, G, P), 'os^D'):
    p = np.array(q['pos']); t = np.arange(len(p)) * dt; s = np.sqrt(np.maximum(0, 8 * r * (2 * r - p[:, 1]))); u = np.linspace(0, te, 300); a.plot(u, 4 * r * np.cos(q['theta0'] / 2) * np.cos(np.sqrt(g / (4 * r)) * u), c=c, lw=1.1); a.plot(t[::9], s[::9], mk, c=c, ms=4, label=r'$\theta_0=%.2g$' % q['theta0'])
a.axvline(te, c='#888888', ls='--', lw=1.2); a.text(te - .012, 1.55, r'$\pi\sqrt{r/g}$', ha='right'); a.set(xlim=(0, .78), ylim=(0, 2.2), xlabel='$t$ (s)', ylabel='distance from the bottom $s$ (m)'); a.legend(loc='lower left'); save(f, 'taut')

# 4. light: the wave equation above the law of refraction, and the time of all crossing points
n = LI['c1'] / LI['c2']; z = np.radians(np.linspace(0, 65, 300)); f, (a, b) = frame(2, 5.9, share=False, side='lr', gridspec_kw={'height_ratios': [1.15, 1]}); f.subplots_adjust(hspace=.27); a.plot(np.degrees(z), np.degrees(np.arcsin(np.sin(z) / n)), c=K, lw=1.2, label=r'$\sin\alpha_1/v_1=\sin\alpha_2/v_2$'); a.plot(np.degrees(z), np.degrees(z), c='#999999', ls=':', lw=1.2, label=r'$\alpha_2=\alpha_1$')
a.plot([q['a1'] for q in LI['runs']], [q['a2'] for q in LI['runs']], 'o', c=B, label='wave equation'); a.set(xlim=(0, 65), ylim=(0, 62), xlabel=r'$\alpha_1$ (degrees)', ylabel=r'$\alpha_2$ (degrees)'); a.legend(loc='upper left', bbox_to_anchor=(0, .9))
for j, (q, c, mk) in enumerate(zip(LI['runs'], (G, O, B), '^so')):
    e = np.radians(q['set']); p = (17 - 14 * np.sin(e), 14 * np.cos(e)); w = q['w10']; xs = np.linspace(q['least'] - 4, q['least'] + 4, 300); T = lambda s: np.hypot(s - p[0], p[1]) / LI['c1'] + np.hypot(w - s, 10) / LI['c2']; b.plot(xs - q['least'], T(xs) - T(q['least']) + .3 * j, c=c, lw=1.3); b.plot(q['cross'] - q['least'], T(q['cross']) - T(q['least']) + .3 * j, mk, c=c, label=r'beam, $\alpha_1=%.0f^\circ$' % q['a1'])
b.set(xlim=(-4, 4), ylim=(-.1, 2.6), xlabel='crossing point, from the point of least time (wavelengths)', ylabel='extra time (periods)'); b.legend(loc='upper center'); save(f, 'light')

# 5. when the stationary is not the least: a sphere and a spring, one law
C, Q = np.array(LO['sphere_curve']), np.array(LO['curve']); f, (a, b) = frame(2, 5.9, share=False, side='rr'); f.subplots_adjust(hspace=.27); F = np.radians(np.linspace(30, 355, 400)); a.plot(np.degrees(F), F / 4 * (np.pi ** 2 / F ** 2 - 1), c=K, lw=1.2, label=r'$\frac{1}{4}\Phi\,(\pi^2/\Phi^2-1)$'); a.plot(C[::2, 0], C[::2, 1], 'o', c=B, label='sphere, lengths of arcs')
u = np.linspace(.08, .97, 400); k = (2 * np.pi) ** 2; b.plot(u, u / 4 * (np.pi ** 2 / u ** 2 - k), c=K, lw=1.2, label=r'$\frac{1}{4}m\tau\,(\pi^2/\tau^2-\omega^2)$'); b.plot(Q[:, 0], Q[:, 1] / 1e-4, 's', c=O, label=r'spring, sum of $(T-U)\,\mathrm{d}t$')
for q, lim, hx in ((a, (30, 355), 180), (b, (.08, .97), .5)): q.axhline(0, c='#aaaaaa', lw=.7); q.axvline(hx, c='#888888', ls='--', lw=1.1); q.set(xlim=lim); q.legend(loc='upper right', bbox_to_anchor=(1, .9))
a.set(ylim=(-1.4, 4.2), xticks=(90, 180, 270), xlabel=r'length of the arc $\Phi$ (degrees)', ylabel=r'$(\ell[\varepsilon\eta]-\ell[0])/\varepsilon^2$'); b.set(ylim=(-9, 27), xlabel=r'duration $\tau$ / time of one oscillation', ylabel=r'$(S[y+\varepsilon\eta]-S[y])/\varepsilon^2$ (J s/m$^2$)'); save(f, 'lowest')
assert abs(np.interp(.5, Q[:, 0], Q[:, 1])) < 2e-5 and max(abs(q['a2'] - q['law']) for q in LI['runs']) < .8 and np.abs(C[:, 1] - np.radians(C[:, 0]) / 4 * (np.pi ** 2 / np.radians(C[:, 0]) ** 2 - 1)).max() < .01; print('five figures written')
