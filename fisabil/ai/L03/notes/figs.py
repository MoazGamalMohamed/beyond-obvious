"""figs.py: the figures of the notes of Lecture 3, drawn from the files written by the programs in sim/ (dalton, agree) and from the measured curves of the cones (table.json).
   python figs.py SIMDIR OUTDIR
Symbols are those of the notes: e_1, e_2, A, k, t, s_1, s_2, s_3, c (ink), theta, m_i, m_j."""
import json, os, sys, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
SIM, OUT = sys.argv[1], sys.argv[2]; B, O, G, K, P, Y, RD = '#0b5fa5', '#c4470f', '#17845a', '#222222', '#7a4fa3', '#b8860b', '#c0392b'; J = lambda n: json.load(open(f'{SIM}/{n}.json')); D, V = J('dalton'), J('agree')
T = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../sim/table.json'))); W, C = np.array(T['wavelength']), np.array(T['cones'])
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'legend.frameon': False, 'legend.fontsize': 9.5, 'lines.linewidth': 1.6, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
PT = dict(mfc='white', mew=1.2, ms=5)


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


# ---- maps: the unit square and its net after three tables
f, a = plt.subplots(3, 1, figsize=(3.7, 8.6)); f.subplots_adjust(hspace=.24); h = np.pi / 6
for x, M, l in zip(a, (np.array([[np.cos(h), -np.sin(h)], [np.sin(h), np.cos(h)]]), np.array([[1, 1], [0, 1]]), np.array([[1, 0], [0, 0]])), ('(a) rotation, $\\Delta=1$', '(b) shear, $\\Delta=1$', '(c) projection, $\\Delta=0$')):
    for i in range(-8, 9):
        for q in (np.array([[i, i], [-9, 9]]), np.array([[-9, 9], [i, i]])): p = M @ q; x.plot(*p, c='#9fb4c2', lw=.7, zorder=1)
    s = M @ np.array([[0, 1, 1, 0], [0, 0, 1, 1]]); x.fill(*s, color=Y, alpha=.35, lw=0, zorder=2)
    for v, c, n in ((M[:, 0], RD, r'$A\mathbf{e}_1$'), (M[:, 1], G, r'$A\mathbf{e}_2$')):
        if np.hypot(*v) > 0: x.annotate('', v, (0, 0), arrowprops=dict(arrowstyle='-|>', color=c, lw=2.2, mutation_scale=16, shrinkA=0, shrinkB=0), zorder=6); x.text(v[0] + .1, v[1] + (.12 if v[1] > .2 else -.34), n, color=c, fontsize=12, zorder=7, bbox=dict(fc='white', ec='none', pad=.6, alpha=.85))
        else: x.plot(0, 0, 'o', c=c, ms=6, zorder=7); x.text(-.95, .16, n, color=c, fontsize=12, zorder=7, bbox=dict(fc='white', ec='none', pad=.6, alpha=.85))
    x.set(xlim=(-1.5, 2.5), ylim=(-.8, 1.9), ylabel='$x_2$', aspect='equal'); x.text(.03, .95, l, transform=x.transAxes, va='top', fontsize=11, bbox=dict(fc='white', ec='none', pad=1.5, alpha=.9), zorder=9)
a[2].set_xlabel('$x_1$'); save(f, 'maps')
# ---- lost: the answers of the three cones along the null-space vector of two rows; lines = table, points = direct sum over the spectrum
A = np.array(D['lamps']); eye = lambda x: np.array([sum(v * np.interp(n, W, C[:, k]) for v, n in zip(x, (625, 525, 460))) for k in range(3)]); k = np.linalg.svd(A[[0, 2]])[2][-1]; k = k / k[0]; x0 = np.array([.2, .7, .3]); t = np.linspace(0, .8, 9); f, x = plt.subplots(figsize=(4.6, 3.3))
for j, (c, l) in enumerate(((RD, '$s_1$ (long)'), (G, '$s_2$ (middle)'), (B, '$s_3$ (short)'))): x.plot(t, [(A @ (x0 + u * k))[j] for u in t], c=c, label=l); x.plot(t, [eye(x0 + u * k)[j] for u in t], c=c, marker='o', ls='', **PT)
x.set(xlabel=r'step $t$ along the null-space vector, $\mathbf{x}+t\,\mathbf{k}$', ylabel='answer of the cone', xlim=(0, .8), ylim=(0, 1)); x.legend(loc='upper right'); save(f, 'lost'); R = [eye(x0 + u * k) for u in t]; print('lost: k =', k.round(4), 'change of s1, s2, s3:', np.ptp(R, axis=0).round(5))
# ---- ink: right answers against the ink
f, x = plt.subplots(figsize=(4.6, 3.3)); F = np.array(V['faint']); x.plot(F[:, 0], F[:, 2], c=B, marker='s', label='smallest angle', **PT); x.plot(F[:, 0], F[:, 1], c=RD, marker='o', label='shortest distance', **PT); x.axhline(10, c=K, lw=1, ls='--'); x.text(.72, 12.5, 'guessing', fontsize=9.5); x.set(xlabel='ink $c$', ylabel='right answers (%)', xlim=(.05, 1.05), ylim=(0, 100)); x.legend(loc=(.42, .30)); save(f, 'ink')
# ---- table: cosine of the angle between the ten averages
f, x = plt.subplots(figsize=(4.4, 3.9)); Q = np.array(V['table']); im = x.imshow(Q, cmap='cividis', vmin=.25, vmax=1); x.set(xlabel='digit $j$', ylabel='digit $i$', xticks=range(10), yticks=range(10)); x.minorticks_off(); x.tick_params(length=0); f.colorbar(im, ax=x, pad=.02, label=r'$\cos\theta$ between $\mathbf{m}_i$ and $\mathbf{m}_j$')
for i, j in ((6, 9), (9, 6)): x.add_patch(plt.Rectangle((j - .5, i - .5), 1, 1, fill=False, ec=RD, lw=1.8))
save(f, 'table'); print('figures: maps, lost, ink, table')
