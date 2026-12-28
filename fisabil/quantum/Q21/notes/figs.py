"""figs.py: the data figures of the notes of Lecture 21, drawn from the files that sim/levels.py, sim/drive.py and sim/couple.py write.
   python figs.py levels.json drive.json couple.json paper1985.json OUTDIR
Symbols are those of the notes: I (current), E_J, E_C (energies of the junction and of the charge), n_g (outside charge), f_01, f_12 (steps of the ladder divided by h), P_k (probability of level k), T (length of the pulse), t (time), f (frequency of the wave), g (strength of the coupling). Points: programs or the measurement. Lines: the theorems."""
import json, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
L, D, C, M, OUT = *(json.load(open(f)) for f in sys.argv[1:5]), sys.argv[5]; B, O, V, P, K = '#0b5fa5', '#c4470f', '#17845a', '#6b3fa0', '#222222'
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True,
                     'ytick.right': True, 'xtick.minor.visible': True, 'ytick.minor.visible': True, 'xtick.major.size': 5, 'ytick.major.size': 5, 'xtick.minor.size': 2.5, 'ytick.minor.size': 2.5, 'legend.frameon': False, 'legend.fontsize': 9.5,
                     'legend.handlelength': 1.8, 'lines.linewidth': 1.4, 'lines.markersize': 4.6, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


def two(): f, x = plt.subplots(2, 1, figsize=(4.7, 6.4)); f.subplots_adjust(hspace=.32); return f, *x


def letter(x, t, X=.018, Y=.955): x.text(X, Y, f'({t})', transform=x.transAxes, va='top', ha='left', fontsize=11.5, color=K)


# 1 the junction of 1985: the three steps against the current; the measured peaks and the three computed currents
f, a, b = two(); R = L['berkeley']; I = np.array([r[0] for r in R])
for k, (c, t) in enumerate(zip((B, V, P), (r'$0\to1$', r'$1\to2$', r'$2\to3$'))): y = np.array([r[k + 1] if r[k + 1] else np.nan for r in R], float); a.plot(I, y, '-', color=c, label=t); a.plot(L['cross'][k], 2, 'o', color=c)
a.axhline(2, color=K, ls='--', lw=1); a.set(xlabel=r'current $I$ ($\mu$A)', ylabel='step of the ladder (GHz)', xlim=(30.38, 30.475), ylim=(1.7, 2.45)); a.legend(loc='upper right', ncol=3, columnspacing=1); letter(a, 'a')
m = np.array(M); b.plot(m[:, 0], m[:, 1], 'o', color=K, ms=2.6, label='measured (1985)'); pk = (30.4345, 30.4138, 30.3945)
for k, (c, y) in enumerate(zip((B, V, P), (3.3, 2.85, 2.4))):
    lo, hi = L['cross_lo'][k], L['cross_hi'][k]; e = np.hypot(.017, (hi - lo) / 2); b.errorbar(L['cross'][k], y, xerr=e, fmt='o', color=c, capsize=3, ms=4.6); b.plot([pk[k]] * 2, [(1.75, .98, .72)[k], y], ':', color=c, lw=1.1); print('transition', k, 'computed', L['cross'][k], '+-', round(e, 4), 'measured', pk[k]); assert abs(L['cross'][k] - pk[k]) < e
    b.text(30.361, y, (r'$0\to1$', r'$1\to2$', r'$2\to3$')[k], color=c, va='center')
b.axhline(0, color=K, lw=.7); b.set(xlabel=r'current $I$ ($\mu$A)', ylabel='relative change of the escape rate', xlim=(30.355, 30.48), ylim=(-.6, 4.25)); b.legend(loc='upper right'); letter(b, 'b'); save(f, 'berkeley')

# 2 the transmon: the first step against the outside charge for two ratios; the charge dispersion and the anharmonicity against the ratio, f_01 kept at 5 GHz
f, a, b = two()
for r, c, ls in (('1', O, '-'), ('5', P, '--'), ('50', B, '-.')): y = np.array(L['ng'][r]); a.plot(y[:, 0], (y[:, 2] - y[:, 1]) / np.mean([(y[40, 2] - y[40, 1]), (y[20, 2] - y[20, 1])]) * 5, ls, color=c, label=rf'$E_J/E_C={r}$')
a.set(xlabel=r'outside charge $n_g$', ylabel=r'$f_{01}$ (GHz)', xlim=(-1, 1), ylim=(0, 11.2)); a.legend(loc='upper right', ncol=3, fontsize=8.6, columnspacing=.8, handlelength=1.6); letter(a, 'a')
r = np.array([[x[0], x[1], np.nan if x[2] is None else -x[2]] for x in L['ratio'][:25]]); u = np.geomspace(4, 100, 200); eps = lambda x, k: 2 ** (4 * k + 5) * np.sqrt(2 / np.pi) * (x / 2) ** (k / 2 + .75) * np.exp(-np.sqrt(8 * x)); s = 5 / (np.sqrt(8 * u) - 1)
b.loglog(u, (eps(u, 0) + eps(u, 1)) * s, color=O, label=r'theory, $\propto e^{-\sqrt{8E_J/E_C}}$'); b.loglog(u, s, '--', color=K, label=r'theory, $E_C/h$'); b.loglog(r[:, 0], r[:, 1], 'o', color=B, label='range of $f_{01}$'); b.loglog(r[:, 0], r[:, 2], 's', mfc='none', mec=V, mew=1.3, ms=5.5, label=r'$f_{01}-f_{12}$')
x50 = L['ratio'][25]; print('ratio 50: range of f01', x50[1] * 1e6, 'kHz, formula', (eps(50, 0) + eps(50, 1)) * 5 / 19 * 1e6, 'f01-f12', -x50[2]); b.set(xlabel=r'$E_J/E_C$', ylabel='GHz', xlim=(.9, 112), ylim=(1e-9, 3e4)); b.legend(loc='upper right', ncol=2, fontsize=8.6, columnspacing=.9); letter(b, 'b'); save(f, 'transmon')

# 3 the drive: levels against time under the same wave, transmon and LC circuit; the error of the X gate against the length of the pulse
f, a, b = two(); r = np.array(D['rabi']); l = np.array(D['ladder']); u = np.linspace(0, 60, 400); q = r[:, 0] <= 60
a.plot(u, np.sin(np.pi * .02 * u) ** 2, color=O, label=r'theory, $\sin^2(\pi\Omega t)$'); a.plot(u, np.exp(-(np.pi * .02 * u) ** 2) * (np.pi * .02 * u) ** 2, '--', color=K, label='theory, equal steps'); a.plot(r[q, 0][::4], r[q, 2][::4], 'o', color=B, ms=4, label='transmon'); a.plot(l[::4, 0], l[::4, 2], 's', mfc='none', mec=V, mew=1.2, ms=5, label='LC circuit')
a.set(xlabel=r'time $t$ (ns)', ylabel=r'$P_1$', xlim=(-1, 61), ylim=(0, 1.42)); a.set_yticks([0, .2, .4, .6, .8, 1]); a.legend(loc='upper right', ncol=2, fontsize=9, columnspacing=1); letter(a, 'a')
e = np.array(D['leak']); b.semilogy(e[:, 0], e[:, 5], 'o', color=B, label=r'error, $1-P_1$'); b.semilogy(e[:, 0], e[:, 4], 's', mfc='none', mec=V, mew=1.3, ms=6.5, label=r'leakage, $P_2$'); b.set(xlabel=r'length of the pulse $T$ (ns)', ylabel='probability', xlim=(0, 42), ylim=(3e-7, 1)); b.legend(loc='upper right'); letter(b, 'b'); save(f, 'drive')

# 4 two circuits: the frequency difference of the resonator against the coupling, the phase of the wave that comes back; 11 and 20 against time
f, x = plt.subplots(3, 1, figsize=(4.7, 9.4)); f.subplots_adjust(hspace=.34); a, b, c = x; s = np.array(C['scan']); a.plot(s[:, 0] * 1e3, -s[:, 2] * 1e3, color=O, label='second order in $g$'); a.plot(s[:, 0] * 1e3, -s[:, 1] * 1e3, 'o', color=B, label='all levels'); a.set(xlabel=r'coupling $g$ (MHz)', ylabel=r'$f_r(0)-f_r(1)$ (MHz)', xlim=(0, 125), ylim=(0, 2.6)); a.legend(loc='upper left', bbox_to_anchor=(.07, 1)); letter(a, 'a')
p = np.array(C['phase']); un = lambda v: np.unwrap(v * 2 * np.pi) / 2 / np.pi; [b.plot(p[:, 0], un(p[:, j + 1]) - round(un(p[:, j + 1])[80]), ls, color=col, label=t) for j, col, ls, t in ((0, B, '-', r'qubit in $|0\rangle$'), (1, O, '--', r'qubit in $|1\rangle$'))]; mid = np.mean(C['fr'][:2]); b.plot([mid, mid], [-.55, .5], ':', color=K, lw=1); b.plot([mid, mid], C['mid'], 'o', color=K); b.set(xlabel=r'frequency $f$ of the wave (GHz)', ylabel='phase (turns)', xlim=(6.9985, 7.009), ylim=(-.55, .75)); b.legend(loc='upper right', ncol=2, columnspacing=1); b.ticklabel_format(axis='x', useOffset=False); letter(b, 'b')
z = np.array(C['cz']); u = np.linspace(0, 80, 400); w = np.pi * u / C['theory']; c.plot(u, np.cos(w) ** 2, color=O, label='theory'); c.plot(u, np.sin(w) ** 2, color=O); c.plot(z[::4, 0], z[::4, 1], 'o', color=B, ms=4, label=r'$|11\rangle$'); c.plot(z[::4, 0], z[::4, 2], 's', mfc='none', mec=V, mew=1.2, ms=5, label=r'$|20\rangle$'); c.set(xlabel=r'time $t$ (ns)', ylabel='probability', xlim=(-1, 81), ylim=(0, 1.3)); c.set_yticks([0, .2, .4, .6, .8, 1]); c.legend(loc='upper right', ncol=3, columnspacing=1); letter(c, 'c'); save(f, 'couple')
