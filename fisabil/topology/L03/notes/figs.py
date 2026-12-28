"""figs.py: all data figures of the notes of Lecture 3, drawn from the files written by sim/magnet.py, sim/electron.py and sim/move.py.
   python figs.py SIMDIR OUTDIR        (SIMDIR holds profile, bound, phases, kick, move, death .json and relax, look_minus .npz)
Symbols are those of the notes: m_z, r, R, L_D, B, B_D, E, energy per area, J, D, Q, a, lambda, t, T, k_x, k_y, p_y, L_y, h, x, y."""
import sys, json, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
SIM, OUT = sys.argv[1], sys.argv[2]; B, O, G, K, P = '#0b5fa5', '#c4470f', '#17845a', '#222222', '#7a4fa3'; J = lambda n: json.load(open(f'{SIM}/{n}.json'))
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'legend.frameon': False, 'legend.fontsize': 9.5, 'lines.linewidth': 1.5, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
PT = dict(ls='', mfc='white', mew=1.2, ms=5)


def frame(n, height, **k):
    f, a = plt.subplots(n, 1, figsize=(4.6, height), squeeze=False, **k); a = a[:, 0]
    if n > 1:
        for i, x in enumerate(a): x.text(.018, .955, f'({"abc"[i]})', transform=x.transAxes, va='top', ha='left', fontsize=11.5)
    return f, a


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


# 1. one knot at rest: profile, radius, energy; points = arrows on the lattice, lines = radial equation
q = J('profile'); s = q['shape']; f, (a, b, c) = frame(3, 8.6); f.subplots_adjust(hspace=.3); w = 2 * np.pi; r = np.array(s['r']); k = [abs(r - v).argmin() for v in np.arange(0, 1.2, .05)]; L = [x for x in q['lattice'] if abs(x['Q'] + 1) < .1]; C = q['curve']
a.plot(np.array(s['rc']) / w, s['mzc'], c=K, lw=1.2, label='radial equation'); a.plot(r[k], np.array(s['mz'])[k], 'o', c=B, label='lattice', **PT); a.axhline(0, c='#999999', lw=.7); a.set(xlim=(0, 1.2), ylim=(-1.1, 1.1), xlabel=r'$r/L_D$', ylabel=r'$m_z$'); a.legend(loc='lower right')
b.plot([x['bd'] for x in C], [x['R'] / w for x in C], c=K, lw=1.2, label='radial equation'); b.plot([x['bd'] for x in L], [x['R'] for x in L], 'o', c=B, label='lattice', **PT); b.set(xlim=(.5, 2.5), ylim=(0, .4), xlabel=r'$B/B_D$', ylabel=r'$R/L_D$'); b.legend(loc='upper right')
c.plot([x['bd'] for x in C], [x['E'] for x in C], c=K, lw=1.2, label='radial equation'); c.plot([x['bd'] for x in L], [x['E'] for x in L], 'o', c=B, label='lattice', **PT); c.axhline(4 * np.pi, c=O, ls='--', lw=1.2, label=r'$4\pi J$'); c.axhline(0, c='#999999', lw=.7); c.set(xlim=(.5, 2.5), ylim=(-15, 17), xlabel=r'$B/B_D$', ylabel=r'$E/J$'); c.legend(loc='lower right'); save(f, 'profile')

# 2. the lower bound: a run downhill from chaos, and the energy of one covering against its size
q = J('bound'); f, (a, b) = frame(2, 6.4); f.subplots_adjust(hspace=.28); z = np.array(q['stairs']); k = z[:, 0] > 5; a.semilogx(z[k, 0], z[k, 1], c=B, lw=1.6, label=r'$E/4\pi J$'); a.semilogx(z[k, 0], abs(z[k, 2]), c=O, lw=1.4, drawstyle='steps-post', label=r'$|Q|$'); [a.axhline(i, c='#bbbbbb', lw=.6, ls=':', zorder=0) for i in range(1, 9)]
a.set(xlim=(8, 1100), ylim=(0, 9), xlabel=r'$t$', ylabel=r'$E/4\pi J$ and $|Q|$'); a.legend(loc='upper right')
z = np.array(q['size']); X = np.geomspace(1.3, 40, 200); b.semilogx(X, 1 - q['c'] / X ** 2, c=K, lw=1.2, label=r'$1-a^2/6\lambda^2$'); b.semilogx(z[:, 0], z[:, 1], 'o', c=B, label='lattice', **PT); b.axhline(1, c=O, ls='--', lw=1.2, label='smooth texture'); b.set(xlim=(1.3, 40), ylim=(.9, 1.022), xlabel=r'$\lambda/a$', ylabel=r'$E/4\pi J$'); b.set_xticks([2, 4, 8, 16, 32], ['2', '4', '8', '16', '32']); b.xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter()); b.legend(loc='lower right'); save(f, 'bound')

# 3. which state has the lowest energy: lines = continuum, points = arrows on the lattice
q = J('phases'); R, C = np.array(q['rows']), np.array(q['line']); f, (a,) = frame(1, 3.9); h = np.linspace(0, 1, 200); k, u = R[:, 1] < -1e-3, C[:, 1] < 0
a.plot(C[u, 0], C[u, 1], c=P, lw=1.3); a.plot(R[k, 0], R[k, 1], 's', c=P, label='screw', **PT); a.plot(np.append(C[:, 0], q['continuum'][1]), np.append(C[:, 2], 0), c=B, lw=1.3); a.plot(R[:, 0], R[:, 2], 'o', c=B, label='skyrmion lattice', **PT); a.plot(h, -(1 - h) ** 2 / 2, c=G, ls='--', lw=1.3, label=r'cone, $-(1-B/B_D)^2/2$'); a.axhline(0, c=K, lw=1, ls=':', label='all spins up')
a.set(xlim=(.08, .95), ylim=(-.44, .03), xlabel=r'$B/B_D$', ylabel=r'$\mathcal{E}\,J/D^2$'); a.legend(loc='lower right'); save(f, 'phases')

# 4. cooling from chaos
q = np.load(f'{SIM}/relax.npz'); f, (a, b, c) = frame(3, 10.6, gridspec_kw={'height_ratios': [.7, 1, 1]}); f.subplots_adjust(hspace=.27); a.semilogx(q['T'], q['Q'], drawstyle='steps-mid', c=B, lw=1.1); a.set(xlim=(q['T'][0], q['T'][-1]), ylim=(-48, 44), xlabel=r'$k_BT/J$', ylabel=r'$Q$')
m = q['last']; Ny, Nx = m.shape[:2]; i = b.imshow(m[..., 2], origin='lower', cmap='RdBu', vmin=-1, vmax=1, extent=(-.5, Nx - .5, -.5, Ny - .5)); Y, X = np.mgrid[0:Ny:2, 0:Nx:2]; b.quiver(X, Y, m[::2, ::2, 0], m[::2, ::2, 1], scale=42, width=.0032, pivot='mid', color='k'); b.set(xlabel=r'$x/a$', ylabel=r'$y/a$'); g = f.colorbar(i, ax=b, fraction=.046, pad=.03); g.set_label(r'$m_z$')
S = q['S']; n = 14; u, v = Ny // 2, Nx // 2; kx, ky = 2 * np.pi / Nx, 2 * np.pi / Ny; Z = (S / S.max())[u - n:u + n + 1, v - n:v + n + 1]; i = c.imshow(Z, origin='lower', cmap='magma', extent=(-(n + .5) * kx, (n + .5) * kx, -(n + .5) * ky, (n + .5) * ky), vmin=0, vmax=1); t = np.linspace(0, 2 * np.pi, 200); c.plot(2 * np.pi / 12 * np.cos(t), 2 * np.pi / 12 * np.sin(t), c='w', ls=':', lw=1)
c.set(xlim=(-1.2, 1.2), ylim=(-1.2, 1.2), xlabel=r'$k_xa$', ylabel=r'$k_ya$'); g = f.colorbar(i, ax=c, fraction=.046, pad=.03); g.set_label(r'$|\tilde m_z(\mathbf{k})|^2$ (scaled)'); b.texts[0].set_bbox(dict(fc='w', ec='none', pad=1.5, alpha=.85)); c.texts[0].set_color('w'); save(f, 'cool')

# 5. the wave that crosses a knot
q = J('kick'); z = np.load(f'{SIM}/look_minus.npz'); F, m = z['minus'], z['m_minus']; f, (a, b) = frame(2, 6.8, gridspec_kw={'height_ratios': [1, 1.05]}); f.subplots_adjust(hspace=.27); Nx, Ly = F.shape[1:]; D = np.zeros((Nx, Ly)); e = (-Nx / 2, Nx / 2, -Ly / 2, Ly / 2)
for k in (4, 48, len(F) - 6): x = (F[k] / 255.) ** 2; D = np.maximum(D, x / x.max())
Rk = 16.; e = tuple(v / Rk for v in e); a.imshow(D.T, origin='lower', cmap='Blues', extent=e, vmax=1.1, aspect='equal'); x, y = np.meshgrid(np.arange(Nx) - Nx / 2 + .5, np.arange(Ly) - Ly / 2 + .5, indexing='ij'); a.contour(x / Rk, y / Rk, m[2], [0], colors=O, linewidths=1.3); a.axhline(0, c='#777777', lw=.8, ls=':'); a.set(xlim=(-8, 9), ylim=(-4.6, 4.6), xlabel=r'$x/R$', ylabel=r'$y/R$')
X = np.linspace(-2.6, 1.6, 2); b.plot(X, X, c=K, lw=1.2, label=r'$p_y=hQ/L_y$')
for n, mk, c, l in (('double knot', 'D', P, 'two turns'), ('one knot', 'o', B, 'one skyrmion'), ('knot inside an opposite knot', 's', G, 'skyrmion in an opposite one'), ('knot turned the other way', '^', O, 'reversed turn')): b.plot([round(q[n]['Q'])], [q[n]['kick']], mk, c=c, label=l, ls='', mfc='white', mew=1.4, ms=7)
b.set(xlim=(-2.6, 1.6), ylim=(-2.6, 1.6), xlabel=r'$Q$', ylabel=r'$p_yL_y/h$'); b.legend(loc='lower right', fontsize=9); save(f, 'kick')

# 6. the driven knot, and what a coarse mesh adds
q = J('move'); f, (a, b) = frame(2, 6.8); f.subplots_adjust(hspace=.28)
for n, c, l in (('one', B, 'one layer'), ('two', O, 'two opposite layers')):
    t = np.array(q[n]['track']); v = q[n]['thiele']; a.plot(t[::8, 1], t[::8, 2], 'o', c=c, label=l, **dict(PT, ms=4)); s = t[-1, 0]; a.plot([0, v[0] * s], [0, v[1] * s], c=c, lw=1.1)
a.plot([], [], c=K, lw=1.1, label='equation of Thiele'); a.set(xlim=(-2, 50), ylim=(-4, 20), xlabel=r'$x/a$', ylabel=r'$y/a$'); a.legend(loc='upper right'); r = np.array(q['mesh']); s = r[:, 1] + r[:, 2]; X = np.geomspace(.1, 1.2, 50); b.loglog(X, s[-1] * (X / r[-1, 0]) ** 2, c=K, lw=1.2, label=r'$\propto a^2$'); b.loglog(r[:, 0], s, 'o', c=B, label='difference over the mesh', **PT); b.set(xlim=(.1, 1.2), ylim=(2e-4, 5e-2), xlabel=r'$a$', ylabel=r'$Q_1(a)+Q_2(a)$'); b.set_xticks([.125, .25, .5, 1], ['1/8', '1/4', '1/2', '1']); b.xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter()); b.legend(loc='lower right'); save(f, 'move')

# 7. death in a growing field
q = np.array(J('death')['line']); f, (a, b) = frame(2, 5.2, sharex=True); f.subplots_adjust(hspace=.08); a.plot(q[:, 0], q[:, 1] * 2 * np.pi / np.tan(2 * np.pi / 16), c=B); a.axhline(1, c='#777777', ls=':', lw=1); a.set(ylabel=r'$R/a$', ylim=(0, 4.4)); b.plot(q[:, 0], q[:, 3], c=O, drawstyle='steps-post'); b.set(xlabel=r'$B/B_D$', ylabel=r'$Q$', ylim=(-1.25, .25), xlim=(.8, 1.62)); b.set_yticks([-1, -.5, 0]); save(f, 'death')
