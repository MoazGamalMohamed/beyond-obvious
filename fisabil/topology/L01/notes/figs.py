"""figs.py: all data figures of the notes of Lecture 1, drawn from the files written by sim/hallbar.py, sim/winding.py, sim/ring.py.
   python figs.py SIMDIR OUTDIR        (SIMDIR holds gate.npz, winding.json, ring.json)
Symbols are those of the notes: R_H, E_F, nu, sigma, P(W=1), delta A, m, W, phi, rho, s_k, Phi, n, psi, J, tau, w, t_w."""
import sys, json, math, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
SIM, OUT = sys.argv[1], sys.argv[2]; B, O, G, K = '#0b5fa5', '#c4470f', '#17845a', '#222222'
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True, 'xtick.minor.visible': True, 'ytick.minor.visible': True, 'xtick.major.size': 5, 'ytick.major.size': 5, 'xtick.minor.size': 2.5, 'ytick.minor.size': 2.5, 'legend.frameon': False, 'legend.fontsize': 9.5, 'lines.linewidth': 1.5, 'lines.markersize': 4.6, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
h, e, kB, mu0 = 6.62607015e-34, 1.602176634e-19, 1.380649e-23, 4e-7 * np.pi; RK = h / e**2


def frame(n, height, share=True, **k):
    f, a = plt.subplots(n, 1, figsize=(4.6, height), sharex=share, squeeze=False, **k); a = a[:, 0]
    if n > 1:
        for i, x in enumerate(a): x.text(.018, .955, f'({"abc"[i]})', transform=x.transAxes, va='top', ha='left', fontsize=11.5)
    return f, a


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


# 1. Hall resistance of three dirty chips
g = np.load(f'{SIM}/gate.npz'); E = g['E'] * 1e3; RH = g['RH']; f, (a, b) = frame(2, 6.0)
f.subplots_adjust(hspace=.07); ok = E >= 5
for c, r, l, ls in zip((B, O, G), RH, ('chip 1', 'chip 2', 'chip 3'), ('-', '--', '-.')): a.plot(E[ok], r[ok] / 1e3, c=c, label=l, ls=ls)
a.plot(E[ok], g['classical'][ok] / 1e3, c='#777777', ls=':', lw=1.4, label=r'$B/(n_e e)$')
for N in (1, 2, 3): a.text(30.3, RK / 2 / N / 1e3, rf'$h/{2 * N}e^2$', va='center', fontsize=10.5)
a.set(xlim=(5, 30), ylim=(0, 24), ylabel=r'$R_H\ (\mathrm{k}\Omega)$'); a.legend(loc='upper right')
for c, r, mk in zip((B, O, G), RH, 'os^'):
    N = np.clip(np.rint(RK / 2 / r), 1, 4); d = abs(r * 2 * N / RK - 1); b.semilogy(E[ok], np.maximum(d, 2e-16)[ok], mk, c=c, ms=3.4, mfc='white' if mk != 'o' else c, mew=1)
b.set(ylim=(1e-16, 3), xlabel=r'$E_F\ (\mathrm{meV})$', ylabel=r'$|R_H\,\nu e^2/h-1|$'); b.yaxis.set_major_locator(matplotlib.ticker.LogLocator(numticks=6)); save(f, 'hall')

# 2. noise on the circle
w = json.load(open(f'{SIM}/winding.json')); n = w['noise']; s = np.array(n['sigma']); S = np.linspace(.02, 1, 400); f, (a, b) = frame(2, 5.6); f.subplots_adjust(hspace=.07)
low = lambda x, M=6: 1 - np.exp(-1 / x**2) * sum((1 / x**2)**k / math.factorial(k) for k in range(2 * M + 1))
a.plot(S, 1 - np.exp(-1 / S**2), c=K, lw=1.2, label=r'$1-e^{-1/\sigma^2}$'); a.plot(S, np.clip(low(S), 0, 1), c='#777777', ls='--', lw=1.2, label='lower bound, $M=6$'); a.plot(s, n['P1shift'], 's', c=O, mfc='white', mew=1.1, label='counted, $M=0$'); a.plot(s, n['P1'], 'o', c=B, label='counted, $M=6$')
a.set(ylim=(0, 1.25), xlim=(0, 1), ylabel=r'$P(W=1)$'); a.legend(loc='lower right')
b.plot(s, n['Astd_theory'], c=K, lw=1.2, label=r'$\sqrt{2\sigma_1^2+182\,\sigma_1^4}$'); b.plot(s, n['Astd'], 'o', c=B, label='counted, $M=6$'); b.set(ylim=(0, 1.2), xlabel=r'$\sigma$', ylabel=r'$\delta A/\pi$'); b.legend(loc='lower right'); save(f, 'noise')

# 3. shifted circle
q = w['shift']; m = np.array(q['m']); f, (a, b) = frame(2, 5.9, share=False); f.subplots_adjust(hspace=.28); M = np.linspace(-2, 2, 2001)
a.plot(M[abs(M) < 1], 0 * M[abs(M) < 1] + 1, c=K, lw=1.2, label='formula'); [a.plot(M[k], 0 * M[k], c=K, lw=1.2) for k in (M > 1, M < -1)]; a.plot(m, q['integral'], 's', c=O, mfc='white', mew=1.1, ms=6, label='integral'); a.plot([x for x, c in zip(m, q['counted']) if c is not None], [c for c in q['counted'] if c is not None], 'o', c=B, ms=3.2, label='counted'); a.set(xlim=(-2, 2), ylim=(-.18, 1.42), xlabel=r'$m$', ylabel=r'$W$', yticks=(0, .5, 1)); a.legend(loc='upper right', ncol=3, columnspacing=1.0, handletextpad=.4)
t = np.linspace(0, 2 * np.pi, 4001)
for mm, c, ls in ((.88, B, '-'), (1.12, O, '--')): b.plot(t / np.pi, (1 + mm * np.cos(t)) / (1 + mm**2 + 2 * mm * np.cos(t)), c=c, ls=ls, label=rf'$m={mm}$')
b.set(xlim=(0, 2), ylim=(-12, 12), xlabel=r'$t/\pi$', ylabel=r'$d\varphi/dt$'); b.legend(loc='upper right'); save(f, 'shift')

# 4. winding number of p(rho e^{it}) and the roots
q = w['poly']; rho = np.array(q['R']); f, (a, b) = frame(2, 6.6, share=False, gridspec_kw={'height_ratios': [1, 1.35]}); f.subplots_adjust(hspace=.26)
a.step(rho, q['W'], where='mid', c=B, label=r'counted'); [a.axvline(x, c=O, ls='--', lw=1.1, label=r'$|z_k|$' if i == 0 else None) for i, x in enumerate(sorted({round(np.hypot(*z), 6) for z in q['roots']}))]
a.set(xlim=(0, 2), ylim=(-.3, 3.7), yticks=(0, 1, 2, 3), xlabel=r'$\rho$', ylabel=r'$W$'); a.yaxis.set_minor_locator(matplotlib.ticker.NullLocator()); a.legend(loc='center right', bbox_to_anchor=(1.0, .42))
for r, c, ls in ((.5, G, '-.'), (1.0, B, '-'), (1.2106, O, '--')): z = r * np.exp(1j * t); p = z**3 + z + 1; b.plot(p.real, p.imag, c=c, ls=ls, label=rf'$\rho={r:.4g}$')
b.plot(0, 0, '+', c=K, ms=11, mew=1.6); b.set(xlim=(-3, 6.4), ylim=(-3, 3), xlabel=r'$\mathrm{Re}\,p$', ylabel=r'$\mathrm{Im}\,p$'); b.legend(loc='upper right', fontsize=9); save(f, 'poly')

# 5. how much flux a state with fixed n can bear
r = json.load(open(f'{SIM}/ring.json')); q = r['growth']; f, (a, b) = frame(2, 5.7, share=False); f.subplots_adjust(hspace=.28); a.axhline(0, c='#999999', lw=.8); F = np.linspace(.9, 1.4, 200); k1 = 2 * np.pi / q['L']; Q = k1 * F; A2 = 1 - Q * Q; a.plot(F, -(k1**2 + A2) + np.sqrt(4 * Q * Q * k1**2 + A2**2), c=K, lw=1.2, label='formula'); a.plot(q['flux'], q['rate'], 'o', c=B, label='simulation'); a.axvline(q['fc'], c=O, ls='--', lw=1.1, label=r'$\Phi_c$')
a.set(xlim=(.9, 1.4), xlabel=r'$\Phi/\Phi_0$', ylabel=r'$s_1$'); a.legend(loc='upper left', bbox_to_anchor=(.06, 1.0)); q = r['ramp']; b.step(q['flux'], q['n'], where='post', c=B, label='simulation'); X = np.linspace(0, 5, 2001); b.plot(X, np.rint(X), c='#777777', ls=':', lw=1.3, label='lowest energy'); [b.axvline(q['fc'] + j, c=O, ls='--', lw=1.1, label=r'$j+\Phi_c/\Phi_0$' if j == 0 else None) for j in range(4)]
b.set(xlim=(0, 5), ylim=(-.3, 5.3), xlabel=r'$\Phi/\Phi_0$', ylabel=r'$n$'); b.legend(loc='upper left', bbox_to_anchor=(.06, 1.0), frameon=True, framealpha=1, edgecolor='white', fancybox=False); save(f, 'ramp')

# 6. the heated spot
q = r['heat']; fr = q['frames']; T = np.array([x['tau'] for x in fr]); k = (T >= 0) & (T <= 120); Q = 2 * np.pi / q['L']; f, (a, b, c) = frame(3, 6.4); f.subplots_adjust(hspace=.08); a.plot(T[k], np.array([x['amin'] for x in fr])[k], c=B); b.step(T[k], np.array([x['n'] for x in fr])[k], where='post', c=B); c.plot(T[k], np.array([x['J'] for x in fr])[k], c=B, label='simulation'); c.axhline(Q * (1 - Q * Q), c=K, ls='--', lw=1.1, label=r'$Q(1-Q^2)$')
for x in (a, b, c): x.axvline(q['slip'], c=O, ls=':', lw=1.2)
a.set(ylabel=r'$\min_x|\psi|$', ylim=(0, 1.15), xlim=(0, 120)); b.set(ylabel=r'$n$', ylim=(-.2, 1.35), yticks=(0, 1)); b.yaxis.set_minor_locator(matplotlib.ticker.NullLocator()); c.set(ylabel=r'$J$', ylim=(-.02, .36), xlabel=r'$\tau$'); c.legend(loc='upper right'); save(f, 'heat')

# 7. waiting time for one slip by heat alone: aluminium wire of side w at T = 1 K
Tk, Tc, Hc0, xi0, t_at = 1.0, 1.18, 10.5e-3, 1600e-9, 1e-12; W = np.linspace(4e-9, 24e-9, 300); x = Tk / Tc; Hc = Hc0 * (1 - x * x); xi = .855 * np.sqrt(xi0 * W / (1 - x)); dF = 8 * np.sqrt(2) / 3 * Hc**2 / (2 * mu0) * W**2 * xi; L10 = np.log10(t_at) + dF / (kB * Tk) / np.log(10); f, (a,) = frame(1, 3.2)
a.plot(W * 1e9, L10, c=B); [a.axhline(y, c='#777777', ls='--', lw=1) for y in (np.log10(3.156e7), 17.6)]; a.text(4.6, np.log10(3.156e7) + 1.2, 'one year', fontsize=10); a.text(4.6, 18.9, 'age of the universe', fontsize=10); a.set(xlim=(4, 24), ylim=(-13, 45), xlabel=r'$w\ (\mathrm{nm})$', ylabel=r'$\log_{10}(t_w/1\ \mathrm{s})$'); save(f, 'wait'); print('crosses one year at w = %.1f nm, the age of the universe at %.1f nm' % (np.interp(7.5, L10, W) * 1e9, np.interp(17.6, L10, W) * 1e9))
