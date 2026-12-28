"""figs.py: all figures of the notes of Lecture 2, drawn from the files written by the programs in sim/ (colour, space, limits, and sim = pack.py).
   python figs.py SIMDIR OUTDIR
Symbols are those of the notes: lambda, a_k (sensitivity), s_1, s_2, R, G, alpha, beta, r, g, b (weights of the three lamps), m_7, m_8, w, n, theta."""
import base64, json, os, sys, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
SIM, OUT = sys.argv[1], sys.argv[2]; B, O, G, K, P, Y, RD = '#0b5fa5', '#c4470f', '#17845a', '#222222', '#7a4fa3', '#b8860b', '#c0392b'; J = lambda n: json.load(open(f'{SIM}/{n}.json'))
T = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../sim/table.json'))); W, C, H = np.array(T['wavelength']), np.array(T['cones']), np.array(T['matches'])
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'legend.frameon': False, 'legend.fontsize': 9.5, 'lines.linewidth': 1.6, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
PT = dict(mfc='white', mew=1.2, ms=5)


def frame(n, height, w=4.6, side='lll', **k):
    f, a = plt.subplots(n, 1, figsize=(w, height), squeeze=False, **k); a = a[:, 0]
    if n > 1:
        f.subplots_adjust(hspace=.30)
        for i, x in enumerate(a): x.text(.018 if side[i] == 'l' else .982, .955, f'({"abc"[i]})', transform=x.transAxes, va='top', ha='left' if side[i] == 'l' else 'right', fontsize=11.5, zorder=9)
    return f, a


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


def arrow(a, p, q, c, lw=2.2): a.annotate('', q, p, arrowprops=dict(arrowstyle='-|>', color=c, lw=lw, mutation_scale=17, shrinkA=0, shrinkB=0), zorder=6)


V, L, Z = J('space'), J('limits'), J('sim')
# ---- cones: (a) the three sensitivities, (b) long : middle, where the pure light with the ratio of a mixture is found
f, (a, b) = frame(2, 5.6, side='ll', sharex=True)
for k, (c, l) in enumerate(((RD, r'$a_1$ (long)'), (G, r'$a_2$ (middle)'), (B, r'$a_3$ (short)'))): a.plot(W, C[:, k], c=c, label=l)
a.set(ylabel=r'sensitivity $a_k(\lambda)$', xlim=(400, 700), ylim=(0, 1.28)); a.legend(ncol=3, loc='upper right', handlelength=1.1, columnspacing=.8); b.semilogy(W, C[:, 0] / C[:, 1], c=K)
for nm, r, c, l in ((580.5, 1.5, Y, r'$\mathbf{R}+\mathbf{G}$'), (592.4, 2, O, r'$2\mathbf{R}+\mathbf{G}$')): b.plot([400, nm], [r, r], c=c, lw=1, ls='--'); b.plot([nm, nm], [.3, r], c=c, lw=1, ls='--'); b.plot(nm, r, 'o', c=c, ms=6); b.text(450, r * (1.08 if r > 1.6 else .72), l, color=c, fontsize=11)
b.set(xlabel=r'wavelength $\lambda$ (nm)', ylabel=r'ratio $a_1/a_2$', ylim=(.3, 30)); save(f, 'cones')
# ---- plane: what lamps with alpha, beta >= 0 reach
f, (a,) = frame(1, 4.3); a.fill([0, 40, 40, 12.8], [0, 8, 16, 16], color=Y, alpha=.17, lw=0); a.text(9.9, 8.6, r'$\alpha\geq0,\ \beta\geq0$', color=Y, fontsize=12, bbox=dict(fc='#f1e9d6', ec='none', pad=1), zorder=5)
for i in (1, 2, 3): a.plot([5 * i, 5 * i + 12], [i, i + 15], c=G, lw=.7, alpha=.6); a.plot([4 * i, 4 * i + 25], [5 * i, 5 * i + 5], c=RD, lw=.7, alpha=.6)
arrow(a, (0, 0), (5, 1), RD); arrow(a, (0, 0), (4, 5), G); arrow(a, (0, 0), (14, 7), O); a.plot([5, 10, 14], [1, 2, 7], c=K, lw=1.2, ls=':'); a.text(4.6, .12, r'$\mathbf{R}$', color=RD, fontsize=13); a.text(3.0, 4.9, r'$\mathbf{G}$', color=G, fontsize=13); a.text(13.2, 7.5, r'$2\mathbf{R}+\mathbf{G}$', color=O, fontsize=12)
arrow(a, (0, 0), (3, 9), B); a.text(1.0, 9.5, r'$-\mathbf{R}+2\mathbf{G}$', color=B, fontsize=12); a.set(xlabel=r'answer of the long cone $s_1$', ylabel=r'answer of the middle cone $s_2$', xlim=(0, 18), ylim=(0, 12)); save(f, 'plane')
# ---- match: weights of three lamps for every pure light, measured with people
f, (a,) = frame(1, 3.3); a.axhline(0, c=K, lw=.7); a.fill_between(W, H[:, 0], 0, where=H[:, 0] < 0, color=RD, alpha=.25, lw=0)
for k, (c, l) in enumerate(((RD, r'$r$ (700 nm)'), (G, r'$g$ (546.1 nm)'), (B, r'$b$ (435.8 nm)'))): a.plot(W, H[:, k], c=c, label=l)
a.plot([500] * 3, H[list(W).index(500)], c=K, marker='o', ls='', **PT); a.set(xlabel=r'wavelength $\lambda$ of the pure light (nm)', ylabel='weight of the lamp', xlim=(400, 700), ylim=(-.12, .4)); a.legend(loc='upper right'); save(f, 'match')
# ---- ghosts: (a) the two averages, (b) the weights
g = lambda s: np.frombuffer(base64.b64decode(s), np.uint8).reshape(28, 28); f, (a, b) = frame(2, 6.3, w=3.9, side='ll'); im = a.imshow(np.hstack([g(Z['mean'][7]), g(Z['mean'][8])]) / 255, cmap='gray_r', vmin=0, vmax=1, extent=(0, 56, 28, 0), aspect='auto'); a.axvline(28, c=K, lw=.8)
a.text(26, 25.5, r'$\mathbf{m}_7$', color=B, ha='right', fontsize=13); a.text(54, 25.5, r'$\mathbf{m}_8$', color=O, ha='right', fontsize=13); a.set(xticks=[], yticks=[0, 14, 28], ylabel='row'); f.colorbar(im, ax=a, pad=.02, label='ink'); w = (g(Z['w']).astype(float) - 128) / 127 * Z['wrange']
im = b.imshow(w, cmap='RdBu', vmin=-Z['wrange'], vmax=Z['wrange'], extent=(0, 28, 28, 0), aspect='auto'); b.set(xlabel='column', ylabel='row', xticks=[0, 7, 14, 21, 28], yticks=[0, 14, 28]); f.colorbar(im, ax=b, pad=.02, label=r'weight $w_i$'); f.subplots_adjust(hspace=.12); [x.minorticks_off() for x in (a, b)]; save(f, 'ghosts')
# ---- shift: right answers against the shift
f, (a,) = frame(1, 3.3); a.plot(*zip(*L['centred']), marker='s', c=G, label='each picture centred first', **PT); a.plot(*zip(*L['moved']), marker='o', c=RD, label='cells as they are', **PT); a.axhline(10, c=K, lw=1, ls='--'); a.text(.15, 12.5, 'guessing', fontsize=9.5)
a.set(xlabel='shift to the right (cells)', ylabel='right answers (%)', xlim=(0, 8), ylim=(0, 100)); a.legend(loc=(.42, .50)); save(f, 'shift')
# ---- angles: (a) distribution, (b) mean of cos^2 against 1/n
f, (a, b) = frame(2, 5.8, side='lr'); x = np.arange(1.5, 180, 3)
for n, c in (('2', K), ('3', P), ('10', G), ('100', B), ('784', RD)): h = np.array(V[n]['hist'], float); a.step(x, h / h.sum() / 3, where='mid', c=c, label=f'$n={n}$')
a.set(xlabel=r'angle $\theta$ between two random vectors (degrees)', ylabel='probability per degree', xlim=(0, 180), ylim=(0, .2), xticks=[0, 45, 90, 135, 180]); a.legend(loc='upper right'); n = [2, 3, 10, 100, 784]; b.loglog([1.5, 1500], [1 / 1.5, 1 / 1500], c=K, label=r'$1/n$'); b.loglog(n, [V[str(k)]['mean_cos2_times_n'] / k for k in n], marker='o', c=RD, ls='', label='random pairs', **PT)
b.set(xlabel=r'dimension $n$', ylabel=r'mean of $\cos^2\theta$', xlim=(1.5, 1500), ylim=(5e-4, 1)); b.legend(loc='lower left'); f.subplots_adjust(hspace=.32); save(f, 'angles')
print('figures: cones, plane, match, ghosts, shift, angles')
