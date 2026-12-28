"""figs.py: all figures of the notes of Lecture 15, drawn from the files written by the programs in sim/ (cones, packets, wall, border, loops, steps, halves, light, pictures).
   python figs.py SIMDIR OUTDIR
Symbols are those of the notes: b (length of a bridge), t (strength of a bridge), t_3 (the third bridge when it differs), k_1, k_2 (angles of one step to the next house), q (distance from a tip), theta (its direction), v (speed), hbar q (momentum), E (energy),
tau (time), T (share that passes a wall; the wall stands across x, so theta is also the angle at which a packet arrives), V_0 and D (height and width of the wall), gamma (Berry phase), m (energy that the two atoms differ by, each to its side), E_N (energy of step N), B (field), varphi (flux of one house in units of h/e),
n (electrons in every house, one spin), C_K and C_K' (share of the first and of the second tip), F (curvature), M_c (cyclotron mass), n_s (electrons per area), A (share of the light that is swallowed), hbar omega (energy of one photon), alpha (fine-structure constant), j (number of sheets), delta and t_0 (knob and bridge of the crystal of Lecture 7)."""
import sys, json, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
SIM, OUT = sys.argv[1], sys.argv[2]; B, O, G, K, P, S = '#0b5fa5', '#c4470f', '#17845a', '#222222', '#7a4fa3', '#8a9299'; Y = '#a8761a'; J = lambda n: json.load(open(f'{SIM}/{n}.json')); pi = np.pi
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'legend.frameon': False, 'legend.fontsize': 9.5, 'lines.linewidth': 1.5, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
PT = dict(ls='', mfc='white', mew=1.2, ms=5); HB, QE, ME = 1.054571817e-34, 1.602176634e-19, 9.1093837015e-31


def frame(n, height, w=4.6, gap=.30, **k):
    f, a = plt.subplots(n, 1, figsize=(w, height), squeeze=False, **k); f.subplots_adjust(hspace=gap); return f, a[:, 0]


def mark(a, low=(), right=(), box=()):
    for i, x in enumerate(a): x.text(.982 if i in right else .018, .045 if i in low else .955, f'({"abcd"[i]})', transform=x.transAxes, va='bottom' if i in low else 'top', ha='right' if i in right else 'left', fontsize=11.5, zorder=9, **(dict(bbox=dict(fc='white', ec='none', pad=1.2, alpha=.85)) if i in box else {}))


def save(f, name): f.savefig(f'{OUT}/{name}.pdf', dpi=400); f.savefig(f'{OUT}/{name}.png', dpi=200); plt.close(f)


c, p, w, d, l, s, h, g, x = (J(n) for n in ('cones', 'packets', 'wall', 'border', 'loops', 'steps', 'halves', 'light', 'pictures')); v = c['v']

# ---- 1: the two surfaces, and the cone near a tip
f, a = frame(2, 6.6, gap=.36)
for r, col, lab, ls in zip(x['path'], (B, O), (r'$m=0$', r'$m=0.2\,t$'), ('-', (0, (5, 2.4)))): a[0].plot(r['s'], r['up'], c=col, ls=ls, label=lab); a[0].plot(r['s'], r['low'], c=col, ls=ls)
q = np.linspace(0, .62, 30); k0 = x['corners'][1]
for sg in (1, -1): a[0].plot(k0 - q, sg * 1.5 * q, c=K, lw=1.0, ls=':', label=r'$\pm\hbar vq$' if sg > 0 else None, zorder=1); a[0].plot(k0 + q, sg * 1.5 * q, c=K, lw=1.0, ls=':', zorder=1)
a[0].set(xlim=(0, x['corners'][3]), ylim=(-3.2, 3.2), ylabel=r'$E/t$', xticks=x['corners'], xticklabels=['centre', r'$\mathbf{K}$', r'$\mathbf{M}$', 'centre']); a[0].tick_params(axis='x', which='minor', bottom=False, top=False); a[0].axhline(0, c=S, lw=.6)
for u in x['corners'][1:3]: a[0].axvline(u, c=S, lw=.6)
a[0].legend(loc='upper center', bbox_to_anchor=(.60, .99), handlelength=2.2)
th = np.array(x['warp']['theta']); u = np.linspace(0, 2 * pi, 200)
for qb, col, mk in ((.1, B, 'o'), (.3, O, 's')): a[1].plot(u / pi, 1 - qb / 4 * np.cos(3 * u), c=col, label=rf'$1-\frac{{1}}{{4}}\,qb\,\cos 3\theta,\ \ qb={qb}$'); a[1].plot(th[::2] / pi, x['warp'][str(qb)][::2], mk, c=col, **{**PT, 'ms': 4.4}, label='hoppings')
a[1].axhline(1, c=S, lw=.6); a[1].set(xlim=(0, 2), ylim=(.885, 1.16), xlabel=r'$\theta/\pi$', ylabel=r'$E/\hbar vq$'); a[1].legend(loc='upper center', ncol=2, columnspacing=1.0, handlelength=1.6, handletextpad=.4); mark(a, low=(0, 1), box=(0,)); save(f, 'bands')

# ---- 2: where the triangle closes
f, a = frame(2, 5.6, gap=.10, sharex=True); t3 = np.array([r['t3'] for r in c['tips']]); u = np.linspace(1e-6, 2, 300)
for sg, col, lab, mk in ((1, O, 'first tip', 'o'), (-1, P, 'second tip', 's')):
    a[0].plot(u, sg * np.arccos((u * u - 2) / 2) / pi, c=col); z = [(r['t3'], q[0] / pi) for r in c['tips'] for q in r['zeros'] if q[0] * sg > 0]; a[0].plot(*zip(*z), mk, c=col, **PT, label=lab)
a[0].axvline(1, c=S, lw=.6, ls=':'); a[1].axvline(1, c=S, lw=.6, ls=':'); a[0].axhline(0, c=S, lw=.6); a[0].set(ylabel=r'$k_1/\pi$', ylim=(-1.12, 1.12)); a[0].legend(loc='center left', bbox_to_anchor=(.0, .5)); a[1].plot([0, 2, 2.6], [0, 0, 1.2], c=B, label=r'$2(t_3-2t)$ beyond $2t$'); a[1].plot(t3, [r['gap'] for r in c['tips']], 'o', c=B, **PT, label='hoppings', clip_on=False, zorder=5)
a[1].set(xlim=(0, 2.6), ylim=(-.05, 1.3), xlabel=r'$t_3/t$', ylabel=r'gap $/\,t$'); a[1].legend(loc='upper left', bbox_to_anchor=(.0, .90)); mark(a, right=(0,)); save(f, 'tips')

# ---- 3: the race
f, a = frame(2, 6.2, gap=.30); sty = ('-', (0, (5, 2.2)), (0, (1.4, 1.6))); sec = .142e-9 / (p['unit'] / 1.) * 1e15 * 1.0                                   # one unit of time (hbar / t) in femtoseconds: b / (b t / hbar)
for i, (r, r2) in enumerate(zip(p['honey'], p['squares'])):
    for R, col, lab in ((r, B, 'honeycomb'), (r2, O, 'ordinary electron')): W = np.array(R['way']); a[0].plot(W[:, 0] * sec, W[:, 1] * .142, c=col, ls=sty[i], lw=1.7, label=lab if i == 0 else None)
a[0].set(xlim=(0, 300 * sec), ylim=(0, 75), xlabel=r'$\tau$ (fs)', ylabel='way (nm)'); a[0].legend(loc='upper left', bbox_to_anchor=(.07, 1.0))
for r2, q in zip(p['squares'], (.03, .06, .09)): W = np.array(r2['way']); a[0].text(300 * sec * 1.02, W[-1, 1] * .142, rf'${q}/b$', ha='left', va='center', color=O, fontsize=9.5)
q = np.linspace(0, .105, 10); un = p['unit']; a[1].plot(q, 0 * q + v / 1e6, c=B, label=r'$v=3tb/2\hbar$'); a[1].plot(q, v * (1 - q / 2) / 1e6, c=B, lw=1.1, ls=':', label=r'$v\,(1-\frac{1}{2}qb)$'); a[1].plot(q, HB * q / .142e-9 / (.067 * ME) / 1e6, c=O, label=r'$\hbar q/M,\ M=0.067\,m_{\mathrm{e}}$'); a[1].plot([r['q'] for r in p['honey']], [r['v'] * un / 1e6 for r in p['honey']], 'o', c=B, **PT); a[1].plot([r['q'] for r in p['squares']], [r['v'] * un / 1e6 for r in p['squares']], 's', c=O, **PT)
a[1].set(xlim=(0, .105), ylim=(0, 1.55), xlabel=r'$qb$ (momentum transfer)', ylabel=r'speed ($10^6$ m/s)'); a[1].legend(loc='upper left', bbox_to_anchor=(.07, 1.0)); mark(a); save(f, 'race')

# ---- 4: the wall
f, a = frame(2, 6.6, gap=.30); A = w['angles']; a[0].plot(A['deg'], A['cone'], c=B, label='cone'); a[0].plot(A['deg'][::3], A['bridges'][::3], 'o', c=B, **{**PT, 'ms': 4.2}, label='hoppings')
a[0].set(xlim=(0, 90), ylim=(0, 1.08), xticks=range(0, 91, 15), xlabel=r'$\theta$ (degrees)', ylabel=r'$T$'); a[0].legend(loc='upper right', bbox_to_anchor=(1.0, .97))
D = np.linspace(.5, 100, 400); Eo = .08
for V0, col, mk in ((.1, Y, 'o'), (.2, O, 's'), (.4, P, '^')):
    kap = np.sqrt(2 * .067 * ME * (V0 - Eo) * QE) / HB; T = 1 / (1 + V0**2 * np.sinh(np.minimum(kap * D * 1e-9, 300))**2 / (4 * Eo * (V0 - Eo))); a[1].semilogy(D, T, c=col, label=rf'ordinary electron, $V_0={V0}$ eV'); z = [r for r in w['walls'] if r[0] == V0]; a[1].semilogy([r[1] for r in z if r[3] > 1e-20], [r[3] for r in z if r[3] > 1e-20], mk, c=col, **PT); a[1].semilogy([r[1] for r in z], [r[2] for r in z], mk, c=B, **PT, label='honeycomb, all heights' if V0 == .1 else None)
a[1].axhline(1, c=B, lw=1.2); a[1].set(xlim=(0, 104), ylim=(1e-20, 1e2), xlabel=r'$D$ (nm)', ylabel=r'$T$ at $\theta=0$'); H, L = a[1].get_legend_handles_labels(); I = [L.index('honeycomb, all heights')] + [i for i, q in enumerate(L) if q.startswith('ordinary')]; a[1].legend([H[i] for i in I], [L[i] for i in I], loc='upper right', bbox_to_anchor=(1.01, .895), handlelength=1.2, handletextpad=.4, labelspacing=.12, fontsize=8.8); mark(a, low=(0, 1)); save(f, 'wall')

# ---- 5: once around the tip
f, a = plt.subplots(2, 1, figsize=(4.6, 8.0), gridspec_kw={'height_ratios': [1.5, 1]}); f.subplots_adjust(hspace=.26); N = x['turning']['N']; ang = np.array(x['turning']['angle']); cm = plt.get_cmap('twilight_shifted'); a[0].imshow(cm((ang.T + pi) / 2 / pi), origin='lower', extent=(-1, 1, -1, 1), interpolation='bilinear', rasterized=True); im = plt.cm.ScalarMappable(plt.Normalize(-pi, pi), cm)
for k1, k2, tu in x['turning']['tiles']: col, name = ((O, r'$+1$') if tu > 0 else (P, r'$-1$')); a[0].plot(tu * 2 / 3, -tu * 2 / 3, 'o', mfc='white', mec=col, mew=2, ms=9); a[0].text(tu * 2 / 3 + .09, -tu * 2 / 3 + .08, name, color='white', fontsize=13, ha='left', va='bottom', bbox=dict(fc=col, ec='none', pad=1.6))
a[0].set(xlabel=r'$k_1/\pi$', ylabel=r'$k_2/\pi$', aspect='equal'); cb = f.colorbar(im, ax=a[0], fraction=.046, pad=.03, ticks=[-pi, 0, pi]); cb.ax.set_yticklabels([r'$-\pi$', '0', r'$\pi$']); cb.set_label(r'direction of $h$', labelpad=-4)
u = np.linspace(0, 1, 50); a[1].plot(u, 1 - u, c=B, label=r'$1-m/E$'); z = [(r[1] / np.hypot(1.5 * r[0], r[1]), r[2] / pi) for r in l['raised']]; a[1].plot(*zip(*z), 'o', c=B, **PT, label='product of overlaps'); a[1].plot([0], [l['loops']['first'] / pi], 'D', c=O, **{**PT, 'ms': 6}, label=r'$m=0$', clip_on=False, zorder=6); a[1].set(xlim=(0, 1), ylim=(0, 1.08), xlabel=r'$m/E$', ylabel=r'$\gamma/\pi$'); a[1].legend(loc='upper right'); mark(a, low=(1,), box=(0,)); save(f, 'berry')

# ---- 6: the ladder that starts at zero
f, a = frame(2, 7.2, gap=.28); T = np.array([r[0] for r in s['ladder']]); u = np.linspace(0, 15.5, 200); col = (O, B, G, P, Y)
for n in range(5): a[0].plot(u, v * np.sqrt(2 * QE * HB * u * n) / QE, c=col[n], lw=1.2); a[0].plot(T, [r[1][n] for r in s['ladder']], 'o', c=col[n], **{**PT, 'ms': 4.4}, clip_on=False, zorder=5); a[0].text(15.8, v * np.sqrt(2 * QE * HB * 15.5 * n) / QE, rf'$N={n}$', va='center', ha='left', color=col[n], fontsize=10.5)
a[0].set(xlim=(0, 15.5), ylim=(-.012, .30), xlabel=r'$B$ (tesla)', ylabel=r'$E_N$ (eV)'); a[0].text(.03, .86, 'points: hoppings\n' + r'lines: $v\sqrt{2e\hbar BN}$', transform=a[0].transAxes, va='top', fontsize=9.8); u = np.linspace(0, .08, 5)
for n, C, one in s['count']: cc = col[min(abs(int(C) // 2 if C > 0 else (-int(round(C))) // 2), 4)]; a[1].plot(u, one + round(C) * u, c=O if C > 0 else P, lw=1.3); a[1].text(.0815, one + round(C) * .08, rf'$C={round(C):+d}$', va='center', ha='left', fontsize=10.5, color=O if C > 0 else P)
a[1].plot([1 / 15] * len([r for r in s['chern'] if abs(r[0]) < 4]), [1 + r[0] / 15 for r in s['chern'] if abs(r[0]) < 4], 'o', c=K, **PT, label=r'$C$ from the states', zorder=6); a[1].set(xlim=(0, .08), ylim=(.55, 1.45), xlabel=r'$\varphi$', ylabel=r'$n$ in the gaps'); a[1].legend(loc='upper left', bbox_to_anchor=(.07, 1.0), handletextpad=.1); mark(a, low=(), right=()); save(f, 'ladder')

# ---- 7: a mass, and two halves
f, a = frame(2, 6.6, gap=.32); q = np.linspace(-.45, .45, 400)
for m, cc in ((.4, G), (.2, B), (.1, Y)):
    for name, sg, mk in (('first', 1, 'o'), ('second', -1, 's')): r = next(r for r in x['density'] if r['m'] == m and r['tip'] == name); a[0].plot(q, sg * 2.25 * m / (2 * (2.25 * q * q + m * m)**1.5) / 10, c=cc, lw=1.3, ls='-' if sg > 0 else (0, (4, 2)), label=rf'$m={m}\,t$' if sg > 0 else None); a[0].plot(r['q'][::3], np.array(r['F'][::3]) / 10, mk, c=cc, **{**PT, 'ms': 3.6, 'mew': 1.0})
a[0].axhline(0, c=S, lw=.6); a[0].set(xlim=(-.45, .45), ylim=(-12.5, 12.5), xlabel=r'$q_xb$', ylabel=r'$\mathcal{F}$  $(10\,b^2)$'); a[0].legend(loc='upper right'); a[0].text(.03, .80, 'first tip', transform=a[0].transAxes, fontsize=10); a[0].text(.03, .16, 'second tip', transform=a[0].transAxes, fontsize=10)
z = sorted(r for r in h['valleys'] if r[0] > 0); a[1].plot([0] + [r[0] for r in z], [.5] + [r[1] for r in z], c=O, lw=.9, ls=':'); a[1].plot([0] + [r[0] for r in z], [-.5] + [r[2] for r in z], c=P, lw=.9, ls=':'); a[1].plot([r[0] for r in z], [r[1] for r in z], 'o', c=O, **PT, label=r'$C_{\mathbf{K}}$'); a[1].plot([r[0] for r in z], [r[2] for r in z], 's', c=P, **PT, label=r"$C_{\mathbf{K}'}$"); a[1].plot([r[0] for r in z], [r[1] + r[2] for r in z], 'D', c=K, **{**PT, 'ms': 4.2}, label='sum'); a[1].plot([0, 0], [.5, -.5], '*', c=K, ms=10, clip_on=False, zorder=7, label=r'$\pm\frac{1}{2}$')
a[1].axhline(0, c=S, lw=.6); a[1].set(xlim=(0, .42), ylim=(-.68, .68), xlabel=r'$m/t$', ylabel='contribution of a tip'); a[1].legend(loc='center right', bbox_to_anchor=(1.0, .66), ncol=2, columnspacing=1.0, handletextpad=.2); mark(a, low=(), right=()); save(f, 'halves')

# ---- 8: two streets on a border
f, a = frame(2, 6.6, gap=.30); r = d['bands'][1]; m = r['m']; u = np.linspace(-.065, .065, 200)
for val, cc, mk in ((1, O, 'o'), (-1, P, 's')): a[0].plot(u, -val * 1.5 * u + m * m / 2, c=cc, lw=1.3, label=('first valley, ' if val > 0 else 'second valley, ') + (r'$-\hbar vq_x+E_0$' if val > 0 else r'$+\hbar vq_x+E_0$')); z = [q for q in r['points'] if q[0] == val and q[3] > .5 and abs(q[2]) < m * .999]; a[0].plot([q[1] for q in z], [q[2] for q in z], mk, c=cc, **PT)
top = np.sqrt((1.5 * u)**2 + m * m); a[0].fill_between(u, top, .15, color='#e3e8ec', lw=0); a[0].fill_between(u, -top, -.15, color='#e3e8ec', lw=0); a[0].plot(u, top, c=S, lw=.9); a[0].plot(u, -top, c=S, lw=.9); a[0].text(0, .125, 'states of the two sheets', ha='center', va='center', fontsize=9.5, color='#4a545b'); a[0].set(xlim=(-.065, .065), ylim=(-.15, .15), xlabel=r'$q_xb$', ylabel=r'$E/t$'); a[0].legend(loc='lower center', bbox_to_anchor=(.5, 1.0), ncol=2, handlelength=1.5, columnspacing=1.0, handletextpad=.5)
u = np.linspace(0, .22, 10); a[1].plot(u, u / .75, c=B, label=r'$2m/\hbar v$'); a[1].plot([r['m'] for r in d['bands']], [r['fall'] for r in d['bands']], 'o', c=B, **PT, label='hoppings'); a[1].set(xlim=(0, .22), ylim=(0, .32), xlabel=r'$m/t$', ylabel=r'fall of the density $\times\, b$'); a[1].legend(loc='upper left', bbox_to_anchor=(.07, 1.0)); mark(a, box=(0,)); save(f, 'streets')

# ---- 9: the jump and the half between
f, a = frame(2, 5.8, gap=.34); z = np.array(h['moment']); a[0].step([-9.6, -8, 0, 8, 9.6], [0, 0, -1, 1, 0], where='pre', c=B, lw=1.2); a[0].plot(z[:, 0], z[:, 1], 'o', c=B, **PT, label='from the states'); hal = [r for r in z if abs(abs(r[1]) - .5) < .01 or r[0] == 0]; a[0].plot([r[0] for r in hal], [r[1] for r in hal], '*', c=O, ms=11, zorder=6, label='gap closed'); a[0].axhline(0, c=S, lw=.6); a[0].set(xlim=(-9.6, 9.6), ylim=(-1.3, 1.3), xlabel=r'$\delta/t_0$', ylabel=r'$C$', yticks=[-1, -.5, 0, .5, 1]); a[0].legend(loc='upper left', bbox_to_anchor=(.07, .99), handletextpad=.2)
z = np.array(h['winding']); a[1].plot([0, 1, 1, 2], [1, 1, 0, 0], c=B, lw=1.2); a[1].plot(z[:, 0], z[:, 1], 'o', c=B, **PT, label='integral of the curve'); a[1].plot([1], [.5], '*', c=O, ms=11, zorder=6, label='zero on the curve'); a[1].set(xlim=(0, 2), ylim=(-.12, 1.2), xlabel=r'$m$ of Lecture 1', ylabel='winding number', yticks=[0, .5, 1]); a[1].legend(loc='upper right', handletextpad=.2); mark(a, low=(1,)); save(f, 'jump')

# ---- 10: the mass that a turning electron shows
f, a = frame(1, 3.3); u = np.linspace(0, 7.6, 200); a[0].plot(u, HB * np.sqrt(pi * u * 1e16) / v / ME, c=B, label=r'$\hbar\sqrt{\pi n_{\mathrm{s}}}/v$'); a[0].plot([r[0] for r in c['mass']], [r[2] for r in c['mass']], 'o', c=B, **PT, label='hoppings'); a[0].axhline(.067, c=O, lw=1.3, ls=(0, (5, 2.4)), label='gallium arsenide'); a[0].set(xlim=(0, 7.6), ylim=(0, .085), xlabel=r'$n_{\mathrm{s}}$ ($10^{12}$ cm$^{-2}$)', ylabel=r'$M_{\mathrm{c}}/m_{\mathrm{e}}$'); a[0].legend(loc='lower right'); save(f, 'cyclotron')

# ---- 11: light
f, a = frame(2, 6.0, gap=.32); z = np.array(g['curve']); u = np.linspace(0, 3.4, 100); pa = pi * g['alpha']; a[0].plot(u, 100 * pa * (1 + u * u / 81), c=B, label=r'$\pi\alpha\,[1+(\hbar\omega/3t)^2]$'); a[0].axhline(100 * pa, c=S, lw=1, ls=':', label=r'$\pi\alpha$'); z = z[z[:, 0] <= 3.2]; a[0].plot(z[:, 0], 100 * z[:, 1], 'o', c=B, **PT, label='hoppings'); a[0].axvspan(1.65, 3.1, color='#fff3cf', lw=0, zorder=0); a[0].text(2.37, 2.235, 'visible', ha='center', fontsize=9.5, color='#8a6a14'); a[0].set(xlim=(0, 3.4), ylim=(2.2, 2.75), xlabel=r'$\hbar\omega$ (eV)', ylabel=r'$A$ (%)'); a[0].legend(loc='upper left', bbox_to_anchor=(.07, 1.0))
z = np.array(g['layers']); a[1].plot(z[:, 0], 100 * (1 - pa * z[:, 0]), c=B, label=r'$1-j\,\pi\alpha$'); a[1].plot(z[:, 0], 100 * z[:, 1], 'o', c=B, **PT, label='sheet after sheet', clip_on=False, zorder=5); a[1].set(xlim=(0, 5), ylim=(87, 101), xlabel=r'number of sheets $j$', ylabel='light that passes (%)'); a[1].legend(loc='upper right'); mark(a, low=(1,)); save(f, 'light'); print('11 figures')
