"""figs.py: all figures of the notes of Lecture 6, drawn from the files written by the programs in sim/ (cat, carry, slow, ab, ringphase).
   python figs.py SIMDIR OUTDIR
Symbols are those of the notes: psi, f, alpha, Omega, lambda, tau, s, P, gamma, Phi, h/e, k_x, b, Q."""
import sys, json, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
SIM, OUT = sys.argv[1], sys.argv[2]; B, O, G, K, P = '#0b5fa5', '#c4470f', '#17845a', '#222222', '#7a4fa3'; J = lambda n: json.load(open(f'{SIM}/{n}.json')); pi = np.pi
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'legend.frameon': False, 'legend.fontsize': 9.5, 'lines.linewidth': 1.5, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
PT = dict(ls='', mfc='white', mew=1.2, ms=5)


def frame(n, height, w=4.6, side='lll', **k):
    f, a = plt.subplots(n, 1, figsize=(w, height), squeeze=False, **k); a = a[:, 0]
    if n > 1:
        f.subplots_adjust(hspace=.30)
        for i, x in enumerate(a): x.text(.018 if side[i] == 'l' else .982, .955, f'({"abc"[i]})', transform=x.transAxes, va='top', ha='left' if side[i] == 'l' else 'right', fontsize=11.5, zorder=9)
    return f, a


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


near = lambda v, t: v + 2 * pi * np.round((t - v) / 2 / pi)                                  # the branch of a phase that lies next to t

# 1. the cat: its loop in the plane of shapes; the angle against the area for thirty loops
q = J('cat'); r = q['right']; f, (a, b) = frame(2, 7.0); s, u = np.array(r['psi']), np.array(r['f']); a.fill(s, u, c=G, alpha=.18, lw=0); a.plot(s, u, c=K, lw=1.5); n = len(s) // 2
for x, y, dx, dy in ((pi / 2, u.max(), .02, 0), (pi / 2, u.min(), -.02, 0), (s.max(), .5, 0, -.004), (s.min(), .5, 0, .004)): a.annotate('', (x + dx, y + dy), (x - dx, y - dy), arrowprops=dict(arrowstyle='-|>', color=K, lw=1.4, mutation_scale=15))
a.text(pi / 2, .5, r'$\alpha$', color=G, fontsize=17, ha='center', va='center'); a.set(xlim=(-.35, pi + .35), ylim=(0, 1), xticks=[0, pi / 2, pi], xticklabels=['0', r'$\pi/2$', r'$\pi$'], xlabel=r'$\psi$', ylabel=r'$f$')
z = np.array(q['random']); g = np.array([-1.12, 1.12]) * np.abs(z).max(); b.plot(g, g, c=G, lw=1.3, label=r'$\alpha=\oint f\,d\psi$'); b.plot(z[:, 1], z[:, 0], 'o', c=B, label="Newton's equation", **PT); b.set(xlabel=r'$\oint f\,d\psi$ (rad)', ylabel=r'$\alpha$ (rad)', xlim=g, ylim=g); b.legend(loc='lower right'); save(f, 'cat')

# 2. the arrow that nobody turns: angle against area; Foucault's pendulum for five latitudes during one day
q = J('carry'); f, (a, b) = frame(2, 7.0, side='lr'); z = np.array(q['roads']); g = np.array([0, 9]); a.plot(g, g, c=G, lw=1.3, label=r'$\alpha=\Omega$'); a.plot(z[:, 1], near(z[:, 0], z[:, 1]), 'o', c=B, label='carried in small steps', **PT); a.set(xlabel=r'$\Omega$', ylabel=r'$\alpha$ (rad)', xlim=g, ylim=g); a.legend(loc='lower right')
for (lat, end, T), c in zip(q['foucault'], (P, G, O, B, K)):
    h = np.arange(len(T)) * 23.934 / (len(T) - 1); b.plot(h, -360 * np.sin(np.radians(lat)) * h / 23.934, c=c, lw=1.2); b.plot(h[::4], T[::4], 'o', c=c, **{**PT, 'ms': 4}); b.text(24.5, T[-1], r'$%s^\circ$' % ('%g' % lat), color=c, va='center', fontsize=10)
b.text(24.5, 14, r'$\lambda$', va='center'); b.set(xlabel='time (hours)', ylabel='turn of the swing (degrees)', xlim=(0, 24), ylim=(-380, 0), xticks=[0, 6, 12, 18, 24], yticks=[-360, -270, -180, -90, 0]); save(f, 'carry')

# 3. slowly: the largest probability of leaving the level
q = J('slow'); f, (a,) = frame(1, 3.5); z = np.array(q['leave'], float); s = np.geomspace(1.6, 200, 300); e = np.arctan2(np.sin(pi / 3) / s, 1 - np.cos(pi / 3) / s); a.loglog(s, np.sin(e) ** 2, c=G, lw=1.3, label=r'$\sin^2\varepsilon$'); a.loglog(s, .75 / s ** 2, c=K, lw=1, ls='--', label=r'$(\hbar\omega/\Delta)^2\sin^2\theta$'); a.loglog(z[:, 0], z[:, 1], 'o', c=B, label="Schrödinger's equation", **PT); a.set(xlabel=r'$s=\Delta/\hbar\omega$', ylabel=r'$P$', xlim=(1.6, 200), ylim=(1e-5, 1)); a.legend(loc='lower left'); save(f, 'slow')

# 4. half the area: forty loops, both levels; the echo of Zuerich
z = np.array(q['phase']); f, (a, b, c) = frame(3, 9.6, side='rrr'); g = np.linspace(0, 7.4, 9); W = z[:, 0]
a.plot(g, -g / 2, c=G, lw=1.3); a.plot(g, g / 2, c=O, lw=1.3); a.plot(W, near(z[:, 1], -W / 2), 'o', c=B, label='upper level', **PT); a.plot(W, near(z[:, 2], W / 2), 's', c=O, label='lower level', **{**PT, 'ms': 4.6}); a.text(5.6, -2.15, r'$-\frac{1}{2}\Omega$', color=G, fontsize=13); a.text(5.0, 2.95, r'$+\frac{1}{2}\Omega$', color=O, fontsize=13)
a.set(xlabel=r'$\Omega$', ylabel=r'$\gamma$', xlim=(0, 7.4), ylim=(-4.4, 4.4), xticks=[0, pi, 2 * pi], xticklabels=['0', r'$\pi$', r'$2\pi$'], yticks=[-pi, 0, pi], yticklabels=[r'$-\pi$', '0', r'$\pi$']); a.legend(loc='upper left', bbox_to_anchor=(.06, 1.0)); a.xaxis.set_minor_locator(plt.NullLocator()); a.yaxis.set_minor_locator(plt.NullLocator())
z = np.array(q['echo']); W = z[:, 0]; g = np.linspace(0, 4.6, 5); b.plot(g, -2 * g, c=G, lw=1.3, label=r'$-2\Omega$'); b.plot(W, near(z[:, 1], -2 * W), 'o', c=B, label='with the flip', **PT); b.set(xlabel=r'$\Omega$', ylabel=r'phase of the pair', xlim=(0, 4.6), ylim=(-9.6, .4), xticks=[0, pi / 2, pi], xticklabels=['0', r'$\pi/2$', r'$\pi$'], yticks=[-3 * pi, -2 * pi, -pi, 0], yticklabels=[r'$-3\pi$', r'$-2\pi$', r'$-\pi$', '0']); b.legend(loc='lower left'); b.xaxis.set_minor_locator(plt.NullLocator()); b.yaxis.set_minor_locator(plt.NullLocator())
c.plot(W, z[:, 2], 'o', c=B, label='with the flip', **PT); c.plot(W, z[:, 3], 's', c=O, label='without the flip', **{**PT, 'ms': 4.6}); c.set(xlabel=r'$\Omega$', ylabel='contrast', xlim=(0, 4.6), ylim=(0, 1.32), xticks=[0, pi / 2, pi], xticklabels=['0', r'$\pi/2$', r'$\pi$'], yticks=[0, .5, 1]); c.xaxis.set_minor_locator(plt.NullLocator()); c.legend(loc='center right'); save(f, 'half')

# 5. the fringes behind the wall, and their shift against the flux that the wave never touched
q = J('ab'); C, y, d = np.array(q['counts']), np.array(q['y']), q['fringe']; C /= C.max(); half = [k for k, w in enumerate(q['shift']) if w[0] == .5 and w[1] == 0][0]; f, (a, b) = frame(2, 7.0, side='lr'); a.plot(y / d, C[0], c=B, label=r'$\Phi=0$'); a.plot(y / d, C[half], c=O, ls='--', label=r'$\Phi=h/2e$'); a.set(xlabel='place on the screen (fringe distances)', ylabel='count (arb. units)', xlim=(-3, 3), ylim=(0, 1.18), yticks=[0, .5, 1]); a.legend(loc='upper right')
z = np.array(q['shift']); g = np.array([0, 1]); b.plot(g, -g, c=G, lw=1.3, label=r'$-\Phi/(h/e)$'); m = z[:, 1] == 0; b.plot(z[m, 0], z[m, 2], 'o', c=B, label='first choice of $A$', **PT); b.plot(z[~m, 0], z[~m, 2], 'x', c=O, ms=8, mew=1.6, label='second choice of $A$'); b.set(xlabel=r'$\Phi/(h/e)$', ylabel='shift (fringe distances)', xlim=(-.05, 1.05), ylim=(-1.08, .08), xticks=[0, .25, .5, .75, 1], yticks=[-1, -.75, -.5, -.25, 0]); b.legend(loc='lower left'); save(f, 'fringes')

# 6. two chains: the loop of d and the touching point; the phase of one momentum while the other goes round
q = J('ringphase'); f, (a, b) = frame(2, 7.6, gridspec_kw=dict(height_ratios=[1.12, 1])); w = np.linspace(0, 2 * pi, 200)
for t1, t2, c, m in ((1, .4, B, r'$t_1>t_2$: $\gamma=0$'), (.4, 1, O, r'$t_1<t_2$: $|\gamma|=\pi$')): a.plot(t1 + t2 * np.cos(w), t2 * np.sin(w), c=c, label=m)
a.plot(0, 0, 'o', c=K, ms=6); a.text(-.09, -.03, r'$\mathbf{d}=0$', ha='right', va='center', fontsize=10.5); a.set(xlabel=r'$d_x$', ylabel=r'$d_y$', xlim=(-1.15, 1.85), ylim=(-1.25, 1.45), aspect='equal'); a.legend(loc='upper right', fontsize=9.2)
for k, c, m in (('b045', B, r'$b=0.45$, $Q=0$'), ('b1', O, r'$b=1$, $Q=1$')):
    z = q[k]; x = np.array(z['kx']); g = np.array(z['gamma']) / 2 / pi; s = np.array(z['still']) / 2 / pi; T = round(z['turns']); X = np.r_[x[24:], x[1:25] + 2 * pi]; roll = lambda v: np.r_[v[24:], v[1:25] + T] - v[24]; b.plot(X, roll(s), c=c, lw=1.3); b.plot(X[::3], roll(g)[::3], 'o', c=c, label=m, **PT)
b.set(xlabel=r'$k_xa$', ylabel=r'$\gamma/2\pi$', xlim=(0, 2 * pi), ylim=(-.2, 1.15), xticks=[0, pi, 2 * pi], xticklabels=['0', r'$\pi$', r'$2\pi$'], yticks=[0, .5, 1]); b.xaxis.set_minor_locator(plt.NullLocator()); b.legend(loc='upper left', bbox_to_anchor=(.05, 1.0)); save(f, 'ring')
