"""figs.py: all figures of the notes of Lecture 19, drawn from the files written by the programs in sim/ (pairs, copies, strip, walk, road, problems).
   python figs.py SIMDIR OUTDIR
Symbols are those of the notes: the length of a bridge is the unit of length and its strength the unit of energy; t' (shortcut), s (strength of the bridge that turns the arrow), m (difference between the two atoms), J (strength of the magnet), theta (angle of the magnet from the normal of the sheet),
E (energy), k (turn of the clock from one house to the next along the border), C_up, C_dn (Chern numbers of the two copies), Phi (flux through the tube), Delta N (electrons that crossed to the upper half), T (share that crosses, per border), U_0 (height of the hills), L (length of the rough part),
r, t (amplitudes of return and of crossing), n (pairs of lanes), N (number of electrons on the island), lambda (mean path between two turns), G (conductance), G_0 (its value without a magnet), B (magnetic field)."""
import base64, sys, json, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from matplotlib.colors import LinearSegmentedColormap; from matplotlib.patches import FancyArrowPatch, Rectangle, Circle, Polygon
SIM, OUT = sys.argv[1], sys.argv[2]; B, O, G, K, P, S, Y = '#0b5fa5', '#c4470f', '#17845a', '#222222', '#7a4fa3', '#8a9299', '#a8761a'; J = lambda n: json.load(open(f'{SIM}/{n}.json')); pi, R3 = np.pi, np.sqrt(3)
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'legend.frameon': False, 'legend.fontsize': 9.5, 'lines.linewidth': 1.5, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
PT = dict(ls='', mfc='white', mew=1.2, ms=5); UP, DN = 'arrow up', 'arrow down'


def frame(n, height, w=4.6, gap=.30, **k):
    f, a = plt.subplots(n, 1, figsize=(w, height), squeeze=False, **k); f.subplots_adjust(hspace=gap); return f, a[:, 0]


def mark(a, low=(), right=(), box=()):
    for i, x in enumerate(a): x.text(.982 if i in right else .018, .045 if i in low else .955, f'({"abcd"[i]})', transform=x.transAxes, va='bottom' if i in low else 'top', ha='right' if i in right else 'left', fontsize=11.5, zorder=9, **(dict(bbox=dict(fc='white', ec='none', alpha=.85, pad=1.2)) if i in box else {}))


def save(f, name): f.savefig(f'{OUT}/{name}.pdf', dpi=400); f.savefig(f'{OUT}/{name}.png', dpi=200); plt.close(f)


def arr(x, a, b, c, w=1.6, z=5, ms=11, **k): x.add_patch(FancyArrowPatch(a, b, arrowstyle='-|>', mutation_scale=ms, color=c, lw=w, shrinkA=0, shrinkB=0, zorder=z, **k))


def bare(x): x.set(xticks=[], yticks=[]); x.minorticks_off(); x.tick_params(which='both', length=0)


I, C, W, F, R, Q = (J(n) for n in ('pairs', 'copies', 'strip', 'walk', 'road', 'problems'))

# ---- 1: the sheet, and the border as a road with two lanes
f, a = frame(2, 7.0, gap=.09, gridspec_kw=dict(height_ratios=(1.25, 1))); x = a[0]; bare(x); bare(a[1]); x.set(xlim=(-3.75, 3.75), ylim=(-2.95, 2.75), aspect='equal')
A1, A2 = R3 * np.array([.5, R3 / 2]), R3 * np.array([-.5, R3 / 2]); c0 = np.zeros(2)
first = np.array([i * A1 + j * A2 + np.array([0, 1.]) for i in range(-4, 5) for j in range(-4, 5)])                                              # the second atom of every house stands above the first one
inside = lambda p: abs(p[0]) < 3.75 and -2.95 < p[1] < 2.75
for p in first:
    for d in ((0, 1.), (R3 / 2, -.5), (-R3 / 2, -.5)):
        q = p + np.array(d)
        if inside(p) or inside(q): x.plot(*np.array([p, q]).T, c='#9aa4ac', lw=2.2, zorder=1, solid_capstyle='round')
        if inside(q): x.plot(*q, 'o', ms=8.5, mfc='white', mec=K, mew=1.2, zorder=4)
    if inside(p): x.plot(*p, 'o', ms=8.5, mfc=K, mec=K, zorder=4)
near = sorted(first.tolist(), key=lambda p: np.hypot(*p))[:3]; near = sorted(near, key=lambda p: np.arctan2(p[1], p[0]))
for u, v in zip(near, near[1:] + near[:1]): u, v = np.array(u), np.array(v); d = (v - u) / np.linalg.norm(v - u); arr(x, u + .22 * d, v - .22 * d, P, 1.7, ms=13)
x.text(0, 0, r'$-\mathrm{i}t^\prime\sigma_z$', ha='center', va='center', fontsize=12, color=P, bbox=dict(fc='white', ec='none', pad=.8), zorder=5); 
g_ = first[np.argmin([np.hypot(*(p - np.array([-R3 * 1.5, -.5]))) for p in first])]; arr(x, g_ + np.array([0, .86]), g_ + np.array([0, .17]), B, 2., ms=13); x.text(g_[0] + .18, g_[1] + .52, r'$\mathbf{\hat d}$', color=B, ha='left', va='center', fontsize=12.5, bbox=dict(fc='white', ec='none', pad=.6), zorder=5)
x.text(1.5 * R3, 0, '$-1$', ha='center', va='center', fontsize=12, bbox=dict(fc='white', ec='none', pad=.8), zorder=5)
x = a[1]; x.set(xlim=(0, 10), ylim=(0, 6.0)); x.add_patch(Rectangle((0, 0), 10, 3.1, fc='#eaf1f8', ec='none')); x.plot([0, 10], [3.1, 3.1], c=K, lw=1.2); g = np.random.default_rng(2)
for q in range(26): c_ = Circle((5 + g.normal() * .72, 2.1 + g.normal() * .42), g.uniform(.12, .3), fc=S, ec='none', alpha=.5, zorder=2); x.add_patch(c_); c_.set_clip_path(Rectangle((0, 0), 10, 3.1, transform=x.transData))
x.text(5, .62, 'hills, turning bridges', ha='center', va='center', fontsize=10.5)
for u, v, c, y_ in ((.5, 3.4, B, 2.62), (6.6, 9.5, B, 2.62), (3.4, .5, O, 1.62)): arr(x, (u, y_), (v, y_), c, 2.2, ms=15)
x.text(1.95, 3.42, 'comes: 1', ha='center', va='bottom', fontsize=11, color=B); x.text(8.05, 3.42, r'crosses: $t$', ha='center', va='bottom', fontsize=11, color=B); x.text(1.5, .98, r'returns: $r$', ha='center', va='center', fontsize=11, color=O)
for xx, y_, up, c in ((1.2, 2.62, 1, B), (7.3, 2.62, 1, B), (2.7, 1.62, -1, O)): x.plot(xx, y_, 'o', ms=9, mfc='white', mec=c, mew=1.4, zorder=6); arr(x, (xx, y_ - .36 * up), (xx, y_ + .46 * up), c, 1.6, z=7, ms=10)
x.text(5, 5.15, 'the border of the sheet', ha='center', va='center', fontsize=10.5); arr(x, (5, 4.85), (5, 3.18), K, 1., ms=9); mark(a, box=(0,)); save(f, 'setup')

# ---- 2: pairs on an island
f, a = frame(2, 6.9, gap=.26); x = a[0]; q = I['island']; j, E = np.array(q['J']), np.array(q['levels'])[:, 1:15]                                             # whole pairs only
for l in range(E.shape[1]): x.plot(j, E[:, l], c=B if (l // 2) % 2 == 0 else O, lw=1.3)
x.plot(np.zeros(E.shape[1] // 2), E[len(j) // 2, ::2], 'o', c=K, ms=4.2, zorder=5, label='two states'); x.set(xlabel=r'strength of the magnet  $J$', ylabel=r'energy  $E$', xlim=(j[0], j[-1]), ylim=(E.min() - .04, E.max() + .19)); x.legend(loc='upper right', borderaxespad=.3, handletextpad=.3)
x = a[1]; L = I['ladder']
for N in range(1, 8):
    e = np.array(L[str(N)]); e = e - e[0]; l = 0
    while l < len(e):
        m = l + 1
        while m < len(e) and e[m] - e[l] < 1e-9: m += 1
        if e[l] < 5.7: [x.plot([N - .33, N + .33], [e[l] + d] * 2, c=B if m - l == 2 else O, lw=1.3, solid_capstyle='butt') for d in ((-.055, .055) if m - l == 2 else (0,))]
        l = m
x.plot([], [], c=B, lw=3.6, label='pair'); x.plot([], [], c=O, lw=1.3, label='single level'); x.set(xlabel=r'number of electrons  $N$', ylabel=r'energy above the lowest level  $E-E_0$', xlim=(.4, 7.6), ylim=(-.3, 7.), xticks=range(1, 8)); x.xaxis.set_minor_locator(plt.NullLocator()); x.legend(loc='upper right', ncol=2, borderaxespad=.3); mark(a); save(f, 'pairs')

# ---- 3: two copies
f, a = frame(2, 6.9, gap=.28); x = a[0]; M = C['map']; m = np.array(M['m']); u = np.linspace(-2, 2, 801); th = np.where(abs(u) < 1, 1., 0.); x.plot(u, th, c=B, lw=1.1); x.plot(u, -th, c=O, lw=1.1); x.plot(m, M['up'], 'o', mec=B, label=r'$C_\uparrow$', **PT); x.plot(m, M['down'], 's', mec=O, label=r'$C_\downarrow$', **PT)
x.plot(m, np.array(M['up']) + np.array(M['down']), '^', c=K, ms=3.4, label=r'$C_\uparrow+C_\downarrow$'); x.set(xlabel=r"difference of the atoms  $m/(3\sqrt{3}\,t^\prime)$", ylabel='Chern number', xlim=(-2, 2), ylim=(-1.45, 1.75), yticks=(-1, 0, 1)); x.legend(loc='upper center', ncol=3, columnspacing=1.2, handletextpad=.3, borderaxespad=.3)
x = a[1]
for p, ls, name in ((C['push'][0], '-', '$s=0$'), (C['push'][2], (0, (4.5, 2.4)), '$s=0.15$')):
    c = np.array(p['count']); x.plot(c[:, 0], c[:, 1], c=B, ls=ls); x.plot(c[:, 0], c[:, 2], c=O, ls=ls); x.plot([], [], c=S, ls=ls, label=name); print('push', name, c[-1])
c = np.array(C['push'][0]['count']); x.plot(c[:, 0], c[:, 1] + c[:, 2], c=K, lw=1.2); x.text(.99, 1.08, UP, color=B, ha='right', fontsize=10); x.text(.99, -1.10, DN, color=O, ha='right', va='top', fontsize=10); x.text(.99, .07, 'all electrons', color=K, ha='right', fontsize=10)
x.set(xlabel=r'flux through the tube  $\Phi/(h/e)$', ylabel=r'electrons that crossed  $\Delta N$', xlim=(0, 1), ylim=(-1.45, 1.45), yticks=(-1, 0, 1)); x.legend(loc='lower left', borderaxespad=.4); mark(a); save(f, 'copies')

# ---- 4: the border, three times
f, a = frame(3, 9.6, gap=.10, sharex=True); k = np.array(W['k']) / pi; cm = LinearSegmentedColormap.from_list('arrow', [O, '#b9c0c6', B])
for x, name in zip(a, ('bare', 'turning', 'across')):
    E, h, z = (np.array(W['bands'][name][q]) for q in ('E', 'height', 'arrow'))
    for l in range(E.shape[1]):
        t_ = h[:, l] > .62; x.plot(k[~t_], E[~t_, l], '.', c='#c9d0d6', ms=1.7, zorder=1, rasterized=True); sc = x.scatter(k[t_], E[t_, l], s=7, c=z[t_, l], cmap=cm, vmin=-1, vmax=1, lw=0, zorder=4, rasterized=True)
    x.set(ylabel=r'energy  $E$', ylim=(-1.05, 1.05), xlim=(.5, 1.5), yticks=(-1, -.5, 0, .5, 1))
for x, s_ in zip(a, (r'$s=0,\ J=0$', r'$s=0.15,\ J=0$', r'$s=0.15,\ J=0.08$')): x.text(.5, .945, s_, transform=x.transAxes, ha='center', va='top', fontsize=10.5, bbox=dict(fc='white', ec='none', alpha=.9, pad=1.4), zorder=8)
a[2].set_xlabel(r'turn of the clock from house to house  $k/\pi$'); c = f.colorbar(sc, ax=list(a), pad=.02, shrink=.5, aspect=28, ticks=(-1, 0, 1)); c.set_label(r'arrow  $\langle\sigma_z\rangle$'); mark(a, low=(0, 1, 2), box=(0, 1, 2)); save(f, 'border')

# ---- 5: electrons on the road
f, a = frame(2, 7.0, gap=.26, gridspec_kw=dict(height_ratios=(1.15, 1))); x = a[0]; v = F['island']; q = v['film']; d = lambda s: np.frombuffer(base64.b64decode(q[s]), np.uint8).reshape(q['n'], q['ny'], q['nx']) / 255.; up, dn = d('up')**2, d('down')**2; box = v['box']; st = (0, 9, 18); img = np.ones((q['ny'], q['nx'], 3)); cb, co = np.array([0x0b, 0x5f, 0xa5]) / 255, np.array([0xc4, 0x47, 0x0f]) / 255
for s_ in st: u, w = (np.clip(z[s_] / max(up[s_].max(), dn[s_].max()), 0, 1)**.6 for z in (up, dn)); img = img * (1 - u[..., None] * (1 - cb)) * (1 - w[..., None] * (1 - co))
x.imshow(img, origin='lower', extent=box, interpolation='bilinear', aspect='equal'); x.set(xlabel=r'$x$', ylabel=r'$y$'); x.set_xlim(box[0], box[1]); x.set_ylim(box[2], box[3]); [x.text(*p, h_, ha='center', va='center', fontsize=10) for p, h_ in (((72, 87.5), 'time 0'), ((72, 8.5), 'time 176'), ((14.5, 60), 'time 88'), ((131, 60), 'time 88'))]; [arr(x, p, q_, c_, 1.5, ms=12) for p, q_, c_ in (((84, 80), (112, 80), B), ((60, 80), (32, 80), O))]; print('island times', [round(s_ * v['T'] / (q['n'] - 1)) for s_ in st])
x = a[1]
for name, c, lab in (('rock', G, 'bite, hills, turning bridges'), ('magnet', P, 'magnet')):
    v = F[name]; T = np.linspace(0, v['T'], len(v['up'])); x.plot(T, np.array(v['up']) - np.array(v['down']), c=c, label=lab); print(name, v['up'][-1], v['down'][-1], v['right'][-1], v['left'][-1])
x.set(xlabel=r'time  ($\hbar$ over the strength of a bridge)', ylabel=r'mean arrow  $\langle\sigma_z\rangle$', xlim=(0, 330), ylim=(-1.2, 1.2), yticks=(-1, -.5, 0, .5, 1)); x.legend(loc='center left', borderaxespad=.6); mark(a, right=(1,)); save(f, 'walk')

# ---- 6: what sends electrons back?
f, a = frame(3, 9.6, gap=.30); x = a[0]; H = R['hills']; U = np.array(H['U'])
for name, c, mk, lab in (('plain', B, 'o', 'border'), ('turning', G, 's', 'border, turning bridges'), ('wire', O, '^', 'ordinary wire')): v = np.array(H[name]); md = np.median(v, 1); x.fill_between(U, v.min(1), v.max(1), color=c, alpha=.13, lw=0); x.plot(U, md, c=c, lw=1.2); x.plot(U, md, mk, mec=c, label=lab, **PT)
x.set(xlabel=r'height of the hills  $U_0$', ylabel=r'share that crosses  $T$', xlim=(0, .8), ylim=(-.04, 1.22)); x.legend(loc='lower left', borderaxespad=.9)
x = a[1]; M = Q['patch']; l_ = np.array(M['l']); u = np.linspace(0, 17, 200); x.axhline(1, c=B, lw=1.1, zorder=1); x.plot(u, 1 / np.cosh(M['J'] * Q['magnet']['w'] * u / M['v'])**2, c=O, lw=1.1, zorder=1); x.plot(l_, M['along'], 'o', mec=B, label=r'along the axis, $\theta=0$', **PT); x.plot(l_, M['T'], 's', mec=O, label=r'across it, $\theta=90^\circ$', **PT); x.set(xlabel=r'length of the magnet  $\ell$ (houses)', ylabel=r'share that crosses  $T$', xlim=(0, 17), ylim=(-.04, 1.22)); x.legend(loc='center right', borderaxespad=.8)
x = a[2]; A = R['angle']; g_ = np.array(A['a']); x.plot(g_, A['plain'], 'o-', mec=B, c=B, mfc='white', ms=4.2, lw=1.1, label=r'$s=0$'); x.plot(g_, A['turning'], 's-', mec=G, c=G, mfc='white', ms=4.2, lw=1.1, label=r'$s=0.15$'); x.set(xlabel=r'angle of the magnet from the normal  $\theta$ (degrees)', ylabel=r'share that crosses  $T$', xlim=(0, 180), ylim=(-.04, 1.22), xticks=range(0, 181, 30)); x.legend(loc='upper center', borderaxespad=.8); mark(a); save(f, 'road')

# ---- 7: odd or even
f, a = frame(2, 6.9, gap=.28); x = a[0]; H = R['sheets']; L = np.array(H['L']); CC = {'1': B, '2': O, '3': G, '4': P}; MK = {'1': 'o', '2': 's', '3': '^', '4': 'D'}
for n in '1234': v = np.array(H['T'][n]); md = np.median(v, 1); g_ = L * 1.045**(int(n) - 2.5); x.errorbar(g_, md, yerr=[md - v.min(1), v.max(1) - md], c=CC[n], fmt=MK[n] + '-', mfc='white', ms=5, lw=1.2, elinewidth=.8, capsize=2, label=n)
x.axhline(1, c=S, lw=.8, ls=(0, (4, 3)), zorder=0); x.set(xscale='log', xlabel=r'length of the rough part  $L$ (houses)', ylabel=r'share that crosses  $T$', ylim=(-.08, 1.95), xlim=(8, 200), xticks=L, xticklabels=[str(l) for l in L]); x.xaxis.set_minor_locator(plt.NullLocator()); x.legend(title='sheets', loc='upper right', ncol=2, borderaxespad=.3, columnspacing=1.2)
x = a[1]; D = Q['doors']; b = np.linspace(0, 4, 81)
for n in '234': T = np.array(D[n]['T']); h, _ = np.histogram(T, b, density=True); x.stairs(h, b, color=CC[n], lw=1.4, label=n)
x.plot([1, 1], [0, 1.62], c=B, lw=2.6, label='1', solid_capstyle='butt'); x.set(xlabel=r'share that crosses, all lanes  $T$', ylabel='density of the results', xlim=(0, 4), ylim=(0, 1.75)); h_, l_ = x.get_legend_handles_labels(); o_ = [3, 0, 1, 2]; x.legend([h_[i] for i in o_], [l_[i] for i in o_], title=r'pairs $n$', loc='upper right', ncol=2, borderaxespad=.4, columnspacing=1.2); mark(a); save(f, 'parity')

# ---- 8: in the laboratories
f, a = frame(2, 6.9, gap=.28); x = a[0]; w = Q['walkers']; L = np.array(w['L']); u = np.linspace(0, 8.4, 50); x.plot(u, 1 + u, c=K, lw=1.1, label=r'$1+L/\lambda$'); x.plot(L, 1 / np.array(w['share']), 'o', mec=B, label='walkers', **PT); x.set(xlabel=r'length of the road  $L/\lambda$', ylabel=r'resistance of one border  $(h/e^2)$', xlim=(0, 8.4), ylim=(0, 9.9)); x.legend(loc='lower right', borderaxespad=.6)
x = a[1]; b_ = np.linspace(0, 9, 200); muB, kB = 5.788e-5, 8.617e-5
for T, c in ((30, O), (10, P), (4, B)): u = 4.8 * muB * b_ / (2 * kB * T); x.plot(b_, np.exp(-u), c=c, label='%d K' % T); x.plot(b_, 2 / (1 + np.exp(u)), c=c, lw=1.1, ls=(0, (4, 2.5)))
x.set(yscale='log', xlabel=r'magnetic field  $B$ (tesla)', ylabel=r'conductance  $G/G_0$', xlim=(0, 9), ylim=(.015, 1.4)); x.legend(loc='lower left', borderaxespad=.6); mark(a, right=(1,)); save(f, 'lab')
print('figures done')
