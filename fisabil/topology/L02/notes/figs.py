"""figs.py: all data figures of the notes of Lecture 2, drawn from the files written by sim/xy.py, sim/vortex.py and sim/sheet.py.
   python figs.py SIMDIR OUTDIR        (SIMDIR holds mc.json, corr.json, warm.npz, vortex.json, sheet.npz)
Symbols are those of the notes: J, T, r, a, R, E, L, J_s, eta, K, y, l, n_v (vortices per site), H, H_c1, xi_0, lambda, psi."""
import sys, json, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
SIM, OUT = sys.argv[1], sys.argv[2]; B, O, G, K, P = '#0b5fa5', '#c4470f', '#17845a', '#222222', '#7a4fa3'; TC = .8929
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'legend.frameon': False, 'legend.fontsize': 9.5, 'lines.linewidth': 1.5, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})


def frame(n, height, share=True, **k):
    f, a = plt.subplots(n, 1, figsize=(4.6, height), sharex=share, squeeze=False, **k); a = a[:, 0]
    if n > 1:
        for i, x in enumerate(a): x.text(.018, .955, f'({"abc"[i]})', transform=x.transAxes, va='top', ha='left', fontsize=11.5)
    return f, a


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


# 1. agreement of two arrows at the distance r: powers below T_c, exponentials above
q = json.load(open(f'{SIM}/corr.json')); mc = json.load(open(f'{SIM}/mc.json')); f, (a,) = frame(1, 3.5)
Lm = max(r['L'] for r in mc); js = lambda T: np.interp(T, *zip(*sorted((r['T'], r['rho']) for r in mc if r['L'] == Lm)))
for r, c, m in zip(q, (B, G, O, P), 'os^D'):
    x = np.arange(len(r['G'])); y = np.array(r['G']); k = (x > 0) & (y > 2e-3); a.loglog(x[k], y[k], m, c=c, ms=4, mfc='white', mew=1, label=rf'$k_BT={r["T"]}\,J$')
    X = np.geomspace(1, len(y) - 1, 200)
    if r['T'] < TC: e = r['T'] / (2 * np.pi * r['rho']); i = 6; a.loglog(X, y[i] * (X / i) ** -e, c=c, lw=1.2, label=r'$\propto r^{-\eta}$' if r is q[0] else None)
    else: g = r['A'] * np.exp(-X / r['xi']) / X ** .5; a.loglog(X[g > 2e-3], g[g > 2e-3], c=c, lw=1.2, ls='--', label=r'$\propto e^{-r/\xi}/\sqrt{r}$')
h, l = a.get_legend_handles_labels(); o = [l.index(t) for t in l if 'propto' not in t] + [l.index(t) for t in l if 'propto' in t]
a.set(xlim=(1, len(q[0]['G']) - 1), ylim=(2e-3, 1.5), xlabel=r'$r/a$', ylabel=r'$\langle\cos[\theta(\mathbf{r})-\theta(0)]\rangle$'); a.legend([h[i] for i in o], [l[i] for i in o], loc='lower left'); save(f, 'corr')

# 2. the energy of one vortex
v = json.load(open(f'{SIM}/vortex.json')); d = v['disc']; R = np.array(d['R']); f, (a,) = frame(1, 3.3); X = np.geomspace(6, 160, 50)
a.semilogx(R, d['E'], 'o', c=B, mfc='white', mew=1.2, label='relaxed arrows'); a.semilogx(X, np.pi * np.log(X) + np.mean(np.array(d['E'])[-3:] - np.pi * np.log(R[-3:])), c=K, lw=1.2, label=r'$\pi J\ln(R/a)+E_c$')
a.set(xlim=(6, 160), xlabel=r'$R/a$', ylabel=r'$E/J$'); a.legend(loc='upper left'); save(f, 'vortex')

# 3. stiffness against temperature, and where it meets the line
f, (a, b) = frame(2, 6.4, share=False); f.subplots_adjust(hspace=.27); Ls = sorted({r['L'] for r in mc}); T = np.linspace(0, 1.6, 100); a.plot(T, 2 * T / np.pi, c=K, lw=1.2, label=r'$2k_BT/\pi$'); a.plot(T[T < .8], 1 - T[T < .8] / 4, c='#777777', ls=':', label=r'$J-k_BT/4$'); X, Y = [], []
for L, c, m in zip(Ls, (P, G, B, O, K), 'os^Dv'):
    r = sorted((r for r in mc if r['L'] == L), key=lambda r: r['T']); t = np.array([x['T'] for x in r]); y = np.array([x['rho'] for x in r]); a.errorbar(t, y, [x['drho'] for x in r], fmt=m + '-', c=c, ms=3.6, mfc='white', mew=1, lw=.9, label=rf'$L={L}\,a$')
    z = y - 2 * t / np.pi; i = [k for k in range(len(z) - 1) if z[k] > 0 >= z[k + 1]][0]; X.append(L); Y.append(t[i] + (t[i + 1] - t[i]) * z[i] / (z[i] - z[i + 1]))
a.set(xlim=(0, 1.5), ylim=(0, 1.15), xlabel=r'$k_BT/J$', ylabel=r'$J_s/J$'); a.legend(loc='center left', bbox_to_anchor=(.005, .53), fontsize=8.5, labelspacing=.32); x = 1 / np.log(np.array(X)) ** 2; b.plot(x, Y, 'o', c=B, mfc='white', mew=1.2, label='meeting point'); b.axhline(TC, c=O, ls='--', lw=1.2, label=r'$T_c$'); b.set(xlim=(0, .25), ylim=(.88, 1.0), xlabel=r'$1/\ln^2(L/a)$', ylabel=r'$k_BT/J$'); b.legend(loc='upper left', bbox_to_anchor=(.1, 1)); save(f, 'stiff')

# 4. the flow of Kosterlitz
f, (a,) = frame(1, 3.5); u = np.linspace(.3, np.pi / 2, 300); s = lambda u: 2 * u - np.pi * np.log(u); a.plot(u, np.sqrt((s(u) - s(np.pi / 2)) / (2 * np.pi ** 3)), c=K, lw=1.6, label=r'$T=T_c$')
for i, (k, r) in enumerate(sorted(v['flow']['lines'].items(), key=lambda z: float(z[0]))):
    x = float(k); K_, y = np.array(r['K']), np.array(r['y'])
    if abs(x - 1) > 1e-3:
        c = B if x < 1 else O; a.plot(1 / K_, y, c=c, ls='-' if x < 1 else '--', lw=1.2, label=(r'$T<T_c$' if x < 1 else r'$T>T_c$') if (x < 1 and i == 0) or x > 1.2 else None)
        X, Y = 1 / K_, y; s_ = np.concatenate([[0], np.cumsum(np.hypot(np.diff(X) / 1.6, np.diff(Y) / .14))]); s_ = np.where((X < 2.2) & (Y < .14), s_, np.nan); t = np.nanmax(s_) * .55; j = int(np.nanargmin(abs(s_ - t))); j2 = min(j + 1, len(X) - 1)
        if np.nanmax(s_) > .05: a.annotate('', (X[j2], Y[j2]), (X[j - 1], Y[j - 1]), arrowprops=dict(arrowstyle='-|>', color=c, lw=0, mutation_scale=11))
X = np.linspace(.6, 2.2, 200); a.plot(X, np.exp(-np.pi ** 2 / 2 / X), c='#777777', ls='-.', lw=1.1, label=r'$y=e^{-\pi^2K/2}$')
a.axvline(np.pi / 2, c='#777777', ls=':', lw=1.1); a.set(xlim=(.6, 2.2), ylim=(0, .16), xlabel=r'$1/K$', ylabel=r'$y$'); a.legend(loc='upper right'); save(f, 'flow')

# 5. one sample while it is warmed: vortices per site, and two pictures
w = np.load(f'{SIM}/warm.npz'); V, Tw = w['V'], w['T']; f, (a, b, c) = frame(3, 11.2, share=False, gridspec_kw={'height_ratios': [.62, 1, 1]}); f.subplots_adjust(hspace=.3)
for L, col, m in ((Ls[-1], B, 'o'),): r = sorted((r for r in mc if r['L'] == L and r['nv'] > 1e-6), key=lambda r: r['T']); a.semilogy([x['T'] for x in r], [x['nv'] for x in r], m, c=col, mfc='white', mew=1.1, label=rf'$L={L}\,a$')
a.axvline(TC, c=O, ls='--', lw=1.2, label=r'$T_c$'); a.set(xlim=(.3, 1.5), xlabel=r'$k_BT/J$', ylabel=r'$n_v$'); a.legend(loc='lower right')
for x, t in ((b, .8), (c, 1.15)):
    i = int(np.argmin(abs(Tw - t))); A = w['a'][i]; n = A.shape[0]; X, Y = np.meshgrid(np.arange(n), np.arange(n)); x.quiver(X[::1, ::1], Y[::1, ::1], np.cos(A), np.sin(A), color='#8a98a3', scale=62, width=.0022, pivot='mid', headwidth=4)
    for s_, mk, cl in ((1, 'o', O), (-1, 's', B)): I, Jx = np.where(V[i] == s_); x.plot(Jx + .5, I + .5, mk, c=cl, ms=5.2, mfc=cl if s_ > 0 else 'white', mew=1.4, label=rf'$n={s_:+d}$')
    x.set(xlim=(-.5, n - .5), ylim=(-.5, n - .5), aspect='equal', xlabel=r'$x/a$', ylabel=r'$y/a$'); x.texts[0].set_position((0, 1.035)); x.texts[0].set_va('center'); x.legend(loc='lower right', bbox_to_anchor=(1.015, .985), ncol=2, columnspacing=1, handletextpad=.1, borderaxespad=0); x.set_title(rf'$k_BT={t}\,J$', fontsize=11, pad=5, x=.09, ha='left')
save(f, 'pairs')

# 6. superconducting square in a rising field
s = np.load(f'{SIM}/sheet.npz', allow_pickle=True); f, (a, b) = frame(2, 7.2, share=False, gridspec_kw={'height_ratios': [.7, 1]}); f.subplots_adjust(hspace=.24)
a.step(s['H'], s['N'], where='post', c=B, label='vortices'); k = float(s['kappa']); g = [x for x in v['gl'] if x['kappa'] == k][0]['e'] / (2 * k * k); a.axvline(g, c=O, ls='--', lw=1.2, label=r'$H_{c1}$'); a.legend(loc='upper left', bbox_to_anchor=(.07, 1)); a.set(xlim=(0, .55), ylim=(0, 100), xlabel=r'$H/H_{c2}$', ylabel=r'$N$'); print('H_c1/H_c2 = %.3f from the energy of one vortex at kappa = %g; first vortex at %.3f' % (g, k, s['H'][np.flatnonzero(s['N'] > 0)[0]])); i = int(s['show']); p = b.imshow(s['f2'][i], origin='lower', extent=[0, s['side'], 0, s['side']], cmap='cividis', vmin=0, vmax=1, interpolation='bicubic'); b.texts[0].set_color('white'); b.set(xlabel=r'$x/\xi_0$', ylabel=r'$y/\xi_0$'); f.colorbar(p, ax=b, label=r'$|\psi|^2$', fraction=.046, pad=.03); save(f, 'sheet')
