"""figs.py: all figures of the notes of Lecture 12, drawn from the files written by the programs in sim/ (walk, hills, lakes, ring, bar, dust).
   python figs.py SIMDIR OUTDIR
Symbols are those of the notes: x, y (place on the sheet), l (magnetic length), omega_c (cyclotron frequency), V (height of the ground = potential energy), E (energy), tau (time), theta (angle turned around a hill), L (number of cells on a side),
mu (height of the water = Fermi level), P (probability that water wins), Delta (spread of the winning height), n (number of full steps), Q (charge carried by one flux quantum), N_e (electrons), nu (electrons per seat), R_H and R_xx (Hall and longitudinal resistance), V_0 (height of the hills)."""
import sys, json, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
SIM, OUT = sys.argv[1], sys.argv[2]; B, O, G, K, P, S = '#0b5fa5', '#c4470f', '#17845a', '#222222', '#7a4fa3', '#8a9299'; J = lambda n: json.load(open(f'{SIM}/{n}.json')); Z = lambda n: np.load(f'{SIM}/{n}.npz'); pi = np.pi
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'legend.frameon': False, 'legend.fontsize': 9.5, 'lines.linewidth': 1.5, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
PT = dict(ls='', mfc='white', mew=1.2, ms=5); GROUND = LinearSegmentedColormap.from_list('ground', ['#1f5f8b', '#8fb8cf', '#f1f0ec', '#d7b98a', '#8a5a24'])     # valley, middle, hill


def frame(n, height, w=4.6, side='lll', ink='k' * 4, **k):
    f, a = plt.subplots(n, 1, figsize=(w, height), squeeze=False, **k); a = a[:, 0]
    if n > 1:
        f.subplots_adjust(hspace=.30)
        for i, x in enumerate(a): x.text(.982 if side[i] == 'r' else .018, .955, f'({"abcd"[i]})', transform=x.transAxes, va='top', ha='right' if side[i] == 'r' else 'left', fontsize=11.5, zorder=9, color=ink[i])
    return f, a


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


# ---- 1: three waves on a ground: where they go, and how fast
w, g = J('walk'), Z('walk'); l, om = w['l'], w['w']; V = g['ground'].T; nx, ny = w['NX'], w['NY']; ext = (0, nx / l, 0, ny / l); T = np.arange(w['FRAMES']) * w['TIME'] / (w['FRAMES'] - 1)
f, a = plt.subplots(2, 1, figsize=(4.9, 6.1), gridspec_kw={'height_ratios': [1, 1.15]}); f.subplots_adjust(hspace=.34)
im = a[0].imshow(V, origin='lower', extent=ext, cmap=GROUND, vmin=-.55, vmax=.55, interpolation='bilinear'); a[0].contour(np.linspace(*ext[:2], nx), np.linspace(*ext[2:], ny), V, levels=np.arange(-.45, .5, .1), colors='k', linewidths=.35, alpha=.55, linestyles='-')
C = (B, O, P); path = np.array(w['path']); post = g['post'].T
a[0].contourf(np.linspace(*ext[:2], nx), np.linspace(*ext[2:], ny), post, levels=[.5, 2 * abs(post).max() + 1], colors=['#444444'])
past = next(i for i, q in enumerate(path[2]) if q[1] < 6 and q[0] < 12)          # the third wave has passed the post; later it is spread along the whole wall and its mean place means nothing
for p, c in zip((path[0], path[1], path[2][:past]), C): a[0].plot(p[:, 0], p[:, 1], c=c, lw=2.2); a[0].plot(p[0, 0], p[0, 1], 'o', c=c, **PT)
a[0].set(xlabel=r'$x/\ell$', ylabel=r'$y/\ell$', aspect='equal'); cb = f.colorbar(im, ax=a[0], pad=.02, fraction=.027); cb.set_label(r'$V/\hbar\omega_c$'); cb.ax.minorticks_off()
for k, (c, xy, v, sg, lab) in enumerate(((B, w['hill'], w['slope'][0], 1, 'hill'), (O, w['valley'], w['slope'][1], -1, 'valley'))):
    p = path[k] - np.array(xy); th = np.unwrap(np.arctan2(p[:, 1], p[:, 0])); th -= th[0]; r = np.hypot(*p[0]); a[1].plot(om * T, th / 2 / pi, 'os'[k], c=c, **{**PT, 'ms': 3.6}, markevery=4, label=f'around the {lab}: wave'); a[1].plot(om * T, sg * v * T / r / 2 / pi, c=c, lw=1.1, label=r'$\pm\,|\nabla V|\,\tau\,/\,(2\pi\,eB\,r)$' if k == 0 else None)
a[1].axhline(0, c=K, lw=.6); a[1].set(xlabel=r'$\omega_c\tau$', ylabel=r'$\theta/2\pi$', xlim=(0, om * T[-1]), ylim=(-1.5, 1.95)); a[1].legend(loc='upper left', bbox_to_anchor=(.06, 1.0))
for i, x in enumerate(a): x.text(.018, .955, f'({"ab"[i]})', transform=x.transAxes, va='top', fontsize=11.5, zorder=9)
save(f, 'walk')

# ---- 2: all states of a rough ground
h, q = J('hills'), Z('hills'); om = h['w']; n0 = h['S']; V, R, E = q['V'], q['R'], q['E']; mean = np.einsum('xy,xyk->k', V, R) / R.sum((0, 1)); l = h['l']; f, a = plt.subplots(2, 1, figsize=(4.4, 8.0), gridspec_kw={'height_ratios': [1, 1.15]}); f.subplots_adjust(hspace=.24)
u = np.array([-.42, .42]); a[0].plot(u, u, c=K, lw=1, label=r'$E=\frac{1}{2}\hbar\omega_c+\langle V\rangle$'); a[0].plot(mean / om, E / om, 'o', c=B, **{**PT, 'ms': 3.2, 'mew': .8}, label='225 states'); a[0].set(xlabel=r'$\langle V\rangle/\hbar\omega_c$', ylabel=r'$(E-\frac{1}{2}\hbar\omega_c)/\hbar\omega_c$'); a[0].legend(loc='lower right')
ext = (0, n0 / l, 0, n0 / l); vm = np.abs(V).max() / om; a[1].imshow(V.T / om, origin='lower', extent=ext, cmap=GROUND, vmin=-vm, vmax=vm, interpolation='bilinear'); X = np.linspace(0, n0 / l, n0)
for k, c in ((9, '#c4470f'), (112, '#222222'), (215, '#5b1f8a')):
    D = R[:, :, k].T.astype(float); a[1].contourf(X, X, D, levels=[.35 * D.max(), 2 * D.max()], colors=[c], alpha=.55); a[1].contour(X, X, V.T, levels=[mean[k]], colors=[c], linewidths=1, linestyles='--')
a[1].set(xlabel=r'$x/\ell$', ylabel=r'$y/\ell$', aspect='equal')
for i, x in enumerate(a): x.text(.018, .965, f'({"ab"[i]})', transform=x.transAxes, va='top', fontsize=11.5, zorder=9)
save(f, 'hills')

# ---- 3: the height at which water wins
d = J('lakes'); f, a = frame(2, 6.3); C = (S, G, P, O, B)
for n, c in zip(d['sizes'], C): x = np.sort(d['levels'][str(n)]); a[0].step(x, (np.arange(len(x)) + .5) / len(x), c=c, lw=1.4, label=rf'$L={n}$')
a[0].axhline(.5, c=K, lw=.6); a[0].axvline(0, c=K, lw=.6); a[0].set(xlim=(-1.3, 1.3), ylim=(0, 1), xlabel=r'$\mu/V_0$', ylabel=r'$P$'); a[0].legend(loc='lower right')
L, D = np.array(d['sizes'], float), np.array(d['spread']); N = np.array([len(d['levels'][str(int(n))]) for n in L]); a[1].errorbar(L, D, D / np.sqrt(2 * N), c=B, marker='o', **PT, elinewidth=1, label='simulation'); u = np.array([7, 150]); a[1].plot(u, D[-1] * (u / L[-1])**-.75, c=O, lw=1.1, label=r'$\propto L^{-3/4}$'); a[1].set(xscale='log', yscale='log', xlim=(7, 150), ylim=(.05, .7), xlabel=r'$L$', ylabel=r'$\Delta/V_0$'); a[1].set_xticks([10, 100]); a[1].legend(loc='upper right'); save(f, 'lakes')

# ---- 4: Laughlin's ring: who moves, and how much charge crosses
r = J('ring'); f, a = plt.subplots(2, 1, figsize=(4.6, 6.4)); f.subplots_adjust(hspace=.30); l = r['l']; n = 54; seat = 2 * pi * l / r['LX']; m = np.array(r['dirt']['move'][:n]) / seat; c = np.array(r['clean']['move'][:n]) / seat; k = np.arange(1, n + 1)
a[0].axhline(1, c=K, lw=.7); a[0].plot(k, c, 's', c=O, **{**PT, 'ms': 3.8}, label='clean ring'); a[0].vlines(k, 0, m, color=B, lw=1); a[0].plot(k, m, 'o', c=B, **{**PT, 'ms': 4.2}, label='ring with impurities'); a[0].axhline(0, c=K, lw=.6)
hi = max(m.max(), 1); a[0].set(xlim=(0, n + 1), ylim=(min(m.min(), 0) - .8, hi * 1.28), xlabel='number of the state', ylabel='step / width of a state'); a[0].legend(loc='upper right', ncol=2)
for key, c, lab in (('clean', O, 'clean ring'), ('dirt', B, 'ring with impurities')): z = r[key]['warm']; a[1].plot(z['N'], z['Q'], c=c, label=lab)
a[1].axhline(1, c=K, lw=.6, ls=':'); a[1].axhline(2, c=K, lw=.6, ls=':'); a[1].set(xlim=(0, 106), ylim=(-.05, 2.25), xlabel=r'$N_e$', ylabel=r'$Q/e$'); a[1].legend(loc='lower right')
for i, x in enumerate(a): x.text(.018, .955, f'({"ab"[i]})', transform=x.transAxes, va='top', fontsize=11.5, zorder=9)
save(f, 'ring')

# ---- 5: a bar with six contacts
b = J('bar'); f, a = plt.subplots(2, 1, figsize=(4.6, 5.8), sharex=True, gridspec_kw={'height_ratios': [1.5, 1]}); f.subplots_adjust(hspace=.09); E, H, X = (np.array(b[k]) for k in ('E', 'RH', 'RL'))
u = E >= .7; E, H, X = E[u], H[u], X[u]; a[0].plot(E, H, c=B, label='simulation')  # below .7 the bar is almost empty
for n in (1, 2, 3): a[0].plot([n - .5, n + .5], [1 / n] * 2, c=O, lw=1, ls=(0, (5, 3)), label=r'$1/n$' if n == 1 else None)
a[0].set(ylim=(0, 1.35), ylabel=r'$R_H\ (h/e^2)$'); a[0].legend(loc='upper right'); a[1].plot(E, X, c=B); a[1].set(ylim=(0, .2), xlim=(E.min(), E.max()), xlabel=r'$\mu/\hbar\omega_c$', ylabel=r'$R_{xx}\ (h/e^2)$')
for i, x in enumerate(a): x.text(.018, .955 if i == 0 else .93, f'({"ab"[i]})', transform=x.transAxes, va='top', fontsize=11.5, zorder=9)
save(f, 'bar')

# ---- 6: how much dirt?
d = J('dust'); f, a = frame(2, 6.6); nu, s = np.array(d['nu']), np.array(d['s']); v0 = np.array(d['spread'])
for i, c in zip((0, 2, 4, 6), (S, G, B, O)): a[0].plot(nu, s[i], c=c, label=rf'$V_0={v0[i]:.2g}\ \hbar\omega_c$'.replace('0.0032', '0.003').replace('0.032', '0.03').replace('0.19', '0.2'))
a[0].plot(nu, nu, c=K, lw=.7, ls=(0, (4, 3)), label=r'$\nu$'); a[0].set(xlim=(0, 2.6), ylim=(0, 2.7), xlabel=r'$\nu$', ylabel=r'$(h/e^2)/R_H$'); a[0].legend(loc='upper left', bbox_to_anchor=(.06, 1.0))
a[1].plot(v0, d['width'], marker='o', c=B, **{**PT, 'ls': '-', 'ms': 6}); a[1].axvline(d['KT'], c=O, lw=1.1, ls=(0, (5, 3))); a[1].axvline(.5, c=P, lw=1.1, ls=(0, (5, 3))); a[1].text(d['KT'] * 1.12, .76, r'$k_BT$', color=O, fontsize=11); a[1].text(.5 * .9, .76, r'$\frac{1}{2}\hbar\omega_c$', color=P, fontsize=11, ha='right')
a[1].set(xscale='log', xlim=(.002, 1), ylim=(-.03, .88), xlabel=r'$V_0/\hbar\omega_c$', ylabel='width of the plateau in $\\nu$'); save(f, 'dust'); print('6 figures')
