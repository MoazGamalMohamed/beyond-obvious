"""figs.py: all figures of the notes of Lecture 5, drawn from the files written by the programs in sim/ (pendulum, wells, push, fill, roads).
   python figs.py SIMDIR OUTDIR
Symbols are those of the notes: n, x_n, tau, a, E, E_0, t, m, N, k, psi, v, T_B, p, hbar, nu, I, Q, c_0."""
import sys, json, base64, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap, BoundaryNorm
SIM, OUT = sys.argv[1], sys.argv[2]; B, O, G, K, P = '#0b5fa5', '#c4470f', '#17845a', '#222222', '#7a4fa3'; J = lambda n: json.load(open(f'{SIM}/{n}.json')); pi = np.pi
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'legend.frameon': False, 'legend.fontsize': 9.5, 'lines.linewidth': 1.5, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
PT = dict(ls='', mfc='white', mew=1.2, ms=5)


def frame(n, height, **k):
    f, a = plt.subplots(n, 1, figsize=(4.6, height), squeeze=False, **k); a = a[:, 0]
    if n > 1:
        f.subplots_adjust(hspace=.27)
        for i, x in enumerate(a): x.text(.018, .955, f'({"abc"[i]})', transform=x.transAxes, va='top', ha='left', fontsize=11.5, zorder=9)
    return f, a


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


# 1. two pendulums change places; the motion walks along a row of sixteen
q = J('pendulum'); p, r = q['pair'], q['row']; f, (a, b) = frame(2, 6.6); x = np.array(p['x']); T = np.arange(len(x)) * p['dt']; s = np.linspace(0, T[-1], 1500); w0, w1 = p['g']
a.plot(s, (np.cos(w0 * s) + np.cos(w1 * s)) / 2, c=B, lw=1.1); a.plot(s, (np.cos(w0 * s) - np.cos(w1 * s)) / 2 - 2.4, c=O, lw=1.1); a.plot(T[::4], x[::4, 0], 'o', c=B, label=r'$x_1$', **{**PT, 'ms': 3.4}); a.plot(T[::4], x[::4, 1] - 2.4, 'o', c=O, label=r'$x_2$', **{**PT, 'ms': 3.4})
a.set(xlim=(0, 24), ylim=(-3.7, 2.0), yticks=[-3.4, -2.4, -1.4, -1, 0, 1], yticklabels=['$-1$', '0', '1', '$-1$', '0', '1'], xlabel=r'$\tau$ (s)', ylabel=r'$x_1$ and $x_2$'); a.yaxis.set_minor_locator(plt.NullLocator()); a.legend(loc='upper right', ncol=2)
X = np.array(r['x']); T = np.arange(len(X)) * r['dt']; i = b.imshow(np.abs(X.T), origin='lower', aspect='auto', cmap='Blues', extent=(0, T[-1], .5, r['N'] + .5), vmin=0, vmax=.6, interpolation='nearest'); u = np.linspace(.001, pi, 4000); vg = (r['c'] * np.sin(u) / np.sqrt(w0 ** 2 + 2 * r['c'] * (1 - np.cos(u)))).max(); b.plot([0, 15 / vg], [1, 16], c=O, lw=1.4, ls='--')
b.set(xlabel=r'$\tau$ (s)', ylabel=r'$n$', yticks=[1, 4, 8, 12, 16], xlim=(0, 40)); b.yaxis.set_minor_locator(plt.NullLocator()); c = f.colorbar(i, ax=b, pad=.02, extend='max'); c.set_label(r'$|x_n|$'); c.ax.tick_params(direction='in'); f.canvas.draw(); p0, p1 = a.get_position(), b.get_position(); a.set_position([p1.x0, p0.y0, p1.width, p0.height]); save(f, 'pendula')

# 2. one level becomes a strip; the levels of a row against the formula
q = J('wells'); f, (a, b) = frame(2, 7.0); d = np.array(q['fan']['a']); E = np.array(q['fan']['N']['6']); br = np.array(q['bridge']); from scipy.interpolate import PchipInterpolator as Pc
for j in range(E.shape[1]): a.plot(d, E[:, j], c=B if j < 6 else O, lw=1.1)
g = np.linspace(br[0, 0], br[-1, 0], 200); e0, t = Pc(br[:, 0], br[:, 1])(g), np.exp(Pc(br[:, 0], np.log(br[:, 2]))(g)); a.plot(g, e0 - 2 * t, c=K, lw=1, ls='--', label=r'$E_0\pm2t$'); a.plot(g, e0 + 2 * t, c=K, lw=1, ls='--'); a.set(xlim=(d[0], d[-1]), ylim=(-3.02, .62), xlabel=r'$a$ (half widths of the well)', ylabel=r'$E$ (arb. units)'); a.legend(loc='lower right')
e0, t = q['two']['E0'], q['two']['t']
for i, N in enumerate((3, 5, 10, 20)):
    r = q['row'][str(N)]
    for v in r['F']: b.plot([i - .33, i + .33], [(v - e0) / t] * 2, c=K, lw=1)
    b.plot([i] * N, (np.array(r['E']) - e0) / t, 'o', c=B, label='equation' if i == 0 else None, **{**PT, 'ms': 4.2})
b.plot([], [], c=K, lw=1, label=r'$-2t\cos[\pi m/(N+1)]$'); [b.axhline(v, c=G, lw=1.1, ls='--') for v in (-2, 2)]; b.set(xlim=(-.6, 3.6), ylim=(-2.4, 3.3), xticks=range(4), xticklabels=['3', '5', '10', '20'], yticks=[-2, -1, 0, 1, 2], xlabel=r'$N$', ylabel=r'$(E-E_0)/t$'); b.xaxis.set_minor_locator(plt.NullLocator()); b.legend(loc='upper center', ncol=2, columnspacing=1.2, handletextpad=.5, bbox_to_anchor=(.55, 1.0)); save(f, 'levels')

# 3. a ring of twelve atoms
r = q['ring']; f, (a, b) = frame(2, 6.6); an = np.array(r['angle']); an[an < -pi + 1e-6] += 2 * pi; k = np.linspace(-1, 1, 300); a.plot(k, -2 * np.cos(pi * k), c=K, lw=1.2, label=r'$-2t\cos ka$'); a.plot(an / pi, (np.array(r['E']) - r['E0']) / r['t'], 'o', c=B, label='equation, 12 atoms', **PT); a.set(xlim=(-1.06, 1.06), ylim=(-2.5, 3.4), xlabel=r'$ka/\pi$', ylabel=r'$(E-E_0)/t$', yticks=[-2, -1, 0, 1, 2]); a.legend(loc='upper center', ncol=2, columnspacing=1.2)
x = np.array(r['x']) / r['a']; re, im = np.array(r['re']), np.array(r['im']); m = np.sqrt(re ** 2 + im ** 2); s = m.max(); b.plot(x, re / s, c=B, lw=1.4, label=r'$\mathrm{Re}\,\psi$'); b.plot(x, m / s, c=O, lw=1.4, ls='--', label=r'$|\psi|$'); [b.axvspan(j - 1 / r['a'], j + 1 / r['a'], color='#888888', alpha=.16, lw=0) for j in range(13)]; b.set(xlim=(0, 12), ylim=(-1.15, 1.62), xticks=range(0, 13, 2), xlabel=r'$x/a$', ylabel=r'$\psi$ (arb. units)'); b.legend(loc='upper right', ncol=2); save(f, 'ring')

# 4. a steady push: the speed turns round; the momentum of the atom at nine moments
q = J('push'); f, (a, b) = frame(2, 7.4); T, v, vb = [np.array(q[n]) for n in ('T', 'v', 'vb')]; m = q['vR_mm']; fr = np.array(q['free']); a.plot(T, vb * m, c=K, lw=1.2, label=r'$(1/\hbar)\,\mathrm{d}E/\mathrm{d}k$'); a.plot(T[::5], v[::5] * m, 'o', c=B, label='equation', **{**PT, 'ms': 4.2}); a.plot(fr[0], fr[1] * m, c='#999999', lw=1.1, ls='--', label='no light')
a.set(xlim=(0, 3), ylim=(-2.2, 3.4), xlabel=r'$\tau/T_B$', ylabel=r'$v$ (mm s$^{-1}$)'); a.legend(loc='upper right'); g = np.array(q['g'])
for i, r in enumerate(q['peaks']): y = np.array(r['F']); b.fill_between(g, i, i + y / 6.2, color='#cfe0ef' if i % 2 == 0 else '#f3d7c9', lw=0, zorder=20 - i); b.plot(g, i + y / 6.2, c=B if i % 2 == 0 else O, lw=1.1, zorder=20 - i)
[b.axvline(s, c='#999999', lw=.8, ls=':', zorder=0) for s in (-1, 1)]; b.set(xlim=(-2, 2), ylim=(-.15, 9.9), yticks=[0, 2, 4, 6, 8], yticklabels=['0', '1/4', '1/2', '3/4', '1'], xlabel=r'$p\,a/\pi\hbar$', ylabel=r'$\tau/T_B$'); b.yaxis.set_minor_locator(plt.NullLocator()); save(f, 'push')

# 5. the bands seen by light; the current against the filling
z = np.load(f'{SIM}/wells.npz'); q = J('wells'); f, (a, b) = frame(2, 7.0); A = z['A']; i = a.imshow(np.sqrt(A.T / A.max()), origin='lower', aspect='auto', cmap='magma', extent=(2 * z['q'][0], 2 * z['q'][-1], z['e'][0], z['e'][-1]), vmin=0); k = np.linspace(-3, 3, 600); d = q['two']; a.plot(k, d['E0'] - 2 * d['t'] * np.cos(pi * k), c='w', lw=.9, ls='--'); a.plot(k, d['E1'] + 2 * d['t1'] * np.cos(pi * k), c='w', lw=.9, ls='--'); a.texts[0].set_color('w'); a.tick_params(color='w', which='both'); a.set(xlabel=r'$k_\parallel a/\pi$', ylabel=r'$E$ (arb. units)', xlim=(-3, 3))
q = J('fill'); x, y = np.array(q['fill']), np.array(q['top']); u = np.linspace(0, 1, 200); b.plot(u, np.sin(pi * u), c=K, lw=1.2, label=r'$\sin\pi\nu$'); sel = np.arange(1, x.size, 2); sel = sel[x[sel] < 1.22]; b.plot(x[sel], y[sel], 'o', c=B, label='equation, 40 atoms', **PT); b.axvline(1, c='#999999', lw=.8, ls=':'); b.set(xlim=(0, 1.25), ylim=(0, 2.7), yticks=[0, .5, 1, 1.5, 2, 2.5], xlabel=r'$\nu$', ylabel=r'$I/I_{\max}$'); b.legend(loc='upper center'); save(f, 'bands')

# 6. three hundred materials are pulled apart
q = J('roads'); Q, S, Gp = np.array(q['Q']), np.array(q['share']), np.array(q['gap']); f, (a, b) = frame(2, 6.6, sharex=False); s = np.linspace(0, 1, len(S))
for d, y in ((a, S), (b, Gp)):
    for j in np.argsort(Q == 0, kind='stable'): d.plot(s, y[:, j], c=B if Q[j] == 0 else O, lw=.5, alpha=.55)
a.plot([], [], c=O, label=r'$Q\neq0$'); a.plot([], [], c=B, label=r'$Q=0$'); a.legend(loc='upper right', bbox_to_anchor=(1, .60)); a.set(xlim=(0, 1), ylim=(-.03, 1.2), yticks=[0, .2, .4, .6, .8, 1], xlabel='part of the path', ylabel='fraction of the hoppings'); b.set(xlim=(0, 1), ylim=(-.06, 2.5), yticks=[0, .5, 1, 1.5, 2, 2.5], xlabel='part of the path', ylabel='smallest gap'); b.axhline(0, c=K, lw=.8); save(f, 'dice')

# 7. a map of 32400 materials
m = q['map']; un = lambda n: np.frombuffer(base64.b64decode(m[n]), np.uint8).reshape(m['ny'], m['nx']).astype(int); gap, C = un('gap') / 255, un('Q') - 8; f, (a,) = frame(1, 3.3); f.set_size_inches(5.6, 3.5); col = ['#7a4fa3', '#d9739b', '#8cbf78', '#e6b23c', '#d2691e']; im = np.array([[int(c[i:i + 2], 16) / 255 for i in (1, 3, 5)] for c in col])[C + 2]; w = np.clip((gap - .04) / .10, 0, 1)[..., None]; im = im * w + np.array([.06, .24, .40]) * (1 - w); a.imshow(im, origin='lower', aspect='equal', extent=(-m['X'], m['X'], -m['Y'], m['Y']), interpolation='bilinear')
for v, (i, j) in {0: (37, 37), -1: (120, 107), 1: (133, 24), 2: (115, 43), -2: (150, 73)}.items(): a.text((i + .5) / m['nx'] * 2 * m['X'] - m['X'], (j + .5) / m['ny'] * 2 * m['Y'] - m['Y'], rf'${v}$', ha='center', va='center', fontsize=12.5)
a.set(xlabel=r'$x$ part of $\mathbf{c}_0$', ylabel=r'$y$ part of $\mathbf{c}_0$', xticks=[-2, -1, 0, 1, 2], yticks=[-1, 0, 1]); save(f, 'map'); print('figures written to', OUT)
