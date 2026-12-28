"""figs.py: all figures of the notes of Lecture 32, drawn from the files written by the programs in sim/ (ocean, gyro, magnon, loss).
   python figs.py SIMDIR OUTDIR
Symbols are those of the notes: f (Coriolis parameter), y (distance to the north), k_x (wave number along the equator), omega (frequency), h (extra height), x_c (place of the crest), P_edge (share of a vibration within three springs of the edge), kappa_xy (thermal Hall conductivity),
c_2 (weight), rho (Bose distribution), omega_1 / omega_2 (the two magnons), E (complex energy), P_n (weight of all states on place n), V_j (voltage of contact j). Units: ocean length L_e = sqrt(c/beta), time 1/sqrt(c beta); magnon energies in J S (ferromagnet) and J_0 S (altermagnet)."""
import json, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from scipy.special import spence
SIM, OUT = sys.argv[1], sys.argv[2]; B, O, G, K, P, S, Y = '#0b5fa5', '#c4470f', '#17845a', '#222222', '#7a4fa3', '#8a9299', '#a8761a'; J = lambda n: json.load(open(f'{SIM}/{n}.json')); PI = np.pi
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'legend.frameon': False, 'legend.fontsize': 9.5, 'lines.linewidth': 1.5, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
PT = dict(mfc='white', mew=1.2, ms=5); DASH = (0, (4, 3)); PAD = dict(fc='white', ec='none', pad=1.2, alpha=.85)


def frame(n, height, w=4.6, gap=.32, **k): f, a = plt.subplots(n, 1, figsize=(w, height), squeeze=False, **k); f.subplots_adjust(hspace=gap); return f, a[:, 0]


def mark(a, low=(), right=()):
    for i, x in enumerate(a): x.text(.982 if i in right else .018, .045 if i in low else .955, f'({"abcde"[i]})', transform=x.transAxes, va='bottom' if i in low else 'top', ha='right' if i in right else 'left', fontsize=11.5, zorder=9, bbox=PAD)


def save(f, name): f.savefig(f'{OUT}/{name}.pdf', dpi=400); f.savefig(f'{OUT}/{name}.png', dpi=200); plt.close(f)


# 1: profiles of f and the spectrum at the equator
o = J('ocean'); f, a = frame(2, 6.6, gap=.28, gridspec_kw=dict(height_ratios=[1, 1.7])); y = np.linspace(-4, 4, 41)
for (n, q), c, s in zip(o['profile'].items(), (K, B, O, G), ('-', '-', DASH, '-')): a[0].plot(y, q, color=c, ls=s, lw=1.7)
a[0].axhline(0, color=S, lw=.7); a[0].axvline(0, color=S, lw=.7); a[0].set(xlim=(-4, 4), ylim=(-3, 3), xlabel='$y/L_e$', ylabel='$f/\\sqrt{c\\beta}$')
for t, x, z, c in (('straight', 1.75, 2.5, K), ('smooth step', 3.1, 1.3, B), ('steeper step', -3.0, -2.55, O), ('crooked', -2.75, -1.15, G)): a[0].text(x, z, t, color=c, fontsize=9.5, ha='center')
k = np.linspace(-3, 3, 241); X = [q[0] for q in o['levels'] for _ in q[1]]; a[1].plot(X, [e for q in o['levels'] for e in q[1]], '.', color=S, ms=3.4)
a[1].plot(k[k > 0], k[k > 0], color=O, lw=2.2); a[1].plot(k, k / 2 + (k * k / 4 + 1) ** .5, color=B, lw=2.2); a[1].axhline(.8, color=K, lw=.9, ls=DASH)
a[1].text(1.05, .55, 'Kelvin', color=O); a[1].text(-1.75, .92, 'Yanai', color=B); a[1].text(-2.9, 3.12, 'gravity waves'); a[1].text(-1.0, .36, 'Rossby waves'); a[1].set(xlim=(-3, 3), ylim=(0, 3.4), xlabel='$k_xL_e$', ylabel='$\\omega/\\sqrt{c\\beta}$'); mark(a, right=(1,), low=(1,)); save(f, 'equator')

# 2: shape and motion of the wave
f, a = frame(3, 8.0, gap=.36, gridspec_kw=dict(height_ratios=[1, 1.1, 1.2])); F = np.array(o['film']['h'], float) / 100
for n, c, g in (('kelvin', O, lambda y: np.exp(-y * y / 2)), ('yanai', B, lambda y: -y * np.exp(.5 - y * y / 2))): q = o['shape'][n]; v = np.array(q['h']); w = g(y := np.linspace(-4, 4, 201)); v = v * np.sign(v @ g(np.array(q['y']))); a[0].plot(y, w, color=c); a[0].plot(q['y'], v, 'o', color=c, **PT)
a[0].set(xlim=(-4, 4), ylim=(-1.15, 1.25), xlabel='$y/L_e$', ylabel='$h$ (scaled)'); a[0].text(.9, .8, 'Kelvin', color=O); a[0].text(1.5, -.95, 'Yanai', color=B); a[0].axhline(0, color=S, lw=.7)
m = F[12]; a[1].imshow(m.T, origin='lower', extent=(0, o['film']['Lx'], -8, 8), cmap='RdBu_r', vmin=-.5, vmax=.5, aspect='auto', interpolation='bilinear'); a[1].contour(np.linspace(0, 46, F.shape[1]), np.linspace(-8, 8, F.shape[2]), F[0].T, [.3], colors=K, linewidths=1.1, linestyles='--'); a[1].axhline(0, color=K, lw=.6); a[1].set(xlabel='$x/L_e$', ylabel='$y/L_e$')
t = np.array(o['track']); s = t[:, 0] <= 36; a[2].plot(t[s, 0], t[s, 1], 'o', color=O, **PT); z = np.linspace(4, 36); a[2].plot(z, t[8, 1] + z - t[8, 0], color=K, lw=1.2, ls=DASH); a[2].set(xlim=(0, 36), ylim=(5, 48), xlabel='$t\\,\\sqrt{c\\beta}$', ylabel='$x_{\\mathrm{c}}/L_e$'); a[2].text(24, 26.5, 'slope 1'); mark(a); save(f, 'wave')

# 3: gyroscopes
g = J('gyro'); f, a = frame(3, 10.4, w=4.4, gap=.22, gridspec_kw=dict(height_ratios=[1.35, 1.35, 1]))
for i, (n, t) in enumerate((('honeycomb', 28), ('random', 28))):
    q = g[n]; p = np.array(q['P']); [a[i].plot(p[b, 0], p[b, 1], color='#c9cfd3', lw=.8, zorder=1) for b in q['bonds']]; u = np.array(q['frames'][t]) / 100; c = a[i].scatter(p[:, 0], p[:, 1], c=u, s=15, cmap='YlOrRd', vmin=0, vmax=1, edgecolors='#6b7479', linewidths=.35, zorder=2); a[i].plot(*p[q['start']], '*', color=B, ms=12, zorder=3); a[i].set(aspect='equal', xlim=(-13, 13), ylim=(-13, 13), xlabel='$x/a$', ylabel='$y/a$'); b = f.colorbar(c, ax=a[i], fraction=.045, pad=.02); b.set_label('$|\\psi|/|\\psi|_{\\max}$')
for n, c, m in (('honeycomb', B, 'o'), ('random', O, 's')): w = np.array(g[n]['f']); a[2].plot(w[:, 0], w[:, 1], m, color=c, ms=3.2, mfc='none', mew=.8, label=n)
a[2].axvspan(max(g[n]['gap'][0] for n in g), min(g[n]['gap'][1] for n in g), color='#ece3d6'); a[2].set(ylim=(0, 1.3), xlabel='$\\omega/\\Omega_g$', ylabel='$P_{\\mathrm{edge}}$'); a[2].legend(loc='upper right', ncol=2); mark(a); save(f, 'gyro')

# 4: weight and heat to the side
m = J('magnon'); f, a = frame(2, 6.0); q = np.logspace(-3, 2, 200); c2 = lambda q: (1 + q) * np.log((1 + q) / q) ** 2 - np.log(q) ** 2 - 2 * spence(1 + q); a[0].semilogx(q, c2(q), color=B); a[0].axhline(PI ** 2 / 3, color=K, lw=1, ls=DASH); a[0].text(2e-3, 3.4, '$\\pi^2/3$'); a[0].set(xlim=(1e-3, 1e2), ylim=(0, 3.8), xlabel='$\\rho$', ylabel='$c_2(\\rho)$')
a[1].plot(*np.array([[0, 0]] + m['curve']).T, color=B); a[1].plot(m['T'], m['pushed_heat'], 'o', color=O, **PT); a[1].text(.42, .1, 'curvature', color=B, ha='right'); a[1].text(1.05, .115, 'pushed states', color=O); a[1].set(xlim=(0, 1.6), ylim=(0, .23), xlabel='$k_{\\mathrm{B}}T/JS$', ylabel='$\\kappa_{xy}\\ (k_{\\mathrm{B}}JS/\\hbar)$'); mark(a, right=(0,), low=(0,)); save(f, 'heat')

# 5: the two magnons of an altermagnet
f, a = frame(3, 7.4, gap=.30, sharex=True); J0, J1, J2 = m['alter']['J']; k = np.linspace(0, PI, 200)
def two(kx, ky): A = 4 * J0 + 2 * J1 * (1 - np.cos(kx)) + 2 * J2 * (1 - np.cos(ky)); b = 4 * J0 + 2 * J2 * (1 - np.cos(kx)) + 2 * J1 * (1 - np.cos(ky)); g = 4 * J0 * np.cos(kx / 2) * np.cos(ky / 2); r = np.sqrt(((A + b) / 2) ** 2 - g * g); return r + (A - b) / 2, r - (A - b) / 2
for i, (n, kx, ky) in enumerate((('x', k, 0 * k), ('y', 0 * k, k), ('diagonal', k, k))):
    r = np.array(next(p for p in m['alter']['paths'] if p['name'] == n)['rows']); w = two(kx, ky); a[i].plot(k / PI, w[0], color=B); a[i].plot(k / PI, w[1], color=O, ls='-' if i < 2 else DASH); a[i].plot(r[:, 0] / PI, r[:, 1], 'o', color=B, **PT); a[i].plot(r[:, 0] / PI, r[:, 2], 's', color=O, mfc='none', mew=1.2, ms=5 if i < 2 else 8); a[i].set(xlim=(0, 1.02), ylim=(0, 6.8), ylabel='$\\hbar\\omega/J_0S$')
for i, (p, q) in enumerate((((.72, 5.6), (.72, 3.0)), ((.72, 3.0), (.72, 5.6)))): a[i].text(*p, '$\\omega_1$', color=B); a[i].text(*q, '$\\omega_2$', color=O)
a[2].text(.62, 3.6, '$\\omega_1=\\omega_2$'); [x.text(.5, .5, t, ha='center') for x, t in zip(a, ('$k_y=0$', '$k_x=0$', '$k_x=k_y$'))]; a[2].set_xlabel('$|k_x|/\\pi$ or $|k_y|/\\pi$'); mark(a); save(f, 'split')

# 6: loop, row and wall
l = J('loss'); r = l['row']; f, a = frame(2, 6.0); k = np.linspace(0, 2 * PI, 400); z = r['tR'] * np.exp(-1j * k) + r['tL'] * np.exp(1j * k); a[0].plot(z.real, z.imag, color=S, lw=1); p = np.array(r['ring']); a[0].plot(p[:, 0], p[:, 1], 'o', color=B, **PT); p = np.array(r['open']); a[0].plot(p[:, 0], p[:, 1], 's', color=O, mfc='white', mew=1.1, ms=4)
a[0].set(xlim=(-1.9, 1.9), ylim=(-1.0, 1.0), xlabel='$\\mathrm{Re}\\,E/t_R$', ylabel='$\\mathrm{Im}\\,E/t_R$'); a[0].text(1.05, .52, 'ring', color=B); a[0].text(0, .13, 'open row', color=O, ha='center'); n = np.arange(1, 41); w = np.array(r['place']); a[1].semilogy(n, w, 'o', color=O, **PT); j = 20; a[1].plot(n[5:36], w[j] * (r['tR'] / r['tL']) ** (n[5:36] - n[j]), color=K, ls=DASH, lw=1.2)
a[1].set(xlim=(0, 41), xlabel='$n$', ylabel='$P_n$', ylim=(1e-17, 3)); a[1].text(23, 3e-11, 'slope $\\ln(t_R/t_L)$'); mark(a); save(f, 'skin')

# 7: contacts and the exceptional point
f, a = frame(3, 8.4, gap=.36); V = l['hall']['V']; j = np.arange(1, 9); a[0].semilogy(j, .5 ** j, color=K, ls=DASH, lw=1.2); a[0].semilogy(j, V, 'o', color=B, **PT); a[0].set(xlim=(.5, 8.5), ylim=(2e-3, 1), xlabel='$j$', ylabel='$V_j\\,g/I$'); a[0].text(5, .06, '$2^{-j}$')
for i, (n, t) in enumerate((('round it', ''), ('beside it', ''))):
    q = np.array(l['ep'][n]['track']); x = a[i + 1]; [x.plot(q[:, b, 0], q[:, b, 1], color=c, lw=1.8) for b, c in ((0, B), (1, O))]; [x.plot(*q[0, b], 'o', color=c, ms=8, mfc='white', mew=1.6, zorder=4) for b, c in ((0, B), (1, O))]; [x.plot(*q[-1, b], 'x', color=c, ms=7, mew=1.8, zorder=5) for b, c in ((0, B), (1, O))]; x.set(xlabel='$\\mathrm{Re}\\,E$', ylabel='$\\mathrm{Im}\\,E$')
mark(a, right=(0,)); save(f, 'point')
