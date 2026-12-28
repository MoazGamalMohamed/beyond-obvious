"""figs.py: all figures of the notes of Lecture 24, drawn from the files written by the programs in sim/ (ladder, pump, sphere, balance, glass, wire, jet, problems) and from sim/measured.json (points read off printed curves).
   python figs.py SIMDIR OUTDIR
Symbols are those of the notes: k_z (momentum along the field, an angle), E (energy, in units of t_2), E_0 (level zero), E_1 (first turning level), B (magnetic field), phi (flux through a cell, in units of h/e), l (magnetic length), v and v_z (speeds across and along the axis), chi (hand of a point),
n (filled levels per cell), dn/dt (electrons that cross, per cell and per hbar/t_2), theta (angle between the two fields or between current and field), mu and mu_0 (surface of the sea with and without field), B_Q (field above which only the chiral level is filled), sigma_chi (extra conductivity), sigma_1 (its weak-field formula at B = B_Q),
sigma_SS (formula of Son and Spivak), tau (time between two collisions), tau_chi (time between two leaks), G (conductance of the wire), N_phi (flux quanta along the wire), omega_c tau (angle turned between two collisions), R_m and R_e (what the pair on the middle line and the pair on the edge read, divided by the current, in units of rho_par = the resistivity along the field), m (magnetic moment of the packet), Ec = electric field, P (share of the electrons that jump), rho_xx, rho_yx (resistivity along and across the current, in units of 1/sigma_0)."""
import os, sys, json, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, matplotlib.ticker
SIM, OUT = sys.argv[1], sys.argv[2]; B, O, G, K, P, S, Y = '#0b5fa5', '#c4470f', '#17845a', '#222222', '#7a4fa3', '#8a9299', '#a8761a'; J = lambda n: json.load(open(f'{SIM}/{n}.json')); PI = np.pi
MEAS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'sim', 'measured.json')))
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'legend.frameon': False, 'legend.fontsize': 9.5, 'lines.linewidth': 1.5, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
PT = dict(ls='', mfc='white', mew=1.2, ms=5); DOT = (0, (1, 2)); DASH = (0, (4, 3)); PAD = dict(fc='white', ec='none', pad=1.2, alpha=.85); KZ, EF = r'$k_z$', r'$\mathcal{E}$'


def frame(n, height, w=4.6, gap=.30, **k):
    f, a = plt.subplots(n, 1, figsize=(w, height), squeeze=False, **k); f.subplots_adjust(hspace=gap); return f, a[:, 0]


def mark(a, low=(), right=()):
    for i, x in enumerate(a): x.text(.982 if i in right else .018, .045 if i in low else .955, f'({"abcde"[i]})', transform=x.transAxes, va='bottom' if i in low else 'top', ha='right' if i in right else 'left', fontsize=11.5, zorder=9, color=K, bbox=PAD)


def save(f, name): f.savefig(f'{OUT}/{name}.pdf', dpi=400); f.savefig(f'{OUT}/{name}.png', dpi=200); plt.close(f)


def turn(x, last=True): x.set_xlim(-PI, PI); x.set_xticks([-PI, 0, PI]); x.set_xticklabels([r'$-\pi$', '0', r'$\pi$'] if last else []); x.set_xlabel(KZ if last else '')


L, U, H, A, W, T, Q, D = (J(n) for n in ('ladder', 'pump', 'sphere', 'balance', 'wire', 'jet', 'problems', 'glass')); t1, t2, t3 = .5, 1., 1.3; zero = lambda k, phi: 1 - abs(t1 + PI * phi * t3 + t2 * np.exp(1j * np.asarray(k)))

# ---- 1: the levels of the crystal, the first turning level, the number of filled levels
f, a = frame(3, 9.4, gap=.33); k, E = np.array(L['kz']), np.array(L['E']); x = a[0]
for j in range(E.shape[1]): x.plot(k, E[:, j], c=S, marker='.', ls='', ms=1.6, zorder=1)
z = zero(k, 1 / L['q']); x.plot(k[k <= 0], z[k <= 0], c=O, zorder=3); x.plot(k[k >= 0], z[k >= 0], c=B, zorder=3); x.axhline(0, c=K, lw=.6, ls=DOT); x.set(ylim=(-.95, .95), ylabel='$E$'); turn(x); x.text(-2.48, -.24, r'$\chi=+1$', color=O, bbox=PAD, ha='center'); x.text(2.48, -.24, r'$\chi=-1$', color=B, bbox=PAD, ha='center'); x.text(0, -.72, '$E_0$', ha='center', bbox=PAD)
r = np.array(L['table']); x = a[1]; x.plot(r[:, 0], (r[:, 6] * r[:, 7]) ** .5 / r[:, 8], c=G, marker='D', **PT); x.axhline(1, c=K, lw=1, zorder=1); x.set(xlim=(0, .09), ylim=(.8, 1.06), xlabel=r'$\phi$', ylabel='numbers / formula'); x.tick_params(axis='x', pad=6); x.plot(r[:, 0], -r[:, 2] / r[:, 5], c=O, marker='o', **PT); x.text(.045, .885, '$E_1$', color=G, ha='center'); x.text(.070, .945, r'$\mathrm{d}E_0/\mathrm{d}k_z$', color=O, ha='center')
c = np.array(Q['count']); x = a[2]; p = np.linspace(0, .14, 3); x.plot(p, 0 * p + 2, c=S); x.plot(p, 2 - p, c=P); x.plot(c[:, 0], c[:, 1], c=S, marker='s', **PT); x.plot(c[:, 0], c[:, 2], c=P, marker='^', **PT); x.set(xlim=(0, .14), ylim=(1.84, 2.04), xlabel=r'$\phi$', ylabel='$n$'); x.text(.09, 2.012, r'$k_z=0,\ C=0$', color=K, ha='center'); x.text(.062, 1.90, r'$k_z=\pi,\ C=-1$', color=P, ha='center'); mark(a, low=(1, 2)); save(f, 'ladder')

# ---- 2: the pump: the sea before and after the push; the rates and the law
F = U['film']; k0, e = np.array(F['k0']), np.array(F['E']); k0 = (k0 + PI) % (2 * PI) - PI; f, a = frame(2, 6.6, gap=.30); x = a[0]; q = np.linspace(-PI, PI, 400); x.plot(q, zero(q, 1 / F['q']), c=S, lw=1, zorder=1); x.axhline(0, c=K, lw=.6, ls=DOT)
for j, c, m, l in ((0, S, 'o', 'before'), (48, B, 'o', 'after')):
    top = e[j].max(1); kk = (k0 - j * F['dk'] + PI) % (2 * PI) - PI; on = abs(top - zero(kk, 1 / F['q'])) < .03; x.plot(kk[on], top[on] + (0 if j else -.0), marker=m, ls='', ms=3.4 if j else 5.5, mfc=B if j else 'white', mec=c, mew=1., zorder=3 if j else 2)
x.set(ylim=(-.8, .75), ylabel='$E$'); turn(x); x.text(0, -.33, 'before', color=S, ha='center'); x.text(-1.95, .42, 'after', color=B, ha='center')
x = a[1]; r = [w for w in U['table'] if w[2] == 'along']; z = np.array([w[1] / w[0] / 2 / PI for w in r]); q = np.array([1e-4, 1e-3]); x.plot(q, q, c=K, lw=1, zorder=1); x.plot(z, z * [w[3] for w in r], c=O, marker='o', **{**PT, 'ms': 8}); x.plot(z, z * [w[4] for w in r], c=B, marker='D', **{**PT, 'ms': 3.6})
x.set(xscale='log', yscale='log', xlim=(7e-5, 7e-4), ylim=(7e-5, 7e-4), xlabel=r'$\phi\,|\dot k_z|/2\pi$', ylabel=r'$|\mathrm{d}n_\chi/\mathrm{d}t|$'); [(getattr(x, f'{w}axis').set_major_locator(matplotlib.ticker.FixedLocator([1e-4, 2e-4, 4e-4])), getattr(x, f'{w}axis').set_major_formatter(matplotlib.ticker.FixedFormatter([r'$10^{-4}$', r'$2\times10^{-4}$', r'$4\times10^{-4}$'])), getattr(x, f'{w}axis').set_minor_formatter(matplotlib.ticker.NullFormatter())) for w in 'xy']; x.text(3.4e-4, 1.35e-4, r'$\chi=+1$', color=O); x.text(3.4e-4, 1.05e-4, r'$\chi=-1$', color=B); x.plot(3.05e-4, 1.42e-4, c=O, marker='o', **{**PT, 'ms': 8}); x.plot(3.05e-4, 1.11e-4, c=B, marker='D', **{**PT, 'ms': 3.6}); mark(a); save(f, 'pump')

# ---- 3: weak field: the ball of filled states
f, a = frame(1, 3.3); x = a[0]; th = np.linspace(0, 180, 181); u = H['rows'][0]['formula']
for c, s, l in ((O, 1, '+1'), (B, -1, '-1')): x.plot(th, s * np.cos(np.radians(th)), c=c); x.text(24 if s > 0 else 24, s * .62, rf'$\chi={l}$', color=c, ha='center')
for w in H['rows']: x.plot(w['angle'], w['rate'] / u, c=O if w['chi'] > 0 else B, marker='o' if not w['moment'] else 's', **PT, zorder=4)
x.axhline(0, c=K, lw=.6, ls=DOT); x.set(xlim=(-4, 184), ylim=(-1.15, 1.15), xlabel=r'$\theta$ (degrees)', ylabel=r'$(\mathrm{d}n_\chi/\mathrm{d}t)\,/\,(e^2\mathcal{E}B/h^2)$'); x.set_xticks([0, 45, 90, 135, 180])
for y, m, l in ((.93, 'o', r'without $\mathbf{m}$'), (.70, 's', r'with $\mathbf{m}$')): x.plot(72, y, c=K, marker=m, **PT); x.text(77, y, l, va='center', fontsize=10)
save(f, 'sphere')

# ---- 4: the width of the glass: the surface and the extra conductivity in every field
r = np.array(D['rows']); f, a = frame(2, 6.2, gap=.08, sharex=True); b = r[:, 0]; x = a[0]; x.plot(b, r[:, 1], c=B); x.set(ylabel=r'$\mu/\mu_0$', ylim=(0, 1.15)); q = np.linspace(1, 3, 50); s1 = np.array(D['weak'])[-1] / b[-1] ** 2; x.axvline(1, c=K, lw=.6, ls=DOT); x.text(1.03, .12, r'$B_{\mathrm{Q}}$')
x = a[1]; x.plot(b, r[:, 3] / s1, c=K, lw=1.8, zorder=3); x.plot(b, np.array(D['weak']) / s1, c=O, ls=DASH, zorder=2); x.plot(b, np.array(D['strong']) / s1, c=G, ls=DASH, zorder=2); x.axvline(1, c=K, lw=.6, ls=DOT); x.text(1.40, 2.9, r'$\sigma_\chi$', color=K); x.set(xlabel=r'$B/B_{\mathrm{Q}}$', ylabel=r'$\sigma_\chi/\sigma_1$', xlim=(0, 3), ylim=(0, 10.5)); x.text(2.30, 4.2, r'$\propto B^2$', color=O); x.text(2.12, 8.2, r'$\propto B$', color=G, ha='right'); mark(a, right=(0,)); save(f, 'glass')

# ---- 5: Boltzmann's equation: the extra conductivity against the formula of Son and Spivak
f, a = frame(1, 3.3); x = a[0]; q = np.linspace(0, .055, 3)
for n, c, m, s in (('with_it', O, 'o', 11 / 15), ('without_it', B, 's', 7 / 15)): x.plot(q, 1 - s * q, c=c, zorder=1); x.plot([1 / w[0] for w in Q['moment'][n]], [w[1] for w in Q['moment'][n]], c=c, marker=m, **PT)
x.set(xlim=(0, .055), ylim=(.955, 1.005), xlabel=r'$\tau/\tau_\chi$', ylabel=r'$\sigma_\chi/\sigma_{\mathrm{SS}}$'); x.text(.034, .9865, r'$1-\frac{7}{15}\,\tau/\tau_\chi$', color=B); x.text(.012, .972, r'$1-\frac{11}{15}\,\tau/\tau_\chi$', color=O); save(f, 'boltzmann')

# ---- 6: the angle between the current and the field
r = np.array(Q['angle']); f, a = frame(2, 5.6, gap=.08, sharex=True); th = np.linspace(0, 180, 181); c, s = np.cos(np.radians(th)), np.sin(np.radians(th)); d = r[6, 1] - r[0, 1]
a[0].plot(th, r[6, 1] - d * c * c, c=B); a[0].plot(r[:, 0], r[:, 1], c=B, marker='o', **PT); a[1].plot(th, -d * s * c, c=O); a[1].plot(r[:, 0], r[:, 3], c=O, marker='s', **PT); a[1].axhline(0, c=K, lw=.6, ls=DOT); a[0].set(ylabel=r'$\rho_{xx}$', ylim=(.5, 1.05), xlim=(-4, 184)); a[1].set(ylabel=r'$\rho_{yx}$', xlabel=r'$\theta$ (degrees)', ylim=(-.28, .28)); a[1].set_xticks([0, 45, 90, 135, 180]); mark(a); save(f, 'angle')

# ---- 7: the wire of forty floors
f, a = frame(1, 3.6); x = a[0]; n = np.array(W['N'], float); g = W['G']; m = lambda k: np.array([np.mean(v) for v in g[k]]); s = lambda k: np.array([np.std(v) / len(v) ** .5 for v in g[k]]); x.plot(n, n, c=G, zorder=1); q = np.array(W['golden']); x.plot(n, q, c=O, zorder=1)
x.plot(n, m('clean 0.0'), c=G, marker='D', **{**PT, 'ms': 7}); x.errorbar(n, m('smooth 0.15'), s('smooth 0.15'), c=B, marker='o', capsize=2, elinewidth=1, **{**PT, 'ms': 4}); x.errorbar(n, m('sharp 0.6'), s('sharp 0.6'), c=O, marker='s', capsize=2, elinewidth=1, **PT)
x.set(xlim=(-.3, n.max() + .4), ylim=(-.3, n.max() + .8), xlabel=r'$N_\phi$', ylabel=r'$G\;(e^2/h)$'); x.text(5.0, 7.0, r'$N_\phi$', color=G); x.text(7.1, 2.4, r'$N_\phi\,/\,(1+L/\ell_\chi)$', color=O)
for y, c, m, l, k in ((9.9, G, 'D', 'clean', 7), (9.0, B, 'o', 'long range', 4), (8.1, O, 's', 'short range', 5)): x.plot(.55, y, c=c, marker=m, **{**PT, 'ms': k}); x.text(.95, y, l, va='center', color=c, fontsize=10)
save(f, 'wire')

# ---- 8: the plate: lines of the current for two fields, the two voltages
f, a = frame(3, 9.3, gap=.30, gridspec_kw=dict(height_ratios=[1, 1, 1.25])); X, M = np.array(T['x']), np.array(T['turn']); AA = T['shape'][0]
for x, m in ((a[0], 0.), (a[1], 5.)):
    i = int(abs(M - m).argmin()); [x.plot(np.r_[X, AA - X[::-1]], np.r_[l, l[::-1]], c=B, lw=1.1) for l in T['lines'][i]]; x.set(xlim=(0, AA), ylim=(-.5, .5), xlabel='$x/w$', ylabel='$y/w$', aspect='equal'); x.text(.5, .955, rf'$\omega_{{\mathrm{{c}}}}\tau={m:.0f}$', transform=x.transAxes, ha='center', va='top', bbox=PAD, zorder=9); x.set_yticks([-.5, 0, .5])
r = np.array(T['rows']); x = a[2]; q = r[:, 0]; x.plot(q, r[:, 4], c=O); x.plot(q, r[:, 5], c=B); x.plot(q, r[:, 2], c=O, marker='s', **PT); x.plot(q, r[:, 3], c=B, marker='o', **PT); x.set(yscale='log', xlim=(-.2, 10.3), ylim=(5e-5, 40), xlabel=r'$\omega_{\mathrm{c}}\tau$', ylabel=r'$R_{\mathrm{m}},\ R_{\mathrm{e}}\ \ (\rho_\parallel)$'); x.text(7.2, 13, r'$R_{\mathrm{m}}$', color=O); x.text(7.2, 1.1e-2, r'$R_{\mathrm{e}}$', color=B); mark(a, low=(2,)); save(f, 'plate')

# ---- 9: what the two pairs measured, and the metal behind them
f, a = frame(3, 9.0, gap=.30)
for x, n, lim, tx in ((a[0], 'Bi', 2, 'Bi'), (a[1], 'Na3Bi', 12, r'Na$_3$Bi')):
    m = MEAS[n]; x.plot(m['B'], np.array(m['spine']) / m['spine'][0], c=O, marker='s', lw=1, **{**PT, 'ls': '-'}); x.plot(m['B'], np.array(m['edge']) / m['edge'][0], c=B, marker='o', lw=1, **{**PT, 'ls': '-'}); x.set(xlabel='$B$ (T)', ylabel=r'$R(B)/R(0)$', xlim=(-lim / 40, None)); x.text(.5, .94, tx, transform=x.transAxes, ha='center', va='top')
a[0].set_ylim(0, 5); a[1].set_ylim(0, 1.15); mb = MEAS['Bi']; a[0].text(mb['B'][-2], mb['spine'][-2] / mb['spine'][0] - .75, r'$R_{\mathrm{m}}$', color=O, ha='center'); a[0].text(mb['B'][-2], .45, r'$R_{\mathrm{e}}$', color=B, ha='center'); mn = MEAS['Na3Bi']; a[1].text(mn['B'][3] + .6, mn['spine'][3] / mn['spine'][0] + .02, r'$R_{\mathrm{m}}$', color=O); a[1].text(mn['B'][3] - .3, mn['edge'][3] / mn['edge'][0] - .12, r'$R_{\mathrm{e}}$', color=B, ha='right'); x = a[2]
for n, c, mk, tx, p in (('Bi', S, 'D', 'Bi', (4.3, 1.20)), ('GdPtBi', G, '^', 'GdPtBi', (6.4, .64)), ('Na3Bi', P, 'o', r'Na$_3$Bi', (9.4, .17))): h = T['found'][n]; x.plot(h['B'], h['rho'], c=c, marker=mk, lw=1, **{**PT, 'ls': '-'}); x.text(*p, tx, color=K if n == 'Bi' else c)
x.set(xlabel='$B$ (T)', ylabel=r'$\rho_\parallel(B)/\rho_\parallel(0)$', xlim=(-.3, None), ylim=(0, 1.5)); x.axhline(1, c=K, lw=.6, ls=DOT); mark(a, low=(1, 2)); save(f, 'witness')

# ---- 10: the jump
f, a = frame(1, 3.3); x = a[0]; q = np.linspace(.6, 9, 200); r = np.array(Q['jump'])
for n, c, m in ((1, B, 'o'), (2, O, 's')): x.plot(q, np.exp(-2 * PI * n / q), c=c); w = r[r[:, 0] == n]; x.plot(w[:, 1], w[:, 2], c=c, marker=m, **PT)
x.set(xlim=(0, 9), ylim=(0, .55), xlabel=r'$\mathcal{E}/(vB)$', ylabel='$P$'); x.text(5.2, .33, '$N=1$', color=B, ha='right'); x.text(6.2, .10, '$N=2$', color=O); save(f, 'jump')
