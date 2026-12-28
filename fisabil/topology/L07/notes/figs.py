"""figs.py: all figures of the notes of Lecture 7, drawn from the files written by the programs in sim/ (boxes, tiles, seam, source, price).
   python figs.py SIMDIR OUTDIR
Symbols are those of the notes: k_x, k_y, F (Berry curvature), gamma_tile, Delta k, C, chi, w, delta, Delta, g_xx, g_yy, r, a, b (the two hands)."""
import sys, json, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
SIM, OUT = sys.argv[1], sys.argv[2]; B, O, G, K, P, R = '#0b5fa5', '#c4470f', '#17845a', '#222222', '#7a4fa3', '#b3123a'; J = lambda n: json.load(open(f'{SIM}/{n}.json')); pi = np.pi
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'legend.frameon': False, 'legend.fontsize': 9.5, 'lines.linewidth': 1.5, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
PT = dict(ls='', mfc='white', mew=1.2, ms=5); TILE = r'\gamma_{□}'; CF = r'\mathcal{F}'


def frame(n, height, w=4.6, side='lll', **k):
    f, a = plt.subplots(n, 1, figsize=(w, height), squeeze=False, **k); a = a[:, 0]
    if n > 1:
        f.subplots_adjust(hspace=.30)
        for i, x in enumerate(a): x.text(.018 if side[i] == 'l' else .982, .955, f'({"abcd"[i]})', transform=x.transAxes, va='top', ha='left' if side[i] == 'l' else 'right', fontsize=11.5, zorder=9)
    return f, a


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


def steps(x, y, a, **k):
    """a whole number that jumps: level pieces, broken at every jump"""
    j = np.nonzero(np.diff(np.round(y)))[0]; c = np.r_[-1, j, len(x) - 1]; lab = k.pop('label', None)
    for i in range(len(c) - 1): l = x[0] if i == 0 else (x[c[i]] + x[c[i] + 1]) / 2; r = x[-1] if i == len(c) - 2 else (x[c[i + 1]] + x[c[i + 1] + 1]) / 2; a.plot([l, r], [round(y[c[i] + 1])] * 2, label=lab if i == 0 else None, **k)


# 1. closed boxes: every corner as it likes, the sum fixed
q = J('boxes'); f, (a,) = frame(1, 3.6); D, W = np.array(q['dents'])[:60], np.array(q['rings'])[:30]
for z, x0, c, m, s in ((D, 1, B, 'no hole', 720), (W, 61, O, 'one hole', 0)): x = x0 + np.arange(len(z)); a.vlines(x, z[:, 0], z[:, 1], color='#9aa7ad', lw=1.6, label='single corners' if s else None); a.plot([x[0] - .5, x[-1] + .5], [s, s], c=G, lw=1.3); a.plot(x[::2], z[::2, 2], 'o' if s else 's', c=c, label='sum, ' + m, **PT)
a.set(xlabel='number of the solid', ylabel='missing angle (degrees)', xlim=(0, 91), ylim=(-680, 900), yticks=[-360, 0, 360, 720]); a.yaxis.set_minor_locator(plt.NullLocator()); a.legend(loc='lower right', ncol=1); save(f, 'boxes')

# 2. one tile that shrinks; few tiles and many
q = J('tiles'); f, (a, b) = frame(2, 7.0, side='rr'); h = q['halves']; z = np.array(h['points']); a.axhline(h['formula'], c=G, lw=1.3, label=f'${CF}$'); a.semilogx(z[:, 0], z[:, 1], 'o', c=B, label=rf'${TILE}/\Delta k^2$', **PT); a.set(xlabel=r'$\Delta k$', ylabel=rf'${TILE}/\Delta k^2$', xlim=(.009, 2.2), ylim=(0, 3)); a.legend(loc='lower left')
z = np.array(q['coarse']['1.0']); b.axhline(1, c=G, lw=1.3); b.plot(z[:, 0], z[:, 2], 's', c=O, label=rf'$\sum{CF}\,\Delta k^2/2\pi$', **PT); b.plot(z[:, 0], z[:, 1], 'o', c=B, label=rf'$\sum{TILE}/2\pi$', **PT); b.set(xlabel=r'tiles on one side, $L$', ylabel='sum (turns)', xlim=(2, 25), ylim=(.62, 1.62)); b.legend(loc='upper center'); save(f, 'tile')

# 3. the page of momentum of the crystal of 2023: curvature, and the line on which the gap is narrow
M = np.array(q['map']); n = len(M); c = 2 * pi * np.arange(n + 1) / n; f, (a,) = frame(1, 4.0, w=4.8); im = a.pcolormesh(c, c, M.T, cmap='Blues_r', vmin=M.min(), vmax=0, rasterized=True)
u = np.linspace(0, 2 * pi, 500); X, Y = np.meshgrid(u, u, indexing='ij'); a.contour(X, Y, -.1 + .18 * (np.cos(X) + np.cos(Y)), [0], colors=O, linewidths=1.4, linestyles='--')
a.set(xlabel=r'$k_x$', ylabel=r'$k_y$', aspect='equal', xticks=[0, pi, 2 * pi], yticks=[0, pi, 2 * pi], xticklabels=['0', r'$\pi$', r'$2\pi$'], yticklabels=['0', r'$\pi$', r'$2\pi$']); a.text(1.02, .72, r'$d_z=0$', color=O, ha='center', va='center', fontsize=12); a.plot([pi], [pi], 'o', c=K, ms=4); a.text(pi + .14, pi, r'$\Gamma$', va='center', fontsize=13); a.text(.16, .22, r'$\mathrm{M}$', fontsize=13); a.xaxis.set_minor_locator(plt.NullLocator()); a.yaxis.set_minor_locator(plt.NullLocator()); g = f.colorbar(im, ax=a, pad=.03, shrink=.92); g.set_label(f'${CF}$'); g.ax.minorticks_off(); save(f, 'map')

# 4. crystals by dice: the number of every level from the tiles, against the curvature from the formula with the gaps
q = J('tiles')['dice']; f, (a, b) = frame(2, 7.0); g = np.array([-4.6, 4.6]); a.plot(g, g, c=G, lw=1.3)
for l, c, m in ((2, B, 'o'), (3, O, 's'), (4, P, '^')): z = np.array([(x, y) for d in q if d['levels'] == l for x, y in zip(d['f'], d['C'])]); a.plot(z[:, 0], z[:, 1], m, c=c, label=f'{l} levels', **PT)
a.set(xlabel=rf'$\int\!\!\int {CF}\,dk_x\,dk_y/2\pi$', ylabel=rf'$\sum{TILE}/2\pi$', xlim=g, ylim=g, xticks=range(-4, 5, 2), yticks=range(-4, 5, 2)); a.legend(loc='lower right'); e = np.arange(-4.5, 5.5); below = np.zeros(9)
for l, c in ((2, B), (3, O), (4, P)): v = np.round(np.concatenate([d['C'] for d in q if d['levels'] == l])); h = np.histogram(v, e)[0]; b.bar(np.arange(-4, 5), h, .74, bottom=below, color=c, alpha=.85, label=f'{l} levels'); below = below + h
b.set(xlabel=r'$C$', ylabel='number of levels', xlim=(-4.6, 4.6), ylim=(0, 1.08 * below.max()), xticks=range(-4, 5)); b.xaxis.set_minor_locator(plt.NullLocator()); b.legend(loc='upper right'); save(f, 'dice')

# 5. two rules for the zero of the clock, their whirls, and the angle between the clocks along the seam
q = J('seam'); f, ax = plt.subplots(3, 1, figsize=(4.6, 12.6), gridspec_kw=dict(height_ratios=[1, 1, .62], hspace=.24)); ph, up = np.array(q['phase']), np.array(q['up']); n = len(ph); s = n // 4; k = 2 * pi * np.arange(n) / n - pi / 2; ro = lambda z: np.roll(z, (s, s), (0, 1)); ph, up = ro(ph), ro(up); t = slice(0, None, 6); X, Y = np.meshgrid(k[t], k[t], indexing='ij')
u = np.linspace(-pi / 2, 1.5 * pi, 400); U, V = np.meshgrid(u, u, indexing='ij')
for a, size, w, col, z, lab in ((ax[0], np.sqrt(1 - up), ph, B, q['picture']['a'], '(a)'), (ax[1], np.sqrt(up), -ph, O, q['picture']['b'], '(b)')):
    s_, w_ = size[t, t], w[t, t]; a.quiver(X, Y, -s_ * np.sin(w_), s_ * np.cos(w_), color=col, pivot='mid', scale=21, width=.0048, headwidth=4, headlength=5, headaxislength=4.4); a.contour(U, V, -.1 + .18 * (np.cos(U) + np.cos(V)), [0], colors=P, linewidths=1.4, linestyles='--')
    for x, y, d in z: x, y = [(v + pi / 2 + .05) % (2 * pi) - pi / 2 - .05 for v in (x, y)]; x, y = round(x / pi) * pi, round(y / pi) * pi; a.plot(x, y, 'o', ms=23, mfc='none', mec=R, mew=1.5); a.text(x + .42, y + .36, ('%+d' % d).replace('-', '\u2212'), color=R, fontsize=12, ha='left', va='bottom', bbox=dict(fc='white', ec='none', pad=.8, alpha=.85))
    a.set(xlabel=r'$k_x$', ylabel=r'$k_y$', xlim=(-pi / 2, 1.5 * pi), ylim=(-pi / 2, 1.5 * pi), aspect='equal', xticks=[0, pi], yticks=[0, pi], xticklabels=['0', r'$\pi$'], yticklabels=['0', r'$\pi$']); a.xaxis.set_minor_locator(plt.NullLocator()); a.yaxis.set_minor_locator(plt.NullLocator()); a.text(.02, .975, lab, transform=a.transAxes, va='top', fontsize=11.5, bbox=dict(fc='white', ec='none', pad=1.2), zorder=9)
c = ax[2]; z = q['seam']; c.plot([0, 2 * pi], [0, -1], c=G, lw=1.1, ls=':'); c.plot(z['angle'], np.array(z['chi']) / 2 / pi, c=P); c.set(xlabel='angle round the seam', ylabel=r'$\chi/2\pi$', xlim=(0, 2 * pi), ylim=(-1.1, .1), xticks=[0, pi, 2 * pi], xticklabels=['0', r'$\pi$', r'$2\pi$'], yticks=[-1, -.5, 0]); c.xaxis.set_minor_locator(plt.NullLocator()); c.text(.982, .955, '(c)', transform=c.transAxes, va='top', ha='right', fontsize=11.5); save(f, 'whirls')

# 6. the source: the number of a sheet against the knob, the gap, the sideways push
q = J('source'); f, (a, b, c) = frame(3, 9.8, side='lrr'); z = q['knob']['ours']; D, C, g = (np.array(z[k]) for k in ('delta', 'C', 'gap')); S = [(-4, -1), (0, 2), (4, -1)]; X = np.linspace(-6, 6, 1201); steps(X, sum(s * (X > d) for d, s in S) + 0., a, c=G, lw=1.5, label='sources above and below'); a.plot(D[::6], C[::6], 'o', c=B, label=rf'$\sum{TILE}/2\pi$', **PT)
a.set(xlabel=r'$\delta$', ylabel=r'$C$', xlim=(-6, 6), ylim=(-1.35, 2.1), xticks=range(-6, 7, 2), yticks=[-1, 0, 1]); a.yaxis.set_minor_locator(plt.NullLocator()); a.legend(loc='upper right')
b.plot(X, 2 * np.min([abs(X / 2 + 2), abs(X / 2), abs(X / 2 - 2)], 0), c=G, lw=1.3, label=r'$2\,|\mathbf{d}|$ at $\sin k_x=\sin k_y=0$'); b.plot(D[::6], g[::6], 'o', c=O, label='smallest gap on a net', **PT); b.set(xlabel=r'$\delta$', ylabel=r'$\Delta$', xlim=(-6, 6), ylim=(0, 3), xticks=range(-6, 7, 2)); b.legend(loc='upper left')
z = q['push']['0']; x, F, u = np.array(z['kx']) % (2 * pi), np.array(z['F']), np.array(z['push']); j = int(np.argmax(F.max(0))); o = np.argsort(x); c.plot(x[o], F[o, j], c=G, lw=1.3, label=f'${CF}$'); c.plot(x[o][::4], u[o, j][::4], 'o', c=B, label="push / $\\hbar\\dot k_x$, Schrödinger's equation", **PT); c.set(xlabel=r'$k_x$', ylabel=f'${CF}$', xlim=(0, 2 * pi), ylim=(-1.2, 8.2), xticks=[0, pi, 2 * pi], xticklabels=['0', r'$\pi$', r'$2\pi$']); c.xaxis.set_minor_locator(plt.NullLocator()); c.legend(loc='upper center'); save(f, 'source')

# 7. what the number requires: metric against number, the empty disc, the ceiling of the gap
q = J('price'); f, (a, b, c) = frame(3, 9.8, side='rrr'); z = np.array(q['bound']); rng = np.random.default_rng(1); g = np.array([0, 3.6])
for l, d, m in ((2, B, 'o'), (3, O, 's'), (4, P, '^')): w = z[z[:, 0] == l]; a.plot(abs(w[:, 2]) + rng.uniform(-.16, .16, len(w)), w[:, 3], m, c=d, label=f'{l} levels', **{**PT, 'ms': 4.4})
a.plot(g, g, c=G, lw=1.4); a.set(xlabel=r'$|C|$', ylabel=r'$\int\!\!\int(g_{xx}+g_{yy})\,dk_x\,dk_y/2\pi$', xlim=(-.3, 3.4), ylim=(0, 13.5), xticks=[0, 1, 2, 3]); a.xaxis.set_minor_locator(plt.NullLocator()); a.legend(loc='upper right', bbox_to_anchor=(1.0, .92))
r = q['room']; l = np.array(q['line'])
for m in (l[:, 0] < 3.99, l[:, 0] > 4.01): b.plot(l[m, 0], l[m, 1], c=G, lw=1.3, label=r'$\int\!\!\int(g_{xx}+g_{yy})\,dk_x\,dk_y/2\pi$' if m[0] else None)
b.plot([float(d) for d in r], [v['disc'] for v in r.values()], 'o', c=B, label=r'$\pi\langle r^2\rangle$ from the electrons', **PT); b.plot([0, 4], [1, 1], c=R, lw=1.4, ls='--', label=r'$|C|$'); b.plot([4, 8.4], [0, 0], c=R, lw=1.4, ls='--'); b.axvline(4, c='#9aa7ad', lw=.9, ls=':'); b.set(xlabel=r'$\delta$', ylabel=r'area of the hole (cells)', xlim=(0, 8.4), ylim=(-.12, 2.9)); b.legend(loc='upper right', bbox_to_anchor=(.94, 1.0))
z = np.array(q['ceiling']); c.axhline(1, c=G, lw=1.4); c.plot(z[:, 0], z[:, 1], 'o', c=B, **{**PT, 'ms': 4.4}); c.plot(0, 1, '*', c=O, ms=13, clip_on=False, zorder=8, label='no crystal, field alone'); c.set(xlabel=r'strength of the crystal ($\hbar\omega_c$)', ylabel='gap / ceiling', xlim=(0, 1.25), ylim=(0, 1.12)); c.legend(loc='lower left'); save(f, 'price')
print('figures:', ', '.join(('boxes', 'tile', 'map', 'dice', 'whirls', 'source', 'price')))
