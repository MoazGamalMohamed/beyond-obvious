"""figs.py: all figures of the notes of Lecture 16, drawn from the files written by the programs in sim/ (fountain, map, push, street, shake).
   python figs.py SIMDIR OUTDIR
Symbols are those of the notes: b (length of a bridge), t (strength of a bridge), t' (strength of a shortcut), phi (turn of the clock on a shortcut along its arrow), m (the first atom is raised by m, the second lowered by m),
K, K' (the two tips), m_K, m_K' (masses at the tips), C (Chern number of the lower band), F (curvature), k_x, k_y (momentum over hbar), B_1 (strength of the fountain), beta = e B_1 b^2 / hbar, V_d (difference of the two hollows),
epsilon = hbar^2 / 2 M b^2 (unit of energy of the full equation), theta (angle of one trip round the tube, 2 pi for one flux quantum), E (energy), r (radius of the hole), W (length of the turning arrow), hbar omega (energy of one photon),
delta k (radius of the small circle of the momentum), m_0 (the mass that the turning alone gives to a tip)."""
import sys, json, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from matplotlib.colors import ListedColormap, LinearSegmentedColormap
SIM, OUT = sys.argv[1], sys.argv[2]; B, O, G, K, P, S = '#0b5fa5', '#c4470f', '#17845a', '#222222', '#7a4fa3', '#8a9299'; Y = '#a8761a'; J = lambda n: json.load(open(f'{SIM}/{n}.json')); pi = np.pi; R3 = np.sqrt(3); PLUS, MINUS = '#f3deb0', '#cadff3'
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'legend.frameon': False, 'legend.fontsize': 9.5, 'lines.linewidth': 1.5, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
PT = dict(ls='', mfc='white', mew=1.2, ms=5); TILE = ListedColormap([MINUS, 'white', PLUS])


def frame(n, height, w=4.6, gap=.30, **k):
    f, a = plt.subplots(n, 1, figsize=(w, height), squeeze=False, **k); f.subplots_adjust(hspace=gap); return f, a[:, 0]


def mark(a, low=(), right=(), box=()):
    for i, x in enumerate(a): x.text(.982 if i in right else .018, .045 if i in low else .955, f'({"abcd"[i]})', transform=x.transAxes, va='bottom' if i in low else 'top', ha='right' if i in right else 'left', fontsize=11.5, zorder=9, **(dict(bbox=dict(fc='white', ec='none', pad=1.2, alpha=.85)) if i in box else {}))


def save(f, name): f.savefig(f'{OUT}/{name}.pdf', dpi=400); f.savefig(f'{OUT}/{name}.png', dpi=200); plt.close(f)


o, q, u, s, h = (J(n) for n in ('fountain', 'map', 'push', 'street', 'shake'))
VIO = LinearSegmentedColormap.from_list('v', ['#2f7f74', '#8fc4bb', '#f7f6fa', '#b9a2dc', '#6a3fa8']); DIV = LinearSegmentedColormap.from_list('d', ['#0b4f8f', '#6fa8d8', '#f7f7f7', '#e8a56a', '#b23c06'])

# ---- 1: the sheet, the field of the fountain and the shortcuts
f, a = frame(1, 4.35, 5.2); a = a[0]; A1, A2 = R3 * np.array([.5, R3 / 2]), R3 * np.array([-.5, R3 / 2]); g = 2 * pi * np.linalg.inv(np.stack([A1, A2])).T; g = np.array([g[0], g[1], -g[0] - g[1]]); X, Y_ = np.meshgrid(np.linspace(-2.75, 2.75, 500), np.linspace(-2.05, 2.05, 380)); r = np.stack([X, Y_], -1); z = np.cos(r @ g.T).sum(-1)
c = a.contourf(X, Y_, z, np.linspace(-3, 3, 25), cmap=VIO); a.contour(X, Y_, z, [0], colors='#55606a', linewidths=.6, linestyles=':'); first, second = [], []
for i in range(-4, 5):
    for j in range(-4, 5): p = i * A1 + j * A2; first.append(p + [0, 1.]); second.append(p + [0, -1.])                                  # the middle of a cell is the origin: a first atom one bridge above it, a second atom one bridge below it
first, second = np.array(first), np.array(second)
for p in second:
    for d in ((0, -1.), (R3 / 2, .5), (-R3 / 2, .5)): a.plot([p[0], p[0] + d[0]], [p[1], p[1] + d[1]], c='#39434b', lw=1.3, zorder=3)
arrow = lambda p, d, col: a.annotate('', p + .86 * np.array(d), p + .14 * np.array(d), arrowprops=dict(arrowstyle='-|>', color=col, lw=1.9, mutation_scale=13), zorder=6)
cells = np.array([[-R3, 0.], [0., 0.]]);                                                                                          # two neighbouring cells: first atoms in the left one, second atoms in the middle one
a.set(xlim=(-2.75, 2.75), ylim=(-2.05, 2.05), xlabel=r'$x/b$', ylabel=r'$y/b$', aspect='equal')
for cc, ang, col in ((cells[0], (90, 210, 330), K), (cells[1], (-90, 30, 150), O)):
    v = [cc + np.array([np.cos(np.radians(w)), np.sin(np.radians(w))]) for w in ang]
    for i in range(3): arrow(v[i], v[(i + 1) % 3] - v[i], col)
a.plot(*first.T, 'o', c=K, mfc='white', ms=8, mew=1.3, zorder=5, ls=''); a.plot(*second.T, 'o', c=O, mfc='#f6b48f', ms=8, mew=1.3, zorder=5, ls=''); lab = dict(fontsize=11.5, ha='center', va='center', bbox=dict(fc='white', ec='none', pad=.8, alpha=.85), zorder=8)

a.text(-R3, -.02, r'$\varphi$', **lab); a.text(0, -.02, r'$\varphi$', **lab); f.colorbar(c, ax=a, pad=.02, shrink=.92, ticks=[-3, -1.5, 0, 1.5, 3], label=r'$B/B_1$'); save(f, 'setup')

# ---- 2: the full equation, no bridges in it
f, a = frame(2, 6.6, gap=.34); M = np.array(o['mass']); tt = o['t']; w = np.linspace(0, 8, 200); ph = o['short'][0] * w
for sg, col, lab, mk, i in ((1, O, r'$m_{\mathbf{K}}$', 'o', 1), (-1, P, r"$m_{\mathbf{K}'}$", 's', 2)): a[0].plot(w, sg * 3 * R3 * o['t2'] * np.sin(ph) / tt, c=col, label=rf"${'' if sg > 0 else '-'}3\sqrt{{3}}\,t'\sin\varphi$"); a[0].plot(M[:, 0], M[:, i] / tt, mk, c=col, **PT, label=lab)
a[0].axhline(0, c=S, lw=.6); a[0].set(xlim=(0, 8.2), ylim=(-.52, .52), xlabel=r'$\beta=eB_1b^2/\hbar$', ylabel=r'mass $/\,t$'); a[0].legend(loc='center', bbox_to_anchor=(.565, .5), ncol=2, columnspacing=1.0, handlelength=1.4, handletextpad=.4)
Z = np.array(o['map']); b, W = np.unique(Z[:, 0]), np.unique(Z[:, 1]); C = np.round(Z[:, 2]).reshape(len(b), len(W)).T; shut = ((Z[:, 4] == 0) | (Z[:, 5] == 0)).reshape(len(b), len(W)).T; a[1].pcolormesh(b, W, np.where(shut, np.nan, C), cmap=TILE, vmin=-1, vmax=1, shading='nearest'); a[1].pcolormesh(b, W, np.where(shut, 1., np.nan), cmap=ListedColormap([S]), shading='nearest'); E = np.array(sorted(o['border'])); N, Q = E[E[:, 0] < 0], E[E[:, 0] > 0]
for D in (N, Q):
    for sg in (1, -1): a[1].plot(D[:, 0], sg * np.abs(D[:, 1]), 'o', c=K, **{**PT, 'ms': 4.2}, label='one tip closes' if D is N and sg > 0 else None)
for x, y, v in ((2.0, 0, '-1'), (-2.0, 0, '+1'), (0, .23, '0'), (0, -.23, '0')): a[1].text(x, y, rf'$C={v}$', ha='center', va='center')
a[1].set(xlim=(-3.2, 3.2), ylim=(-.32, .32), xlabel=r'$\beta=eB_1b^2/\hbar$', ylabel=r'$V_{\mathrm{d}}/\epsilon$'); a[1].legend(loc='center', handletextpad=.0, borderpad=.1, bbox_to_anchor=(.19, .30)); mark(a, box=(1,)); save(f, 'fountain')

# ---- 3: where the two halves live
f, a = frame(2, 7.6, 4.7, gap=.24); ext = (-3.2, 3.2, -3.2, 3.2); hexa = 4 * pi / (3 * R3) * np.array([[np.cos(w), np.sin(w)] for w in np.radians(range(0, 361, 60))])
for x, n in zip(a, ('mass', 'shortcut')):
    z = np.array(q['picture'][n]).T; im = x.imshow(z, origin='lower', extent=ext, cmap=DIV, vmin=-8, vmax=8, interpolation='bilinear', aspect='equal'); x.plot(*hexa.T, c=K, lw=1., ls=(0, (4, 2.4))); f.colorbar(im, ax=x, pad=.02, shrink=.92, label=r'$\mathcal{F}/b^2$'); x.set(xlabel=r'$k_xb$', ylabel=r'$k_yb$', xticks=[-2, 0, 2], yticks=[-2, 0, 2])
    x.text(hexa[0, 0] + .28, .50, r'$\mathbf{K}$', va='center', ha='center', fontsize=12); x.text(-hexa[0, 0] - .24, .50, r"$\mathbf{K}'$", va='center', ha='center', fontsize=12)
mark(a, box=(0, 1)); save(f, 'curvature')

# ---- 4: the map of Haldane
f, a = frame(1, 4.0, 5.0); a = a[0]; D = q['map']; a.pcolormesh(np.array(D['phi']) / pi, D['m'], np.array(D['C']), cmap=TILE, vmin=-1, vmax=1, shading='nearest'); w = np.linspace(-1, 1, 400); [a.plot(w, sg * 3 * R3 * np.abs(np.sin(pi * w)), c=K, label=r"$|m|=3\sqrt{3}\,t'\,|\sin\varphi|$" if sg > 0 else None) for sg in (1, -1)]
E = np.array(q['border']); a.plot(E[:, 0] / pi, E[:, 1], 'o', c=B, **{**PT, 'ms': 4.4}, label='bisection between two sums'); [a.text(x, y, rf'$C={v}$', ha='center', va='center', fontsize=13) for x, y, v in ((.5, 0, '+1'), (-.5, 0, '-1'), (0, 3.7, '0'), (0, -4.4, '0'))]
a.set(xlim=(-1, 1), ylim=(-8, 8), xlabel=r'$\varphi/\pi$', ylabel=r"$m/t'$"); a.legend(loc='upper center', ncol=1, bbox_to_anchor=(.5, 1.0), labelspacing=.15); save(f, 'phases')

# ---- 5: the push round the tube
f, a = frame(3, 8.4, gap=.36)
for r, col, ls in zip(u['film'], (Y, S, B), ('-', (0, (5, 2.2)), '-.')): w = np.array(r['count']); a[0].plot(w[:, 0], w[:, 1], c=col, ls=ls, lw=1.9, label=rf"$C={round(r['end']):+d}$" if round(r['end']) else '$C=0$')
a[0].set(xlim=(0, 1), ylim=(-1.15, 1.15), xlabel=r'$\theta/2\pi$', ylabel='electrons that crossed'); [a[0].axhline(v, c=S, lw=.6, ls=':') for v in (-1, 0, 1)]; a[0].legend(loc='upper left', bbox_to_anchor=(.07, 1.03), labelspacing=.2)
w = np.array(u['stairs']); a[1].plot([-2, -1, -1, 1, 1, 2], [0, 0, 1, 1, 0, 0], c=K, lw=1.2, label=r"$\frac{1}{2}(\mathrm{sgn}\,m_{\mathbf{K}}-\mathrm{sgn}\,m_{\mathbf{K}'})$"); a[1].plot(w[:, 0], w[:, 1], 'o', c=O, **PT, label='tube'); a[1].set(xlim=(-1.8, 1.8), ylim=(-.15, 1.45), xlabel=r"$m\,/\,3\sqrt{3}\,t'$ at $\varphi=90^\circ$", ylabel='electrons per turn'); a[1].legend(loc='upper center', ncol=2, handlelength=1.6)
w = np.array(u['angle']); a[2].plot([-1, 0, 0, 1], [-1, -1, 1, 1], c=K, lw=1.2); a[2].plot(w[:, 0] / pi, w[:, 1], 'o', c=O, **PT); a[2].set(xlim=(-1, 1), ylim=(-1.4, 1.4), xlabel=r'$\varphi/\pi$ at $m=0$', ylabel='electrons per turn'); a[2].axhline(0, c=S, lw=.6); mark(a); save(f, 'push')

# ---- 6: one street on every border, two on a seam
f, a = frame(2, 7.0, gap=.32)
for x, r, lim, two in ((a[0], s['bands'][0], .62, 0), (a[1], s['seam'], .42, 1)):
    H = r['height']; T = np.array([(kx, e, y) for kx, es, ys in r['rec'] for e, y in zip(es, ys)]); kx = T[:, 0] * R3 / pi; low, up = ((T[:, 2] < .22 * H), (T[:, 2] > .78 * H)) if not two else ((np.abs(T[:, 2] / H - .25) < .10), (np.abs(T[:, 2] / H - .75) < .10)); inn = np.abs(T[:, 1]) < (3 * R3 * .1 * .985 if not two else .41); e = T[:, 1]
    
    if not two: x.plot(kx[~(inn & (low | up))], e[~(inn & (low | up))], '.', c=S, ms=1.6, rasterized=True)
    for k, col, lab in ((low, B, 'lower border' if not two else 'lower seam'), (up, O, 'upper border' if not two else 'upper seam')): x.plot(kx[k & inn], e[k & inn], '.', c=col, ms=3.2, label=lab, rasterized=False)
    x.axhline(0, c=S, lw=.6); x.set(xlim=(0, 2), ylim=(-lim, lim if not two else .56), xlabel=r'$\sqrt{3}\,k_xb/\pi$', ylabel=r'$E/t$'); x.legend(loc='upper left' if not two else 'upper center', markerscale=2.6, handletextpad=.1, bbox_to_anchor=(.02, .90) if not two else (.5, 1.0), ncol=1 if not two else 2)
mark(a, box=(0, 1)); save(f, 'street')

# ---- 7: no way back
f, a = frame(2, 6.6, gap=.34); r = s['walk'][0]; pic = np.array(r['pic'], float) / 255; n = len(pic) - 1; box = r['box']; pick = [round(65 * i / r['T'] * n) for i in range(8)]; a[0].imshow(np.max([pic[i] / pic[i].max() for i in pick], 0) ** 1.3, origin='lower', extent=box, cmap=LinearSegmentedColormap.from_list('w', ['white', '#f0c95c', '#b26a00', '#5e3200']), aspect='equal', interpolation='bilinear')
gx, gy = np.meshgrid(np.linspace(box[0], box[1], pic.shape[2]), np.linspace(box[2], box[3], pic.shape[1]))
for i in pick: w = pic[i] ** 2; cx, cy = (gx * w).sum() / w.sum(), (gy * w).sum() / w.sum(); a[0].text(cx + (52 - cx) * .20, cy + (box[3] / 2 - cy) * .30, f"{65 * pick.index(i)}", ha='center', va='center', fontsize=10.5)
X, Y1, rad = r['hole']; w = np.linspace(pi, 2 * pi, 60); X0, X1 = box[0] + 1, box[1] - 1; a[0].plot(np.r_[X0, X - rad, X + rad * np.cos(w), X + rad, X1, X1, X0, X0], np.r_[Y1, Y1, Y1 + rad * np.sin(w), Y1, Y1, 0, 0, Y1], c=K, lw=1.1); a[0].set(xlabel=r'$x/b$', ylabel=r'$y/b$', xlim=(box[0] - 3, box[1] + 3), ylim=(box[2] - 3, box[3] + 3)); R = s['rough']
for kind, col, mk, lab in ((1, P, 's', "Lecture 15: two edge channels"), (0, Y, 'o', 'Haldane: one edge channel')): w = np.array(sorted((r['r'], r['back']) for r in R if r['kind'] == kind)); a[1].plot(w[:, 0], w[:, 1], mk, c=col, **{**PT, 'ls': ':'}, label=lab, clip_on=False, zorder=5)
a[1].set(xlim=(0, 5.2), ylim=(-.06, 1.12), xlabel=r'$r/b$', ylabel='fraction reflected'); a[1].legend(loc='center right', bbox_to_anchor=(1.0, .42)); mark(a[1:]); a[1].texts[0].set_text('(b)'); a[0].text(X, 60, '(a)', ha='center', va='center', fontsize=11.5); save(f, 'rough')

# ---- 8: shaking to and fro, and round
f, a = frame(2, 5.9, gap=.12, sharex=True)
for x, how in zip(a, ('line', 'left')):
    w = [r for r in h['tips'] if r[0] == how]; X = [r[1] for r in w]
    for i, col, mk, lab, ls in ((2, O, 'o', r'gap at $\mathbf{K}$', '-'), (3, P, 's', r"gap at $\mathbf{K}'$", (0, (5, 2.2)))): x.plot(X, [r[i] for r in w], c=col, ls=ls, lw=1.1); x.plot(X, [r[i] for r in w], mk, c=col, **{**PT, 'ms': 4.6 if i == 2 else 3.2}, label=lab, zorder=5 + i)
    x.set(ylabel=r'gap $/\,t$', ylim=(0, 1.42 if how == 'left' else 1.02), xlim=(-2, 2))
a[1].axvspan(-1, 1, color=MINUS, zorder=0); [a[1].text(v, 1.22, rf'$C={n}$', ha='center', va='center') for v, n in ((0, '-1'), (-1.5, '0'), (1.5, '0'))]; a[0].text(0, .86, r'$C=0$ on both sides', ha='center', va='center'); a[1].set(xlabel=r'$m/m_0$'); a[0].legend(loc='lower left', bbox_to_anchor=(.0, .0), handletextpad=.2); mark(a); save(f, 'shake')

# ---- 9: the mass that comes from turning
f, a = frame(2, 6.2, gap=.36); w = np.array(h['curve']); a[0].plot(w[:, 0], -w[:, 3], c=K, label=r"$\mp 3\sqrt{3}\,t'$"); a[0].plot(w[:, 0], w[:, 3], c=K); a[0].plot(w[:, 0], w[:, 1], 'o', c=O, **PT, label=r'$m_{\mathbf{K}}$', clip_on=False); a[0].plot(w[:, 0], w[:, 2], 's', c=P, **PT, label=r"$m_{\mathbf{K}'}$", clip_on=False)
a[0].axhline(0, c=S, lw=.6); a[0].set(xlim=(0, 1.65), ylim=(-.36, .36), xlabel=r'$b\,\delta k$', ylabel=r'mass $/\,t$'); a[0].legend(loc='upper left', bbox_to_anchor=(.09, 1.0))
w = np.array([r for r in h['light'] if r[1] == 1]); x = np.linspace(0, .82, 200); a[1].plot(x, np.sqrt(.25 + x * x) - .5, c=B, label=r'$\sqrt{(\hbar\omega/2)^2+W^2}-\hbar\omega/2$'); a[1].plot(x, x * x, c=S, ls=(0, (5, 2.2)), label=r'$W^2/\hbar\omega$'); a[1].plot(w[:, 0], np.abs(w[:, 2]), 'o', c=B, **{**PT, 'ms': 4.4}, label='one whole period', clip_on=False)
H = h['hamburg']; a[1].plot(H[3] / H[0], .069 / 2 / H[0], '*', c=O, ms=12, label='Hamburg 2020', zorder=6); a[1].set(xlim=(0, .82), ylim=(0, .56), xlabel=r'$W/\hbar\omega$', ylabel=r'$|m|/\hbar\omega$'); a[1].legend(loc='upper left', bbox_to_anchor=(.06, 1.0)); mark(a); save(f, 'turning')
