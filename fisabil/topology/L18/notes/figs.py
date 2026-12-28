"""figs.py: all figures of the notes of Lecture 18, drawn from the files written by the programs in sim/ (film, bar, pictures, problems).
   python figs.py SIMDIR OUTDIR
Symbols are those of the notes: the side of the house is the unit of length, so k_x, k_y (momentum over hbar) are the turns of the clock per step; energies in units of the strong bridge t_2; t_1 (weak bridge inside a floor), t_1(k) (the same with the slanted bridges),
s (strength of the bridge that turns the spin), J (strength of the exchange, positive when the arrows of the magnet point out of the page), N (number of floors), t_z (whisper between the two faces), r = t_1/t_2, C (Chern number of the film), sigma_xx, sigma_xy (leak and Hall conductivity),
R (resistance along the bar for one square), R_H (Hall resistance), p (share of the electrons that come back to their own side of the wall), q (share of the film whose arrows have turned), T (temperature), Delta (gap)."""
import base64, sys, json, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from matplotlib.colors import LinearSegmentedColormap; from matplotlib.patches import FancyArrowPatch, Rectangle
SIM, OUT = sys.argv[1], sys.argv[2]; B, O, G, K, P, S, Y = '#0b5fa5', '#c4470f', '#17845a', '#222222', '#7a4fa3', '#8a9299', '#a8761a'; J = lambda n: json.load(open(f'{SIM}/{n}.json')); pi = np.pi
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'legend.frameon': False, 'legend.fontsize': 9.5, 'lines.linewidth': 1.5, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
PT = dict(ls='', mfc='white', mew=1.2, ms=5); RK = r'$h/e^2$'


def frame(n, height, w=4.6, gap=.30, **k):
    f, a = plt.subplots(n, 1, figsize=(w, height), squeeze=False, **k); f.subplots_adjust(hspace=gap); return f, a[:, 0]


def mark(a, low=(), right=(), box=()):
    for i, x in enumerate(a): x.text(.982 if i in right else .018, .045 if i in low else .955, f'({"abcd"[i]})', transform=x.transAxes, va='bottom' if i in low else 'top', ha='right' if i in right else 'left', fontsize=11.5, zorder=9, **(dict(bbox=dict(fc='white', ec='none', alpha=.85, pad=1.2)) if i in box else {}))


def save(f, name): f.savefig(f'{OUT}/{name}.pdf', dpi=400); f.savefig(f'{OUT}/{name}.png', dpi=200); plt.close(f)


F, W, Q, Z = J('film'), J('bar'), J('problems'), J('pictures'); s0, t1, t2, t3 = (F['P'][k] for k in ('s', 't1', 't2', 't3')); r = F['r']
arr = lambda x, a, b, c, w=1.6, z=5, ms=11, **k: x.add_patch(FancyArrowPatch(a, b, arrowstyle='-|>', mutation_scale=ms, color=c, lw=w, shrinkA=0, shrinkB=0, zorder=z, **k))

# ---- 1: the building, and the bar with its six wires
f, a = frame(2, 7.6, gap=.10); x = a[0]
for x_ in a: x_.set(xticks=[], yticks=[]); x_.minorticks_off(); x_.tick_params(which='both', length=0)
x.set(xlim=(-3.4, 4.6), ylim=(-.55, 6.35)); N = 3
for n in range(N):
    y = 2.1 * n; x.add_patch(Rectangle((-1.75, y - .28), 3.5, 1.5, fc='#f3f5f7', ec='#c9d0d6', lw=.8, zorder=0))
    for k in (0, 1): yy = y + .95 * k; x.plot([-1.45, 1.45], [yy, yy], c='#39434b', lw=2.2, zorder=3); x.plot(0, yy, 'o', ms=12, mfc='#d8e6f3' if k == 0 else '#f7d6c6', mec=B if k == 0 else O, mew=1.4, zorder=5); x.text(1.95, yy, r'sheet 1, $+s$' if k == 0 else r'sheet 2, $-s$', va='center', fontsize=10, color=B if k == 0 else O)
    x.plot([0, 0], [y, y + .95], c=S, lw=1.5, zorder=2); x.text(-.17, y + .47, r'$t_1(\mathbf{k})$', ha='right', va='center', fontsize=10.5)
    if n < N - 1: x.plot([0, 0], [y + .95, y + 2.1], c=K, lw=5, zorder=2, solid_capstyle='butt'); x.text(-.2, y + 1.52, r'$t_2$', ha='right', va='center', fontsize=11.5)
    arr(x, (-1.2, y - .12), (-1.2, y + 1.1), P, 2., ms=13)
x.text(-1.2, 5.42, r'$J$', ha='center', va='bottom', color=P, fontsize=12); x.text(-3.25, 5.15, 'roof', va='center', fontsize=11); x.text(-3.25, 0, 'lower\nface', va='center', fontsize=11, linespacing=1.0)
for yy in (5.15, 0): arr(x, (-2.35, yy), (-1.52, yy), K, 1., ms=9)
x = a[1]; x.set(xlim=(-.6, 9.6), ylim=(-1.25, 5.1)); x.add_patch(Rectangle((1, .55), 7, 2.8, fc='#eaf1f8', ec=K, lw=1.1)); x.add_patch(Rectangle((.45, .55), .55, 2.8, fc='#d6b356', ec=K, lw=.8)); x.add_patch(Rectangle((8, .55), .55, 2.8, fc='#d6b356', ec=K, lw=.8))
for n, (u, v) in {2: (3, 3.35), 3: (6, 3.35), 6: (3, .1), 5: (6, .1)}.items(): x.add_patch(Rectangle((u - .28, v), .56, .45, fc='#d6b356', ec=K, lw=.8)); x.text(u, v + (.72 if v > 1 else -.32), str(n), ha='center', va='center', fontsize=11)
x.text(.72, 1.95, '1', ha='center', va='center', fontsize=11); x.text(8.27, 1.95, '4', ha='center', va='center', fontsize=11)
for u, v in (((7.6, 3.12), (4.9, 3.12)), ((4.4, 3.12), (1.3, 3.12)), ((1.24, 2.95), (1.24, .95)), ((1.3, .78), (4.2, .78)), ((4.7, .78), (7.6, .78)), ((7.76, .95), (7.76, 2.95))): arr(x, u, v, O, 1.8, ms=13)
x.text(4.5, 2.24, r'$J>0$:  $C=-1$', ha='center', va='center', fontsize=12); x.plot([2.35], [1.55], 'o', ms=12, mfc='none', mec=P, mew=1.5); x.plot([2.35], [1.55], 'o', ms=3.5, c=P); x.text(2.75, 1.55, 'magnetization out of the page', va='center', fontsize=9.5, color=P)
arr(x, (-.5, 1.95), (.4, 1.95), K, 1.3); x.text(-.1, 2.22, r'$I$', ha='center', fontsize=12); arr(x, (8.62, 1.95), (9.5, 1.95), K, 1.3); x.text(9.1, 2.22, r'$I$', ha='center', fontsize=12)
x.text(4.5, 4.62, r'along: $(V_2-V_3)/I$', ha='center', va='center', fontsize=10.5); x.text(4.5, -.88, r'Hall: $(V_2-V_6)/I$', ha='center', va='center', fontsize=10.5); mark(a); save(f, 'setup')

# ---- 2: one cone on every face
f, a = frame(2, 7.4, gap=.24, sharex=True); C = F['cone']; k = np.array(C['k']); cm = LinearSegmentedColormap.from_list('face', [O, '#b9c0c6', B]); ek = C['edge']; w = np.linspace(-ek, ek, 201)
for x, name, JJ in ((a[0], 'bare', 0.), (a[1], 'magnet', F['J'])):
    E, L, T = (np.array(C[name][q]) for q in ('E', 'low', 'face'))
    if name == 'bare':                                                       # two states of equal energy: one of them lives below, the other above
        for j in range(E.shape[1]):
            m = T[:, j] > .5; lo = m & (L[:, j] > .5); up = m & ~lo; x.scatter(k[~m], E[~m, j], s=3.2, c='#b9c0c6', lw=0, zorder=2, rasterized=True); i = np.arange(len(k)) % 4
            x.scatter(k[lo & (i == 0)], E[lo & (i == 0), j], s=26, facecolors='none', edgecolors=B, lw=1.1, zorder=4); x.scatter(k[up & (i == 2)], E[up & (i == 2), j], s=16, c=O, lw=0, zorder=4)
        for g in (1, -1): x.plot(w, g * s0 * np.sin(w), c=K, lw=1., ls=(0, (5, 3)), zorder=6, label=r'$\pm s\,\sin k_x$' if g > 0 else None)
        x.plot([], [], 'o', ms=5, mfc='none', mec=B, mew=1.1, label='lives at the lower face'); x.plot([], [], 'o', ms=4, c=O, label='lives at the roof'); x.plot([], [], 'o', ms=4, c='#b9c0c6', label='lives inside')
    else:
        for j in range(E.shape[1]): m = T[:, j] > .5; x.scatter(k[~m], E[~m, j], s=3.2, c='#b9c0c6', lw=0, zorder=2, rasterized=True); x.scatter(k[m], E[m, j], s=5, c=G, lw=0, zorder=3, rasterized=True)
        for g in (1, -1): x.plot(w, g * np.sqrt(s0 ** 2 * np.sin(w) ** 2 + JJ ** 2), c=K, lw=1., ls=(0, (5, 3)), zorder=6, label=r'$\pm\sqrt{s^2\sin^2 k_x+J^2}$' if g > 0 else None)
        x.plot([], [], 'o', ms=4, c=G, label='at the two faces'); x.annotate('', (0, -JJ), (0, JJ), arrowprops=dict(arrowstyle='<->', color=P, lw=1.3, shrinkA=0, shrinkB=0), zorder=7); x.text(.09, 0, r'$2J$', color=P, va='center', fontsize=12, zorder=7)
    x.set(xlim=(-1.6, 1.6), ylim=(-1.05, 1.05), ylabel=r'energy $E/t_2$'); x.legend(loc='upper center' if name == 'bare' else 'lower center', ncol=2, columnspacing=.9, handletextpad=.3, fontsize=8.8, borderaxespad=.2, frameon=True, framealpha=.93, edgecolor='none').set_zorder(8)
a[1].set_xlabel(r'$k_x$  (with $k_y=0$)'); mark(a, low=(0,), box=(0, 1)); save(f, 'cone')

# ---- 3: a half collects near each face
f, a = frame(2, 6.6, gap=.26, sharex=True); n = np.arange(1, 9); ST = (('same', B, 'o', 'magnetization up'), ('down', O, 's', 'magnetization down'), ('opposite', G, '^', 'up below, down above'))
for name, c, m, lab in ST: a[0].plot(n, F['floors'][name]['s'], c=c, lw=1.1); a[0].plot(n, F['floors'][name]['s'], m, c=c, **PT, label=lab); a[1].step(np.r_[n - .5, 8.5], np.r_[0, F['floors'][name]['sum']], where='post', c=c, lw=1.2, alpha=.9); a[1].plot(n + .5, F['floors'][name]['sum'], m, c=c, **PT)
a[0].axhline(0, c=S, lw=.6); a[0].set(ylim=(-.5, .5), ylabel=r'$\sigma_{xy}$ of one layer $/\,(e^2/h)$'); a[0].legend(loc='upper center'); [a[1].axhline(v, c=S, lw=.7, ls=(0, (2, 2))) for v in (-1, -.5, .5, 1)]; a[1].axhline(0, c=S, lw=.6); a[1].axvline(4.5, c=S, lw=.7)
a[1].set(xlim=(.4, 8.7), ylim=(-1.2, 1.2), yticks=[-1, -.5, 0, .5, 1], xlabel='number of the layer, from below', ylabel=r'sum of $\sigma_{xy}$ up to this layer'); a[1].set_yticklabels([r'$-1$', r'$-1/2$', '0', r'$1/2$', '1']); mark(a); save(f, 'halves')

# ---- 4: the whisper and the condition
f, a = frame(3, 9.8, gap=.32); c = F['chain']; z = np.array([q for q in Q['whisper'] if q[1] == .5]); a[0].semilogy(c['N'], c['law'], c=B, lw=1.2, label=r'$t_2(1-r^2)\,r^N$'); a[0].semilogy(c['N'], c['tz'], 'o', c=O, **PT, label='smallest level of the matrix'); a[0].semilogy(z[:, 0], z[:, 3], 'x', c=K, ms=4, mew=1., label=r'exact, $u(r)$')
a[0].set(xlim=(0, 13), ylim=(1e-4, 1), xlabel=r'number of layers $N$', ylabel=r'coupling $t_z/t_2$'); a[0].legend(loc='lower left')
L = F['levels']; j = np.array(L['J']); w = L['tz']; E = np.array(L['E'])
for q, (g, h) in enumerate(((1, 1), (1, -1), (-1, 1), (-1, -1))): a[1].plot(j, g * w + h * j, c=[B, G, G, B][q], lw=1.2, label={0: r'$\pm(t_z+J)$', 1: r'$\pm(t_z-J)$'}.get(q))
a[1].plot(j[::4], E[::4], 'o', c=K, **{**PT, 'ms': 4}); [a[1].axvline(v, c=S, lw=.7, ls=(0, (2, 2))) for v in (-w, w)]; a[1].text(w + .008, -.34, r'$J=t_z$', fontsize=10); a[1].text(-w - .008, -.34, r'$J=-t_z$', fontsize=10, ha='right'); a[1].set(xlim=(-.3, .3), ylim=(-.38, .38), xlabel=r'exchange $J/t_2$', ylabel=r'energy at $\mathbf{k}=0$, $E/t_2$'); a[1].legend(loc='upper center', ncol=2)
M = F['map']; jm = np.array(M['J']); CC = np.array(M['C']); d = jm[1] - jm[0]; a[2].pcolormesh(np.r_[jm - d / 2, jm[-1] + d / 2], np.arange(.5, 7), CC, cmap=matplotlib.colors.ListedColormap(['#8fb8dc', '#f4f4f4', '#eab08f']), vmin=-1.5, vmax=1.5, rasterized=True)
for nn, tz in zip(M['N'], M['tz']): [a[2].plot([g * tz] * 2, [nn - .5, nn + .5], c=K, lw=1.6) for g in (1, -1)]
for v, t in ((-.30, r'$C=+1$'), (.30, r'$C=-1$')): a[2].text(v, 4.5, t, ha='center', va='center', fontsize=12)
a[2].text(0, 1.5, r'$C=0$', ha='center', va='center', fontsize=12); a[2].set(xlim=(-.42, .42), ylim=(.5, 6.5), xlabel=r'exchange $J/t_2$', ylabel=r'number of layers $N$'); a[2].yaxis.set_minor_locator(matplotlib.ticker.NullLocator()); mark(a, right=(0,), box=(1,)); save(f, 'whisper')

# ---- 5: who steals the plateau
f, a = frame(2, 7.0, gap=.32); sx = np.logspace(-4.2, .3, 200); R, H = sx / (sx ** 2 + 1), 1 / (sx ** 2 + 1); a[0].loglog(sx, R, c=O, label=r'along: $R$'); a[0].loglog(sx, 1 - H, c=B, label=r'Hall: $1-R_{\mathrm{H}}$')
a[0].plot([.096], [.098], 's', c=O, **PT, label='Beijing 2013, along'); a[0].plot([.00013], [.00013], '^', c=O, **PT, label='vanadium 2015, along'); a[0].set(xlim=(6e-5, 2), ylim=(1e-7, 3), xlabel=r'leak $\sigma_{xx}\,/\,(e^2/h)$', ylabel=r'deviation $/\,(h/e^2)$'); a[0].legend(loc='lower right', labelspacing=.25)
w = W['warm']; kT = np.array(w['kT']); D2 = w['gap']; x = 1 / kT
for name, col, m, lab in (('rough', O, 's', 'film with hills'), ('clean', B, 'o', 'flat film')): y = np.array(w[name]['along']); ok = y > 2e-5; a[1].semilogy(x[ok], y[ok], c=col, lw=.8, alpha=.6); a[1].semilogy(x[ok], y[ok], m, c=col, **PT, label=lab)
y = np.array(w['clean']['along']); i = 3; u = np.linspace(14, 66, 50); a[1].semilogy(u, y[i] * np.exp(-D2 * (u - x[i])), c=K, lw=1., ls=(0, (5, 3)), label=r'slope of $e^{-\Delta/2k_{\mathrm{B}}T}$'); a[1].set(xlim=(8, 70), ylim=(1e-5, 1), xlabel=r'$t_2/k_{\mathrm{B}}T$', ylabel=r'resistance along $R\,/\,(h/e^2)$'); a[1].legend(loc='lower left'); mark(a, right=(1,)); save(f, 'thief')

# ---- 6: the moment of the turning
f, a = frame(2, 6.8, gap=.32); q = W['field']; j = np.array([v['J'] for v in q]); R = np.array([(v['up'] + v['down']) / 2 for v in q]); H = np.array([(v['left'] + v['right']) / 2 for v in q]); sxy = H / (R ** 2 + H ** 2); tw = W['tw']; ju = np.linspace(-.4, .4, 801); a[0].plot(ju, -(np.sign(ju - tw) + np.sign(ju + tw)) / 2, c=K, lw=1.1, label=r'$C$ from $J$ and $t_z$')
a[0].plot(j, sxy, 'o', c=B, **PT, label='bar with six wires'); [a[0].axvline(v, c=S, lw=.7, ls=(0, (2, 2))) for v in (-tw, tw)]; a[0].text(tw + .012, .55, r'$J=t_z$', fontsize=10); a[0].set(xlim=(-.42, .42), ylim=(-1.2, 1.2), xlabel=r'exchange $J/t_2$, the same everywhere', ylabel=r'$\sigma_{xy}\,/\,(e^2/h)$'); a[0].legend(loc='upper right')
q = W['flip']; u = [v['p'] for v in q]; a[1].axhline(0, c=S, lw=.6)
for y, c, m, lab in (([(v['left'] + v['right']) / 2 for v in q], B, 'o', r'Hall: $R_{\mathrm{H}}$'), ([(v['up'] + v['down']) / 2 for v in q], O, 's', r'along: $R$')): a[1].plot(u, y, c=c, lw=1.1); a[1].plot(u, y, m, c=c, **PT, label=lab)
a[1].set(xlim=(-.03, 1.03), ylim=(-1.2, 1.2), xlabel=r'fraction $q$ of the film with reversed magnetization', ylabel=r'reading $/\,(h/e^2)$'); a[1].legend(loc='upper left', bbox_to_anchor=(.05, 1)); mark(a, low=(0,)); save(f, 'flip')

# ---- 7: electrons that come in through wire 1
def pic(o, i=0): return np.frombuffer(base64.b64decode(o['d']), np.uint8).reshape(o['n'], o['ny'], o['nx'])[i] / 255.
LI = LinearSegmentedColormap.from_list('l', ['#ffffff', '#f3d9a4', '#e08a2c', '#8a2c05']); wl = Z['walls'][0]; fl = Z['flip']; i = int(np.argmin(abs(np.array(fl['p']) - .4375)))
f, a = frame(3, 6.9, gap=.10)
for x, im, mp in ((a[0], pic(Z['clean'], 0), None), (a[1], pic(fl['film'], i), pic(fl['map'], i)), (a[2], pic(wl['film'], 0), pic(wl['map'], 0))):
    x.imshow(im ** .7, origin='lower', cmap=LI, vmin=0, vmax=1, aspect='equal', interpolation='bilinear', extent=(0, im.shape[1], 0, im.shape[0]))
    if mp is not None: x.contour(np.arange(im.shape[1]) + .5, np.arange(im.shape[0]) + .5, mp, [.5], colors=[P], linewidths=1.2)
    x.set(xticks=[], yticks=[]); x.minorticks_off(); x.tick_params(which='both', length=0)
a[0].text(45, 18, r'$J>0$', ha='center', va='center', fontsize=12); a[2].text(20, 15, r'$J<0$', ha='center', va='center', fontsize=12, color=P); a[2].text(64, 15, r'$J>0$', ha='center', va='center', fontsize=12, color=P)
mark(a, box=(0, 1, 2), right=(0, 1, 2)); save(f, 'light')

# ---- 8: one wall
f, a = frame(2, 7.0, gap=.32); w = np.array(W['wall']['each']); u = np.linspace(0, .97, 300); a[0].plot(u, 1 / (1 - u), c=O, lw=1.2, label=r'above: $1/(1-p)$'); a[0].plot(u, (2 * u - 1) / (1 - u), c=B, lw=1.2, label=r'below: $(2p-1)/(1-p)$'); a[0].plot(w[:, 1], w[:, 2], 'o', c=O, **{**PT, 'ms': 4}); a[0].plot(w[:, 1], w[:, 3], 's', c=B, **{**PT, 'ms': 4})
for v in Q['answers']['rosen']: a[0].plot([v['p']] * 2, [v['high'], v['low']], '*', c=K, ms=9, mec='white', mew=.6, zorder=8, label='Stanford 2017' if v['low'] < .3 else None)
a[0].axhline(0, c=S, lw=.6); a[0].axvline(.5, c=S, lw=.7, ls=(0, (2, 2))); a[0].set(xlim=(0, 1), ylim=(-1.4, 8), xlabel=r'fraction $p$ that returns to its own side', ylabel=r'resistance $/\,(h/e^2)$'); a[0].legend(loc='upper left', bbox_to_anchor=(.06, 1))
p = np.sort(w[:, 1]); n = len(p); a[1].plot([0, 1], [0, 1], c=K, lw=1.1, ls=(0, (5, 3)), label='uniform distribution'); a[1].step(np.r_[0, p, 1], np.r_[0, np.arange(1, n + 1) / n, 1], where='post', c=G, lw=1.4, label='64 walls'); a[1].plot([p.mean()], [.5], 'D', c=G, **PT, label=r'mean of $p$'); a[1].set(xlim=(0, 1), ylim=(0, 1), xlabel=r'share $p$', ylabel=r'part of the walls with a smaller $p$'); a[1].legend(loc='lower right'); mark(a); save(f, 'wall')
print('figures ready')
