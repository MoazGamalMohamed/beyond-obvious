"""figs.py: all figures of the notes of Lecture 20, drawn from the files written by the programs in sim/ (lifts, strip, line, device, problems).
   python figs.py SIMDIR OUTDIR
Symbols are those of the notes: d (thickness of the filling), d_c (thickness at which the two levels meet), E_1 (round level), H_1 (level with two lobes), m (half their distance), b (growth of m with k^2), v (speed), k (momentum along the edge divided by hbar), E (energy), K (radius of a circle on the map of momentum),
Q (share of the sphere covered by the Bloch vector inside that circle), y (distance from the edge), lambda_1, lambda_2 (decay rates of the two waves), W (width of the strip), alpha (tilt of the line between thin and thick), R (resistance), G (conductance), L (length of a piece), Lambda (mean distance between two reservoirs)."""
import sys, json, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from matplotlib.colors import LinearSegmentedColormap; from matplotlib.patches import FancyArrowPatch, Rectangle
SIM, OUT = sys.argv[1], sys.argv[2]; B, O, G, K, P, S, Y = '#0b5fa5', '#c4470f', '#17845a', '#222222', '#7a4fa3', '#8a9299', '#a8761a'; J = lambda n: json.load(open(f'{SIM}/{n}.json')); b0, D0 = 68.6, -51.2
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'legend.frameon': False, 'legend.fontsize': 9.5, 'lines.linewidth': 1.5, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
PT = dict(ls='', mfc='white', mew=1.2, ms=5)


def frame(n, height, w=4.6, gap=.30, **k):
    f, a = plt.subplots(n, 1, figsize=(w, height), squeeze=False, **k); f.subplots_adjust(hspace=gap); return f, a[:, 0]


def mark(a, low=(), right=(), c=None):
    for i, x in enumerate(a): x.text(.982 if i in right else .018, .045 if i in low else .955, f'({"abcd"[i]})', transform=x.transAxes, va='bottom' if i in low else 'top', ha='right' if i in right else 'left', fontsize=11.5, zorder=9, color=(c or {}).get(i, K))


def save(f, name): f.savefig(f'{OUT}/{name}.pdf', dpi=400); f.savefig(f'{OUT}/{name}.png', dpi=200); plt.close(f)


def two(x, y0, y1, c, t, dx=.08, ha='left'): x.annotate('', (x_ := t[0], y1), (x_, y0), arrowprops=dict(arrowstyle='<->', color=c, lw=1.1, shrinkA=0, shrinkB=0)); x.text(x_ + dx, (y0 + y1) / 2, t[1], color=c, va='center', ha=ha)


I, T, N, V, A = (J(n) for n in ('lifts', 'strip', 'line', 'device', 'problems')); L = {k: np.array(v) for k, v in I['ladder'].items()}; dc = I['dc'] / 10; roots = lambda m, v: tuple((v + s * np.sqrt(v * v + 4 * m * b0)) / (2 * b0) for s in (1, -1))

# ---- 1: the two lifts
f, a = frame(1, 3.3); x = a[0]; d = L['d'] / 10; x.axvspan(6.2, 6.4, color=G, alpha=.22, lw=0); x.plot(d, 1e3 * L['E1'], c=O); x.plot(d, 1e3 * L['H1'], c=B); yc = 1e3 * np.interp(dc, d, L['E1']); x.plot([dc], [yc], 'o', c=K, ms=5, zorder=5)
x.set(xlim=(4, 9), ylim=(-75, 45), xlabel=r'$d$ (nm)', ylabel=r'$E$ (meV)'); x.text(4.55, 24, r'$E_1$', color=O, fontsize=13); x.text(4.45, -46, r'$H_1$', color=B, fontsize=13); x.annotate(r'$d_{\rm c}=%.1f$ nm' % dc, (dc, yc), (4.75, -68), arrowprops=dict(arrowstyle='-', color=K, lw=.8), va='bottom'); x.text(6.46, 40, 'measured', color=G, va='top')
for q, s, h in ((5.5, r'$2m>0$', 'right'), (7.3, r'$2m<0$', 'left')): two(x, 1e3 * np.interp(q, d, L['H1']), 1e3 * np.interp(q, d, L['E1']), K, (q, s), dx=-.08 if h == 'right' else .08, ha=h)
save(f, 'lifts')

# ---- 2: how much of the sphere the Bloch vector covers
f, a = frame(2, 5.6, gap=.34); x = a[0]; q = np.array(I['needle']['K']) * 10
for n, c, t in (('73', B, r'$d=7.3$ nm'), ('55', O, r'$d=5.5$ nm')): x.plot(q, I['needle'][n]['formula'], c=c); x.plot(q[::3], np.array(I['needle'][n]['share'])[::3], c=c, marker='o' if n == '73' else 's', **PT)
x.set(xlim=(0, 1.2), ylim=(-.52, 1.05), xlabel=r'$K$ (nm$^{-1}$)', ylabel=r'$Q$'); x.axhline(0, c=S, lw=.7); x.axhline(1, c=S, lw=.7, ls=(0, (4, 3))); x.text(.55, .60, r'$d=7.3$ nm', color=B); x.text(.55, -.38, r'$d=5.5$ nm', color=O)
x = a[1]; st = np.array(I['needle']['step']); tw = I['two']; dd = np.linspace(5.2, 7.6, 241); mm = (np.interp(dd, d, L['E1']) - np.interp(dd, d, L['H1'])) / 2; vv = np.interp(dd, [t['d'] / 10 for t in tw], [t['v'] for t in tw]); K1 = .12; F = ((mm + b0 * K1**2) / np.hypot(mm + b0 * K1**2, vv * K1) - np.sign(mm)) / 2; F[np.argmin(abs(dd - dc))] = np.nan
x.plot(dd, F, c=G); x.plot(st[:, 0] / 10, st[:, 1], c=G, marker='D', **{**PT, 'ms': 4.5}); x.axvline(dc, c=S, lw=.8, ls=(0, (4, 3))); x.text(dc + .05, .06, r'$d_{\rm c}$', color=K); x.set(xlim=(5.1, 7.7), ylim=(-.25, 1.05), xlabel=r'$d$ (nm)', ylabel=r'$Q$ inside $K=1.2$ nm$^{-1}$'); x.axhline(0, c=S, lw=.7); mark(a); save(f, 'needle')

# ---- 3: the energies of a strip at three thicknesses
CM = LinearSegmentedColormap.from_list('edge', ['#9fb4c0', '#d79a72', O]); Fm = T['film']['frames']; k = np.array(T['film']['k']) * 10; f, a = frame(3, 8.2, gap=.10, sharex=True)
for x, dd in zip(a, (55, 61, 73)):
    r = min(Fm, key=lambda g: abs(g['d'] - dd)); E = 1e3 * np.array(r['E']); e = np.array(r['edge'])
    for j in range(E.shape[1]):
        for s in (1, -1):
            for u in (1, -1):
                if j: x.plot(u * k, s * E[:, j], c='#9fb4c0', lw=1.0, zorder=2)
                else:
                    for i in range(len(k) - 1): x.plot(u * k[i:i + 2], s * E[i:i + 2, 0], c=CM(np.clip((e[i] - .3) / .6, 0, 1)), lw=1.9, zorder=3, solid_capstyle='round')
    if dd == 73: z = np.linspace(-.036, .036, 2); x.plot(z, 100 * r['v'] * z / 10 * 1, c=K, lw=1, ls=(0, (4, 3)), zorder=4) if 0 else None; q = np.linspace(-.24, .24, 9); x.plot(q, 1e2 * r['v'] * q, 'o', c=K, mfc='none', ms=4, mew=.9, zorder=5); x.plot(q, -1e2 * r['v'] * q, 'o', c=K, mfc='none', ms=4, mew=.9, zorder=5)
    x.set(xlim=(-.24, .24), ylim=(-48, 48), ylabel=r'$E$ (meV)'); x.text(.97, .05, r'$d=%.1f$ nm' % (r['d'] / 10), transform=x.transAxes, ha='right')
a[2].set_xlabel(r'$k$ (nm$^{-1}$)'); mark(a, low=(0, 1, 2)); save(f, 'strip')

# ---- 4: where the electron of the edge lives, and how wide its street is
f, a = frame(2, 5.6, gap=.34); x = a[0]; w = T['law']; y = np.array(w['y']) / 10; p, th = 10 * np.array(w['place']), 10 * np.array(w['formula']); z = np.linspace(0, 160, 800); l1, l2 = 10 * w['L1'], 10 * w['L2']; c = np.exp(-l2 * z) - np.exp(-l1 * z); c = c**2 / (.5 / l1 + .5 / l2 - 2 / (l1 + l2)); x.plot(z, 1e2 * c, c=O); s = y < 160; x.plot(np.r_[0, y[s]][::2], 1e2 * np.r_[0, p[s]][::2], c=O, marker='o', **PT)
x.set(xlim=(0, 150), ylim=(0, 6.2), xlabel=r'$y$ (nm)', ylabel=r'$|\psi|^2$ ($10^{-2}$ nm$^{-1}$)'); x.axvline(1 / l2, c=S, lw=.8, ls=(0, (4, 3))); x.text(1 / l2 + 2.5, 4.7, r'$1/\lambda_2$'); x.text(.97, .90, r'$d=7.3$ nm', transform=x.transAxes, ha='right')
x = a[1]; w = np.array(T['width']); dd = np.linspace(dc + .02, 7.6, 300); mm = (np.interp(dd, d, L['E1']) - np.interp(dd, d, L['H1'])) / 2; vv = np.interp(dd, [t['d'] / 10 for t in tw], [t['v'] for t in tw]); r1, r2 = roots(mm, vv); x.plot(dd, .1 / r2, c=G); x.plot(dd, .1 * ((1 / r1 + 1 / r2) / 2 + 1 / (r1 + r2)), c=P); s = w[:, 0] > 62.5; x.plot(w[s, 0] / 10, w[s, 2], c=P, marker='o', **PT)
x.axvline(dc, c=S, lw=.8, ls=(0, (4, 3))); x.text(dc + .03, 11.5, r'$d_{\rm c}$'); x.set(xlim=(6, 7.55), ylim=(10, 1000), yscale='log', xlabel=r'$d$ (nm)', ylabel='length (nm)'); x.text(6.75, 100, r'$1/\lambda_2$', color=G); x.text(6.52, 24, r'$\langle y\rangle$', color=P); mark(a, right=(1,), low=()); a[0].texts[-1].set_position((.018, .955)); save(f, 'place')

# ---- 5: two edges that feel each other
f, a = frame(1, 3.2); x = a[0]; w = T['whisper']; W = np.array(w['W']) / 10; x.semilogy(W, 1e3 * np.array(w['formula']), c=B); x.semilogy(W, 1e3 * np.array(w['gap']), c=B, marker='o', **PT); kB = .08617
for t, s in ((4.2, r'$k_{\rm B}\times 4.2$ K'), (.03, r'$k_{\rm B}\times 30$ mK')): x.axhline(kB * t, c=S, lw=.9, ls=(0, (4, 3))); x.text(296 if t > 1 else 60, kB * t * 1.18, s, ha='right' if t > 1 else 'left', color=K, fontsize=10)
x.set(xlim=(50, 310), ylim=(1e-3, 20), xlabel=r'$W$ (nm)', ylabel=r'gap at $k=0$ (meV)'); save(f, 'whisper')

# ---- 6: half thin, half thick
f, a = frame(3, 7.6, gap=.36, gridspec_kw=dict(height_ratios=(.7, 1, 1.35))); y = np.array(N['y']) / 10; s = y < 200; y0 = 100; a[0].plot(y[s] - y0, np.array(N['d'])[s] / 10, c=K); a[0].axhline(dc, c=S, lw=.8, ls=(0, (4, 3))); a[0].text(-96, dc + .08, r'$d_{\rm c}$'); a[0].set(xlim=(-100, 100), ylim=(5.2, 7.7), ylabel=r'$d$ (nm)')
sh = np.array(N['share']); a[1].fill_between(y[s] - y0, sh[s], color=O, alpha=.18, lw=0); a[1].plot(y[s] - y0, sh[s], c=O); a[1].set(xlim=(-100, 100), ylim=(0, 1.12), xlabel=r'place across the line (nm)', ylabel=r'$|\psi|^2$ / largest value'); a[0].set_xticklabels([])
x = a[2]; k = np.array(N['k']) * 10; lo, hi = 1e3 * np.array(N['gap']); x.axhspan(lo - 30, lo, color='#dfe6ea', lw=0); x.axhspan(hi, hi + 40, color='#dfe6ea', lw=0); C = lambda q: (np.interp(q, d, L['E1']) + np.interp(q, d, L['H1'])) / 2; M = lambda q: (np.interp(q, d, L['E1']) - np.interp(q, d, L['H1'])) / 2; al = (C(5.5) - C(7.3)) / (M(5.5) - M(7.3)); v0 = np.interp(dc, [t['d'] / 10 for t in tw], [t['v'] for t in tw]); z = np.linspace(k[0], k[-1], 2); e0 = 1e3 * (N['thin2thick'][6] + N['thick2thin'][6]) / 2
for n, c, sg, tt in (('thin2thick', O, -1, 'thin to thick'), ('thick2thin', P, 1, 'thick to thin')): x.plot(z, e0 + sg * 1e2 * v0 * np.sqrt(1 - al**2) * z, c=c); x.plot(k, 1e3 * np.array(N[n]), c=c, marker='o', **PT)
x.set(xlim=(-.045, .045), ylim=(lo - 8, hi + 8), xlabel=r'$k$ (nm$^{-1}$)', ylabel=r'$E$ (meV)'); x.text(-.0425, e0 + 3.2, 'thin to thick', color=O, ha='left'); x.text(.0425, e0 + 3.2, 'thick to thin', color=P, ha='right'); mark(a, low=(2,)); print('tilt alpha %.3f, speed at d_c %.2f, formula %.2f eV A, computed %.2f and %.2f' % (al, v0, v0 * np.sqrt(1 - al**2), *N['v'])); save(f, 'line')

# ---- 7: six wires
f, a = frame(2, 6.0, gap=.10, sharex=True); D = np.array([t['d'] for t in V['thick']]) / 10; g = lambda n: np.array([[e[n] for e in t['each']] for t in V['thick']])
x = a[0]; z = g('G'); x.plot([dc, 7.7], [2 / 3] * 2, c=B, lw=1.1, ls=(0, (4, 3))); x.errorbar(D, z.mean(1), yerr=[z.mean(1) - z.min(1), z.max(1) - z.mean(1)], c=B, marker='o', capsize=2.5, elinewidth=1, **PT); x.set(ylim=(-.05, .85), ylabel=r'$G$ from 1 to 4 ($e^2/h$)'); x.text(7.62, .69, r'ring: $2/3$', color=B, ha='right')
x = a[1]
for n, c, mk, th, t in (('up', G, 'o', 1 / 2, r'$1/2$: meter 2, 3; current 1 to 4'), ('third', O, 's', 1 / 3, r'$1/3$: meter 6, 5; current 1 to 3'), ('sixth', P, 'D', 1 / 6, r'$1/6$: meter 5, 4; current 1 to 2')):
    z = np.abs(g(n)); s = D > 6.05; x.plot([dc, 7.7], [th] * 2, c=c, lw=1.1, ls=(0, (4, 3))); x.errorbar(D[s], z.mean(1)[s], yerr=[(z.mean(1) - z.min(1))[s], (z.max(1) - z.mean(1))[s]], c=c, marker=mk, capsize=2.5, elinewidth=1, **{**PT, 'ms': 4.6}); x.text(7.62, th + .022, t, color=c, ha='right', fontsize=10)
x.set(xlim=(5.4, 7.7), ylim=(0, .62), xlabel=r'$d$ (nm)', ylabel=r'meter ($h/e^2$)')
for x in a: x.axvline(dc, c=S, lw=.8, ls=(0, (4, 3)))
a[0].text(dc - .04, .60, r'$d_{\rm c}$', ha='right'); mark(a); save(f, 'six')

# ---- 8: where the extra electrons are: wire 1 has the voltage 1, wire 4 the voltage 0, the other wires take no current
CL = LinearSegmentedColormap.from_list('light', ['#0f2a36', '#1f5670', '#d8902a', '#ffe28a']); f, a = frame(2, 4.5, gap=.14)
for x, dd in zip(a, (55., 73.)):
    q = min(V['map'], key=lambda g: abs(g['d'] - dd)); w = np.array(q['w']).T; top = np.quantile(w[3:-3, 6:-6], .995) if dd > 60 else np.quantile(np.array(min(V['map'], key=lambda g: abs(g['d'] - 73.))['w'])[6:-6, 3:-3], .995)
    x.imshow(np.clip(w / top, 0, 1) ** .6, origin='lower', extent=(0, 640, 0, 240), cmap=CL, aspect='equal', interpolation='bilinear')
    for n, (cx, cy) in {1: (-22, 120), 4: (662, 120), 2: (160, 262), 3: (480, 262), 6: (160, -22), 5: (480, -22)}.items(): x.add_patch(Rectangle((cx - 12, cy - 30) if n in (1, 4) else (cx - 32, cy - 12), 24 if n in (1, 4) else 64, 60 if n in (1, 4) else 24, color='#d8b25a', clip_on=False, lw=0)); x.text(cx, cy, str(n), ha='center', va='center', fontsize=9.5)
    x.set(xticks=[], yticks=[], xlim=(-40, 680), ylim=(-40, 280)); x.minorticks_off(); x.tick_params(which='both', length=0); x.text(320, 120, r'$d=%.1f$ nm' % (q['d'] / 10), color='white', ha='center', va='center')
    for s_ in x.spines.values(): s_.set_visible(True)
mark(a); save(f, 'map')

# ---- 9: long pieces: points read off Fig. 2C of Meyer et al. (2025) and two samples of Koenig et al. (2007)
f, a = frame(1, 3.4); x = a[0]; l = np.logspace(-.15, 2, 200); lam = 4.7; x.loglog(l, 1 + l / lam, c=B); x.axhline(1, c=S, lw=.9, ls=(0, (4, 3)))
P1 = np.array([[1, 1.03], [2, 1.01], [3, 1.04], [3.5, 1.0], [4, 1.0], [4.5, 1.01]]); P2 = np.array([[10, 2.2, 1.5, 3.15], [20, 4.5, 3.0, 6.2], [50, 11.4, 9.7, 13.4], [70, 16.9, 14.2, 20.3]]); x.plot(P1[:, 0], P1[:, 1], c=O, marker='o', **PT); x.errorbar(P2[:, 0], P2[:, 1], yerr=[P2[:, 1] - P2[:, 2], P2[:, 3] - P2[:, 1]], c=O, marker='o', capsize=2.5, elinewidth=1, **PT); x.plot([1, 20], [1, 6.67], c=G, marker='s', **{**PT, 'ms': 9, 'mfc': 'none'})
x.set(xlim=(.75, 100), ylim=(.6, 30), xlabel=r'$L$ ($\mu$m)', ylabel=r'$2R\,/\,(h/e^2)$'); x.text(1.0, 1.75, r'$1+L/\Lambda$', color=B); x.text(27, 3.4, 'Meyer et al.\n(2025)', color=O, va='center'); x.text(5.2, 8.8, 'König et al.\n(2007)', color=G, va='center'); save(f, 'long'); print('figures done')
