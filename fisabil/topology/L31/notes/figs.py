"""figs.py: all figures of the notes of Lecture 31, drawn from the files written by the programs in sim/ (texture, bands, ideal, runs, edge).
   python figs.py SIMDIR OUTDIR
Symbols are those of the notes: n_z (vertical part of the Bloch vector of the two layers), B_loc / B_eff (local field over its mean), r / D (place on the long diagonal of the cell), E (energy of a hole), theta (twist angle), W (width of the first band), Tr g / F (mean trace of the metric over the mean curvature),
E - E_0 (energy above the ground state), K (group of total momentum), Phi / Phi_0 (flux through the hole of the torus), S (structure factor), |q| / G (length of q over the shortest reciprocal vector), Delta (gap above the three lowest states), delta E (their spread), nu (holes per cell), phi (flux quanta per cell), n (particles per cell), G (conductance)."""
import json, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, matplotlib.ticker
SIM, OUT = sys.argv[1], sys.argv[2]; B, O, G, K, P, S, Y = '#0b5fa5', '#c4470f', '#17845a', '#222222', '#7a4fa3', '#8a9299', '#a8761a'; J = lambda n: json.load(open(f'{SIM}/{n}.json')); PI = np.pi
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'legend.frameon': False, 'legend.fontsize': 9.5, 'lines.linewidth': 1.5, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
PT = dict(mfc='white', mew=1.2, ms=5); DASH = (0, (4, 3)); PAD = dict(fc='white', ec='none', pad=1.2, alpha=.85)


def frame(n, height, w=4.6, gap=.30, **k): f, a = plt.subplots(n, 1, figsize=(w, height), squeeze=False, **k); f.subplots_adjust(hspace=gap); return f, a[:, 0]


def mark(a, low=(), right=(), c=K):
    for i, x in enumerate(a): x.text(.982 if i in right else .018, .045 if i in low else .955, f'({"abcde"[i]})', transform=x.transAxes, va='bottom' if i in low else 'top', ha='right' if i in right else 'left', fontsize=11.5, zorder=9, color=c, bbox=PAD)


def save(f, name): f.savefig(f'{OUT}/{name}.pdf', dpi=400); f.savefig(f'{OUT}/{name}.png', dpi=200); plt.close(f)


# 1: the Bloch vector of the two layers over one cell, and the local field on the long diagonal
T = J('texture'); M = T['map']; N = np.array(M['n']); m = len(N) - 1; A1, A2 = np.array([1, 0]), np.array([-.5, 3 ** .5 / 2]); u = np.arange(m + 1) / m; X = u[:, None] * A1[0] + u[None] * A2[0]; Z = u[:, None] * A1[1] + u[None] * A2[1]
f, a = frame(2, 6.6, gap=.26, gridspec_kw=dict(height_ratios=[1.25, 1])); c = a[0].pcolormesh(X, Z, N[..., 2], cmap='RdBu', vmin=-1, vmax=1, shading='gouraud', rasterized=True); s = N[..., 0] ** 2 + N[..., 1] ** 2 > .02; a[0].quiver(X[s], Z[s], N[s, 0], N[s, 1], color=K, scale=17, width=.006, pivot='mid')
a[0].plot(*np.array([0 * A1, A1, A1 + A2, A2, 0 * A1]).T, color=K, lw=1.1); a[0].set(aspect='equal', xlim=(-.62, 1.12), ylim=(-.08, .95), xlabel='$x/a_M$', ylabel='$y/a_M$'); b = f.colorbar(c, ax=a[0], fraction=.035, pad=.02); b.set_label('$n_z$', rotation=0, labelpad=8)
F = np.array(M['field'], float); mean = [x for x in T['cells'] if x['deg'] == 3.7][0]['tesla'] * np.sign([x for x in T['cells'] if x['deg'] == 3.7][0]['flux']); d = F.shape[0]; L = [(i, (d - i) % d) for i in range(d)]; y = np.array([F[i] for i in L]) / mean; r = np.arange(d + 1) / d
a[1].axhline(1, color=S, lw=1, ls=DASH); a[1].axhline(0, color=S, lw=.7); a[1].plot(r, np.append(y, y[0]), 'o-', color=P, **PT); a[1].set(xlim=(0, 1), xlabel='$r/D$', ylabel='$B_{\\mathrm{loc}}/B_{\\mathrm{eff}}$'); mark(a); save(f, 'texture')

# 2: bands, width and gap, geometry
R = J('bands'); D = R['angle']; f, a = frame(3, 8.6, gap=.32); E = np.array(R['path']); x = np.concatenate([np.linspace(0, .5, 24, endpoint=False), .5 + np.linspace(0, .28868, 24, endpoint=False), .78868 + np.linspace(0, .57735, 24, endpoint=False)]); t = [0, .5, .78868, 1.36603]
x = np.append(x, t[-1]); E = np.vstack([E, E[:1]])
for k, c in enumerate((O, B, G)): a[0].plot(x, E[:, k], color=c)
[a[0].axvline(v, color=S, lw=.8) for v in t[1:3]]; a[0].set(xlim=(0, t[-1]), ylabel='$E$ (meV)'); a[0].set_xticks(t, ['$\\Gamma$', 'M', 'K', '$\\Gamma$']); a[0].xaxis.set_minor_locator(matplotlib.ticker.NullLocator())
g = [q['deg'] for q in D]; a[1].plot(g, [q['width'] for q in D], 'o-', color=O, **PT); a[1].plot(g, [q['gap'] for q in D], 's-', color=B, **PT); a[1].text(3.25, 14.2, '$W$', color=O, ha='right'); a[1].text(3.25, 5.9, 'gap', color=B); a[1].set(xlim=(1.1, 4.1), ylim=(-1, 25), xlabel='$\\theta$ (deg)', ylabel='energy (meV)')
a[2].axhline(1, color=S, lw=1, ls=DASH); a[2].plot(g, [q['trace'] for q in D], 'o-', color=P, **PT); a[2].set(xlim=(1.1, 4.1), ylim=(.9, 1.8), xlabel='$\\theta$ (deg)', ylabel='$\\langle\\mathrm{Tr}\\,g\\rangle/\\langle\\mathcal{F}\\rangle$'); mark(a); save(f, 'bands')

# 3: exact zero energies of the ideal band
I = J('ideal'); f, a = frame(1, 3.0)
for i, q in enumerate(I): L = [e[0] for e in q['low']]; [a[0].plot([i - .3 + .2 * (k % 3), i - .3 + .2 * (k % 3) + .17], [e, e], color=(O if q['spoil'] else B) if e < .5 else S, lw=2.2) for k, e in enumerate(L)]
a[0].axhline(0, color=S, lw=.6, ls=DASH); a[0].set_xticks(range(4), ['1', '15', '220', 'not ideal']); a[0].xaxis.set_minor_locator(matplotlib.ticker.NullLocator()); a[0].set(xlim=(-.5, 3.5), ylim=(-.12, 1.28), xlabel='$\\mathcal{B}^2_{\\max}/\\mathcal{B}^2_{\\min}$', ylabel='$E/E_1$'); save(f, 'ideal')

# 4: the crowd: spectrum, exchange of the three states, structure factor
Q = sum((J('big_' + k) for k in 'abc'), []); e0 = min(e[0] for _, e in Q); f, a = frame(3, 8.8, gap=.34)
for k, e in Q: [a[0].plot([k - .36, k + .36], [v - e0] * 2, color=O if v - e0 < .5 else B, lw=1.6) for v in e]
a[0].set(xlim=(-1, 27), ylim=(-.25, 3.6), xlabel='$K$', ylabel='$E-E_0$ (meV)'); W = J('flow'); x = np.array([q['flux'] for q in W]); e = np.array([[l[0] for l in q['low']] for q in W]); e = (e - e.min()) * 1e3
for k, c in enumerate((O, B, G)): a[1].plot(x, e[:, k], 'o-', color=c, **PT)
a[1].set(xlim=(0, 3), ylim=(-2, 46), xlabel='$\\Phi/\\Phi_0$', ylabel='$E-E_0$ ($10^{-3}$ meV)'); H = {q['deg']: q for q in J('order')}
for v, c, t, p in ((2.0, B, '$2^\\circ$', (.50, .24)), (3.6, O, '$3.6^\\circ$', (.47, .66))): q, s = np.array(H[v]['q']), np.array(H[v]['S']); w = sorted(set(q.round(4))); a[2].plot(w, [s[abs(q - z) < 1e-3].mean() for z in w], 'o-', color=c, **PT); a[2].text(*p, t, color=c)
a[2].set(xlim=(.17, .62), ylim=(0, 1.08), xlabel='$|\\mathbf{q}|/G$', ylabel='$S(\\mathbf{q})$'); mark(a, right=(0,)); save(f, 'crowd')

# 5: what the angle does
s = J('scan14a') + J('scan14b'); f, a = frame(2, 5.6, gap=.30); g = np.array([q['deg'] for q in s]); ok = g < 3; a[0].axvspan(3, 4.1, color='#ece3d6'); a[0].plot(g[ok], [q['gap'] for q in s if q['deg'] < 3], 'o-', color=B, **PT); a[0].plot(g[ok], [q['spread'] for q in s if q['deg'] < 3], 's-', color=O, **PT)
a[0].text(2.24, 1.95, '$\\Delta$', color=B); a[0].text(2.3, .13, '$\\delta E$', color=O); a[0].text(3.55, 1.1, 'no triple', ha='center'); a[0].set(xlim=(1.1, 4.1), ylim=(0, 2.3), xlabel='$\\theta$ (deg)', ylabel='energy (meV)'); h = sorted(H); a[1].plot(h, [np.mean([s_ for q_, s_ in zip(H[v]['q'], H[v]['S']) if abs(q_ - .57735) < 1e-3]) for v in h], 'o-', color=P, **PT)
a[1].set(xlim=(1.1, 4.1), ylim=(0, 1.08), xlabel='$\\theta$ (deg)', ylabel='$S$ at the corner'); a[1].text(1.8, .2, 'liquid', ha='center'); a[1].text(3.2, .75, 'crystal', ha='center'); mark(a); save(f, 'angle')

# 6: lines of the gapped states
f, a = frame(1, 3.5); x = np.array([0, .5])
for t, s, c, n, p in ((1 / 3, 0, P, 'Landau level, $\\frac{1}{3}$', (.30, .035)), (0, 1 / 3, O, 'charge crystal', (.30, .355)), (2 / 3, 2 / 3, B, 'fractional, $\\frac{2}{3}$', (.32, .79))): a[0].plot(x, t * x + s, color=c, lw=2); a[0].plot(0, s, 'o', color=c, clip_on=False, zorder=5, ms=5); a[0].text(*p, n, color=c)
for s in (.76, .82, .88): a[0].plot(x, x + s, color=G, lw=1.2, ls=DASH)
a[0].text(.02, 1.09, 'Hall crystal', color=G, ha='left', va='center'); a[0].set(xlim=(0, .5), ylim=(0, 1.42), xlabel='$\\varphi$', ylabel='$n$'); save(f, 'lines')

# 7: the edge: theorem and experiment
E = J('edge'); f, a = frame(1, 3.5)
for q, c in zip(E['rows'], (G, O, B)):
    for i, (y, z) in enumerate(zip(q['computed'], q['measured'])): a[0].plot([i - .3, i + .3], [y, y], color=c, lw=1.8); a[0].plot(i, z, 'o', color=c, **{**PT, 'ms': 6})
    a[0].text(-.42, q['computed'][0], f'$\\nu={q["nu"]}$', color=c, ha='right', va='center')
a[0].set_xticks(range(4), E['how']); a[0].xaxis.set_minor_locator(matplotlib.ticker.NullLocator()); a[0].set(xlim=(-1.15, 3.5), ylim=(0, 4.6), ylabel='$G$ ($e^2/h$)'); save(f, 'edge')
