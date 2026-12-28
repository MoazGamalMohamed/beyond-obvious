"""figs.py: all figures of the notes of Lecture 10, drawn from the files written by the programs in sim/ (pump, drive, ends, repel).
   python figs.py SIMDIR OUTDIR
Symbols are those of the notes: t_1, t_2 (bridges inside a cell and between cells), m (energy of a first atom, -m of a second one), theta (angle of the walk in the plane (t_1 - t_2, m)), r (radius of the walk), xbar (place of the packet of a cell, in cells), n (cell), q (electrons that have crossed the wall between two cells), gamma (phase of the ring of momenta), tau (time), T (time of one turn), t (mean bridge), E (energy), U (repulsion energy of two electrons on one atom), m_c (place of the wells)."""
import sys, json, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
SIM, OUT = sys.argv[1], sys.argv[2]; B, O, G, K, P = '#0b5fa5', '#c4470f', '#17845a', '#222222', '#7a4fa3'; J = lambda n: json.load(open(f'{SIM}/{n}.json')); pi = np.pi
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'legend.frameon': False, 'legend.fontsize': 9.5, 'lines.linewidth': 1.5, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
PT = dict(ls='', mfc='white', mew=1.2, ms=5)


def frame(n, height, w=4.6, side='lll', **k):
    f, a = plt.subplots(n, 1, figsize=(w, height), squeeze=False, **k); a = a[:, 0]
    if n > 1:
        f.subplots_adjust(hspace=.30)
        for i, x in enumerate(a): x.text(.982 if side[i] == 'r' else .018, .045 if side[i] == 'b' else .955, f'({"abcd"[i]})', transform=x.transAxes, va='bottom' if side[i] == 'b' else 'top', ha='right' if side[i] == 'r' else 'left', fontsize=11.5, zorder=9)      # l, r: upper corners; b: lower left
    return f, a


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


def cells(t1, t2, m, N=4001):                                                   # closed formula of the notes: mean of m / eps with the weight w(k) = |t1^2 - t2^2| / |h|^2; the angle K below is spread evenly, dK = w dk, and |h| w = |t1^2 - t2^2| / |h|
    K = 2 * pi * (np.arange(N) + .5) / N; h2 = (t1 * t1 - t2 * t2)**2 / (t1 * t1 + t2 * t2 - 2 * t1 * t2 * np.cos(K)); k = 2 * pi * (np.arange(N) + .5) / N; H2 = t1 * t1 + t2 * t2 + 2 * t1 * t2 * np.cos(k)
    return (m / np.sqrt(h2 + m * m)).mean(), (m / np.sqrt(H2 + m * m)).mean()   # weighted with w; plain (= share of the second atom less share of the first)


def place(t1, t2, m): return .25 + .25 * np.sign(t1 - t2) * (1 + cells(t1, t2, m)[0])      # xbar, in cells, up to a whole number


def walk(th, r=.8, c=0.): return 1 + (c + r * np.cos(th)) / 2, 1 - (c + r * np.cos(th)) / 2, r * np.sin(th)      # c: middle of the circle on the axis t_1 - t_2


def ramp(th, r=.8, c=0.): x = np.array([place(*walk(a, r, c)) for a in th]); d = np.diff(x); return np.concatenate([[x[0]], x[0] + np.cumsum(d - np.round(d))])


p, d, e = J('pump'), J('drive'), J('ends'); th = np.linspace(1e-4, 2 * pi + 1e-4, 241)
# 1. dice: the shapes of the loops, and how many electrons go through every wall
f, (a,) = frame(1, 3.9); q = np.array(p['dice']); seen = {}
for w, c in zip(p['ways'], q[:len(p['ways'])]):
    w = np.array(w); one = round(c[0]) == 1; a.plot(w[:, 0], w[:, 1], c=B if one else O, lw=.8, alpha=.75, label=None if one in seen else ('one electron through every cross-section' if one else 'no electron')); seen[one] = 1
a.plot(0, 0, 'o', c=K, ms=6, label='gap closed'); a.set(xlabel=r'$(t_1-t_2)/t$', ylabel=r'$m/t$', xlim=(-1.6, 2.9), ylim=(-1.35, 1.95)); a.legend(loc='upper right', handlelength=1.5); save(f, 'dice')

# 2. the packet of one cell during the walk; its place, computer against the closed formula
f, (a, b) = frame(2, 7.6, side='ll'); g = np.linspace(0, 1, 73); y = np.array(p['circle']) + .25; line = np.interp(g, np.linspace(0, 1, 181), y); n = np.arange(-4, 5); X = np.stack([n + .25, n + .75], 1).ravel(); Y = np.arange(-.75, 2.8, .5); Z = np.zeros((len(Y), 73))
for i, w in enumerate(np.array(p['packets']).reshape(73, -1)):                  # the packet belongs to one cell and moves on with it: whole cells are added until its middle lies on the line
    s = np.round(line[i] - (w * X).sum() / w.sum()); Z[:, i] = np.interp(Y, X + s, w)
im = a.pcolormesh(g, Y, Z, cmap='Blues', vmin=0, vmax=1, shading='nearest', rasterized=True); a.plot(g, line, c=O, lw=1.6, label=r'$\bar x$'); a.set(ylabel='position (cells)', xlabel=r'$\theta/2\pi$', xlim=(0, 1), ylim=(-.5, 2.5), yticks=[0, 1, 2]); a.legend(loc='lower right'); c = f.colorbar(im, ax=a, pad=.02, fraction=.05); c.set_label('probability on an atom')
for v, F, col, mk, lab in ((y, ramp(th), B, 'o', 'round the well'), (np.array(p['beside']) + .25, ramp(th, .4, 1.), P, '^', 'beside the well'), (np.array(p['upper']), None, O, 's', 'upper band, round the well')):
    if F is None: F = 1 - ramp(th); v = v - v[0] + .5
    b.plot(th / 2 / pi, F + np.round(v[0] - F[0]), c=col, lw=1.3); b.plot(np.linspace(0, 1, len(v))[::9], v[::9], mk, c=col, label=lab, **PT)
b.set(xlabel=r'$\theta/2\pi$', ylabel=r'$\bar x$ (cells)', xlim=(0, 1), ylim=(-.75, 1.9), yticks=[-.5, 0, .5, 1, 1.5]); b.legend(loc='upper left', bbox_to_anchor=(.07, 1)); f.canvas.draw(); A, C = a.get_position(), b.get_position(); b.set_position([A.x0, C.y0, A.width, C.height]); save(f, 'place')

# 3. Schroedinger's equation: the current during one turn, and what has crossed the wall
f, (a, b) = frame(2, 6.8, side='rl')
for T, c in ((50, B), (100, G), (200, P)):
    Q, V = map(np.array, d[f'slow{T}']); s = np.linspace(0, 1, len(V)); a.plot(s * T, V, c=c, label=rf'$T={T}\,\hbar/t$'); s = np.linspace(0, 1, len(Q)); w = s - np.sin(2 * pi * s) / 2 / pi; b.plot(w[::8], Q[::8], 'o', c=c, label=rf'$T={T}\,\hbar/t$', **{**PT, 'ms': {50: 7.5, 100: 5, 200: 2.6}[T]})
wall = ramp(th) - .5 * np.array([.5 + .5 * cells(*walk(x))[1] for x in th]); wall -= wall[0]     # through the wall goes only the change of the cell number: xbar without the share of the atoms inside the cell
a.set(xlabel=r'$\tau t/\hbar$', ylabel=r'$\dot q\hbar/t$', xlim=(0, 200), ylim=(0, .098)); a.legend(loc='upper right', bbox_to_anchor=(.90, .98)); b.plot(th / 2 / pi, wall, c=O, lw=1.3, zorder=0, label=r'$\Delta\gamma/2\pi$, formula'); b.set(xlabel=r'$\theta/2\pi$', ylabel=r'$q$', xlim=(0, 1), ylim=(-.03, 1.06)); b.legend(loc='lower right'); save(f, 'current')

# 4. haste: electrons per turn against the time of a turn, and what is missing
f, (a, b) = frame(2, 6.8, side='lr'); s = np.array(d['speed']); a.axhline(1, c='#9aa7ad', lw=.8, ls=':'); a.semilogx(s[:, 0], s[:, 1], 'o-', c=B, lw=1, label='constant speed', **{k: v for k, v in PT.items() if k != 'ls'}); a.semilogx(s[:, 0], s[:, 3], 's-', c=O, lw=1, label='gentle start and stop', **{k: v for k, v in PT.items() if k != 'ls'}); a.set(xlabel=r'$T\,t/\hbar$', ylabel='electrons per turn', xlim=(.45, 220), ylim=(-.05, 1.12)); a.legend(loc='lower right')
i = s[:, 0] > 2; y1, y2 = abs(1 - s[i, 1]), abs(1 - s[i, 3]); b.loglog(s[i, 0], np.maximum(y1, 1e-7), 'o', c=B, label='constant speed', **PT); o = y2 > 2e-7; b.loglog(s[i, 0][o], y2[o], 's', c=O, label='gentle start and stop', **PT); u = np.array([6, 220]); b.loglog(u, .5 * (6 / u)**2, c=K, lw=1, ls='--', label=r'$\propto T^{-2}$'); b.set(xlabel=r'$T\,t/\hbar$', ylabel='missing electrons', xlim=(1.8, 220), ylim=(2e-7, 3)); b.legend(loc='lower left'); save(f, 'haste')

# 5. the experiment without repulsion
f, (a,) = frame(1, 3.4); z, m = np.array(d['zurich']), np.array(d['seen']); a.axhline(1, c='#9aa7ad', lw=.8, ls=':'); a.semilogx(z[:, 0], z[:, 1], c=B, label='Schrödinger, nothing fitted'); a.errorbar(m[:, 0], m[:, 1], m[:, 2], fmt='o', c=O, mfc='white', mew=1.2, ms=5, capsize=2.5, elinewidth=1.1, label='measured'); a.set(xlabel=r'$T\,t/\hbar$', ylabel='cells per turn', xlim=(.5, 60), ylim=(0, 1.12)); a.legend(loc='lower right'); save(f, 'zurich')

# 6. the open chain: levels during the walk
f, (a,) = frame(1, 3.9, 4.9); L, S = np.array(e['levels']), np.array(e['place']); t = np.linspace(0, 1, len(L)); sc = None
for j in range(L.shape[1]): sc = a.scatter(t, L[:, j], c=S[:, j], cmap='coolwarm', vmin=0, vmax=1, s=5, lw=0, rasterized=True)
u = np.linspace(.25, .75, 60); a.plot(u, .8 * np.sin(2 * pi * u), c=K, lw=.9, ls='--', label=r'$E=m$'); a.plot(u, -.8 * np.sin(2 * pi * u), c=K, lw=.9, ls=':', label=r'$E=-m$'); a.set(xlabel=r'$\theta/2\pi$', ylabel=r'$E/t$', xlim=(0, 1), ylim=(-1.25, 1.25)); a.legend(loc='center left', bbox_to_anchor=(.02, .5)); c = f.colorbar(sc, ax=a, pad=.02, fraction=.05); c.set_label('mean position (0 left end, 1 right end)'); save(f, 'ends')

# 7. repulsion splits the well
f, (a,) = frame(1, 3.4); w8, w6 = np.array(J('repel8')['wells']), np.array(J('repel6')['wells']); u = np.linspace(0, 8.4, 5); a.plot(u, u / 2, c=G, label=r'$m_c=U/2$'); a.plot(w6[:, 0], w6[:, 1], 's', c=O, label='ring of 6 atoms', **PT); a.plot(w8[:, 0], w8[:, 1], 'o', c=B, label='ring of 8 atoms', **PT); a.set(xlabel=r'$U/t$', ylabel=r'$m_c/t$', xlim=(-.2, 8.4), ylim=(-.12, 4.3)); a.legend(loc='upper left'); save(f, 'wells')
