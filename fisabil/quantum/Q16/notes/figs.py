"""figs.py: the data figures of the notes of Lecture 16, drawn from the files that sim/pe.py, sim/photon.py and sim/h2.py write.
   python figs.py pe.json photon.json h2.json OUTDIR
Symbols are those of the notes: n (counting qubits), y (outcome), P(y) (its probability), p (extra counting qubits), N (passes, all together), sigma (error of the angle in radians), E (energy), S (readings), sigma_E (error of the energy). Points and bars: programs. Lines: the theorems."""
import json, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
A, F, H, OUT = *(json.load(open(f)) for f in sys.argv[1:4]), sys.argv[4]; B, O, V, P, K = '#0b5fa5', '#c4470f', '#17845a', '#6b3fa0', '#222222'
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True,
                     'ytick.right': True, 'xtick.minor.visible': True, 'ytick.minor.visible': True, 'xtick.major.size': 5, 'ytick.major.size': 5, 'xtick.minor.size': 2.5, 'ytick.minor.size': 2.5, 'legend.frameon': False, 'legend.fontsize': 9.5,
                     'legend.handlelength': 1.8, 'lines.linewidth': 1.4, 'lines.markersize': 4.6, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


def two(): f, x = plt.subplots(2, 1, figsize=(4.7, 6.4)); f.subplots_adjust(hspace=.32); return f, *x


def letter(x, t, X=.018, Y=.955): x.text(X, Y, f'({t})', transform=x.transAxes, va='top', ha='left', fontsize=11.5, color=K)


# 1 outcomes: phi = 0.3 with n = 4; the chance of an error above 1/2^n with p extra counting qubits
f, a, b = two(); n, phi = 4, .3; y = np.arange(16); d = 2 ** n * phi - y; law = np.sin(np.pi * d) ** 2 / (4 ** n * np.sin(np.pi * d / 2 ** n) ** 2)
a.bar(y, A['not'], .62, color=B, alpha=.45, label='program'); a.plot(y, law, 'o', mfc='none', mec=O, mew=1.4, ms=6, label='theorem'); a.axvline(2 ** n * phi, color=V, ls='--'); a.text(5.45, .60, r'$2^n\varphi=4.8$', color=V)
a.set(xlabel=r'outcome $y$', ylabel=r'$P(y)$', xlim=(-.6, 15.6), ylim=(0, 1), xticks=range(0, 16, 3)); a.xaxis.set_minor_locator(matplotlib.ticker.MultipleLocator(1)); a.legend(loc='upper right'); letter(a, 'a')
p = np.array([e[0] for e in A['extra']]); u = np.linspace(-.2, 5.2, 50); b.semilogy(u, 2 / np.pi ** 2 / 2 ** u, '-', color=V, label=r'$2/(\pi^2 2^p)$'); b.semilogy(u, 1 / (2 ** (u + 1) - 1), '--', color=K, label=r'bound $1/(2^{p+1}-1)$')
b.semilogy(p, [e[2] for e in A['extra']], 's', color=O, label='worst gate'); b.semilogy(p, [e[1] for e in A['extra']], 'o', color=B, label='mean'); b.set(xlabel=r'extra counting qubits $p$', ylabel=r'probability of an error above $1/2^n$', xlim=(-.3, 5.3), ylim=(1.5e-3, 2)); b.xaxis.set_minor_locator(matplotlib.ticker.NullLocator()); b.legend(loc='upper right'); letter(b, 'b', .018, .12)
save(f, 'outcomes')

# 2 photons: the error against the number of passes, and the same divided by the best possible value pi/N
f, a, b = two(); N = np.logspace(0, 3, 100); one, kit, six = (np.array(F[k]) for k in ('one', 'kitaev', 'six')); rare = lambda N: np.sqrt((1 + 1 / N) ** 2 - 1)
for x, s in ((a, lambda N: 1), (b, lambda N: N / np.pi)):
    x.loglog(N, s(N) / np.sqrt(N), '-', color=O, lw=1.2); x.loglog(N, s(N) * rare(N), '-', color=P, lw=1.2); x.loglog(N, s(N) * 1.56 * np.pi / N, '-', color=B, lw=1.2); x.loglog(N, s(N) * np.pi / N, '--', color=K, lw=1.2, label=r'$\pi/N$')
    x.loglog(one[:, 0], s(one[:, 0]) * one[:, 1], 's', color=O, label='one pass for each photon'); x.loglog(kit[:, 0], s(kit[:, 0]) * kit[:, 1], '^', color=P, label='one photon for each digit'); x.loglog(six[:, 0], s(six[:, 0]) * six[:, 1], 'o', color=B, label='six photons for each digit')
    x.loglog(six[:, 0], s(six[:, 0]) * six[:, 2], 'o', mfc='none', mec=B, ms=7, label='the same, published visibility'); x.set(xlabel=r'number of passes $N$', xlim=(1, 1000))
a.set(ylabel=r'$\sigma$ (rad)', ylim=(4e-3, 4)); b.set(ylabel=r'$N\sigma/\pi$', ylim=(.3, 30)); a.legend(loc='lower left', fontsize=8.6); letter(a, 'a', .93); letter(b, 'b'); save(f, 'photons')

# 3 hydrogen: the probability of every energy after S readings; the error of the energy against S with the smallest possible error (Fisher information)
f, a, b = two(); e = np.array(H['energy_axis'])
for s, c, l in (('100', O, ':'), ('500', P, '-'), ('2180', B, '-')): a.plot(e, H['curves'][s], l, color=c, label=f'$S={s}$', lw=1.1 if s == '100' else 1.5)
a.axvline(H['exact'], color=V, ls='--', lw=1.2, label='exact'); a.set(xlabel=r'energy $E$ (hartree)', ylabel='probability (highest value 1)', xlim=(-1.5, -.8), ylim=(0, 1.35)); a.legend(loc='upper right', ncol=2, fontsize=8.8); letter(a, 'a')
h1, h2, h3 = .79605, -.18092, -.32096; t = np.pi / 8 / h1; th = np.hypot(h1, h2) * t


def fisher(S, C, kmax=12):
    """smallest error of E: k = 1 ... kmax and beta = 0, pi/2 chosen at random; C(k) is the contrast"""
    I = 0
    for k in range(1, kmax + 1):
        for beta in (0, np.pi / 2): c = C(k); q = (1 + c * np.cos(k * th + beta)) / 2; I += (c * k * np.sin(k * th + beta) / 2) ** 2 / max(q * (1 - q), 1e-9)
    return 1 / t / np.sqrt(S * I / (2 * kmax))


S = np.logspace(2, 4, 50); R = np.array(H['runs']); b.loglog(S, fisher(S, lambda k: min(1, np.exp(-.17 * k + .17))), '-', color=B); b.loglog(S, fisher(S, lambda k: 1), '-', color=O); b.loglog(R[1:, 0], R[1:, 2], 'o', color=B, label='published errors of the gates'); b.loglog(2180, H['no_noise'][1], 's', color=O, label='no errors'); b.loglog(2186, .013, '^', color=V, ms=6, label='published value')
b.axhline(.0016, color=K, ls='--', lw=1.2, label='needed in chemistry'); b.set(xlabel=r'readings $S$', ylabel=r'$\sigma_E$ (hartree)', xlim=(300, 6000), ylim=(1e-3, 1), xticks=[500, 1000, 2000, 5000], xticklabels=['500', '1000', '2000', '5000']); b.xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter()); b.legend(loc='upper right', fontsize=8.8); letter(b, 'b'); save(f, 'hydrogen'); print('smallest possible errors at S = 2186:', fisher(2186, lambda k: min(1, np.exp(-.17 * k + .17))), fisher(2186, lambda k: 1))
