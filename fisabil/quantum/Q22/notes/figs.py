"""figs.py: the data figures of the notes of Lecture 22, drawn from the files that sim/decay.py, sim/echo.py and sim/errors.py write.
   python figs.py decay.json echo.json errors.json paper2011.json OUTDIR
Symbols are those of the notes: t (time of the wait), T_1 (relaxation time), T_2 (coherence time), T_phi (time of the phase alone), P_1 (probability of level 1), rho_01 (coherence), N (number of half turns), f (frequency of the noise), S (its strength), p_I, p_X, p_Y, p_Z (probabilities of the errors). Points: programs or the measurement. Lines: the theorems."""
import json, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
D, E, R, M, OUT = *(json.load(open(f)) for f in sys.argv[1:5]), sys.argv[5]; B, O, V, P, K = '#0b5fa5', '#c4470f', '#17845a', '#6b3fa0', '#222222'; T1 = 12.
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True,
                     'ytick.right': True, 'xtick.minor.visible': True, 'ytick.minor.visible': True, 'xtick.major.size': 5, 'ytick.major.size': 5, 'xtick.minor.size': 2.5, 'ytick.minor.size': 2.5, 'legend.frameon': False, 'legend.fontsize': 9.5,
                     'legend.handlelength': 1.8, 'lines.linewidth': 1.4, 'lines.markersize': 4.6, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


def two(): f, x = plt.subplots(2, 1, figsize=(4.7, 6.4)); f.subplots_adjust(hspace=.32); return f, *x


def letter(x, t, X=.018, Y=.955): x.text(X, Y, f'({t})', transform=x.transAxes, va='top', ha='left', fontsize=11.5, color=K)


def scaled(k, T): t, y = np.array(M[k]).T; c, a = np.linalg.lstsq(np.c_[np.ones_like(t), np.exp(-t / T)], y, rcond=None)[0]; return t, (y - c) / a     # the scale of the paper is a voltage: we fit offset and height, never the time


# 1 the measurement of 2011
f, a, b = two(); r = np.array(M['ramsey']); from scipy.optimize import curve_fit
g = lambda t, c, u, v, fr, T, p: c + np.exp(-(t / T) ** p) * (u * np.cos(2 * np.pi * fr * t) + v * np.sin(2 * np.pi * fr * t)); s = .5 * np.ptp(r[:, 1]); q, _ = curve_fit(g, r[:, 0], r[:, 1], [r[:, 1].mean(), -s, 0, 2.57, 2.7, 1.5]); h = np.hypot(q[1], q[2]); u = np.linspace(0, 7, 1500)
print('Ramsey: frequency', q[3], 'MHz, decay', q[4], 'us, exponent', q[5]); a.plot(u, (g(u, *q) - q[0]) / h, '-', color=O, lw=.9, label='fit'); a.plot(r[:, 0], (r[:, 1] - q[0]) / h, 'o', color=B, ms=2.5, label='no pulse in the middle'); a.set(xlabel=r'time of the wait $t$ ($\mu$s)', ylabel='signal', xlim=(0, 7), ylim=(-1.25, 1.62)); a.legend(loc='upper right', ncol=2); letter(a, 'a')
u = np.linspace(0, 62, 300)
for k, T, c, m, ls, n in (('relax', 12, B, 's', '-', r'level 1, $e^{-t/T_1}$'), ('echo', 23, V, 'o', '--', r'echo, $e^{-t/T_2}$')): t, y = scaled(k, T); w = t < 62; b.plot(t[w], y[w], m, color=c, ms=3.2, mfc='none' if m == 's' else c); b.plot(u, np.exp(-u / T), ls, color=c, label=n)
b.plot(u, np.exp(-u / 24), ':', color=K, label=r'limit, $e^{-t/2T_1}$'); b.set(xlabel=r'time of the wait $t$ ($\mu$s)', ylabel='signal', xlim=(0, 62), ylim=(-.05, 1.3)); b.legend(loc='upper right'); letter(b, 'b'); save(f, 'paper')

# 2 the environment: few and many modes; single runs with a detector and their average
f, a, b = two(); m, w = np.array(D['many']), np.array(D['few']); u = np.linspace(0, 48, 300); a.plot(u, np.exp(-u / T1), color=O, label=r'theory, $e^{-t/T_1}$'); a.plot(m[::16, 0], m[::16, 1], 'o', color=B, label='2000 modes'); a.plot(w[:, 0], w[:, 1], '--', color=V, label='4 modes'); a.set(xlabel=r'time $t$ ($\mu$s)', ylabel=r'$P_1$', xlim=(0, 40), ylim=(0, 1.42)); a.set_yticks([0, .2, .4, .6, .8, 1]); a.legend(loc='upper right', ncol=2, fontsize=9); letter(a, 'a'); print('largest difference from the exponential', abs(m[:, 1] - np.exp(-m[:, 0] / T1)).max())
r, p, n = np.array(D['runs']), np.array(D['plus']), np.array(D['noclick']); j = [k for k in range(2, 8)][3:]
for k in j: b.step(r[:, 0], r[:, k], where='post', color='#9aa7ad', lw=1, label='single qubits' if k == j[0] else None)
b.plot(u, np.exp(-u / T1), color=O); b.plot(u, np.exp(-u / 2 / T1), '--', color=P); b.plot(r[::6, 0], r[::6, 1], 'o', color=B, label=r'average $P_1$'); b.plot(p[::6, 0], 2 * p[::6, 2], 's', mfc='none', mec=V, mew=1.3, ms=5.2, label=r'coherence, $2\rho_{01}$'); b.set(xlabel=r'time $t$ ($\mu$s)', ylabel=r'$P_1$ and $2\rho_{01}$', xlim=(0, 48), ylim=(0, 1.42)); b.set_yticks([0, .2, .4, .6, .8, 1]); b.legend(loc='upper right', ncol=2, fontsize=9); letter(b, 'b'); save(f, 'modes')


# 3 many pulses.  The filter of N half turns at the times (j - 1/2) t / N:  |Y(f)|^2 = |integral of the sign times e^{2 pi i f s}|^2
def Y2(N, f, t): c = np.r_[0, (np.arange(N) + .5) / N if N else [], 1] * t; z = np.exp(2j * np.pi * np.outer(f, c)); return abs(((-1.) ** np.arange(N + 1) * np.diff(z, axis=1)).sum(1)) ** 2 / (2 * np.pi * f) ** 2


A = 10. ** 2 / (2 * np.log(1e6)) * E['sens'] ** 2                                        # S(f) = A / f on each side: 10 MHz rms between 1 Hz and 1 MHz, times the sensitivity
def chi(N, t): f = np.geomspace(1e-6 if N == 0 else 1e-4 / t, 60 * max(N, 1) / t, 24000); y = 2 * A / f * Y2(N, f, t); return .5 * (2 * np.pi) ** 2 * np.sum((y[1:] + y[:-1]) / 2 * np.diff(f))
def Te(N):
    lo, hi = .02, 60.
    for _ in range(26): mid = np.sqrt(lo * hi); lo, hi = (mid, hi) if chi(N, mid) + mid / 2 / T1 < 1 else (lo, mid)
    return lo


f, a, b = two(); x = np.linspace(.01, 14, 1600)
for N, c, ls in ((0, O, '-'), (1, V, '--'), (4, P, '-.'), (12, B, '-')): a.plot(x, Y2(N, x, 1.), ls, color=c, label=rf'$N={N}$')
a.set(xlabel=r'frequency of the noise times the wait, $f\,t$', ylabel=r'$|Y_N(f)|^2/t^2$', xlim=(0, 14), ylim=(0, 1.12)); a.legend(loc='upper right'); letter(a, 'a', .055)
e, c = np.array(E['te']), np.array(M['cpmg']); NN = [1, 2, 3, 4, 6, 8, 11, 16, 24, 36, 54, 80, 120, 180, 270]; TT = [Te(N) for N in NN]; t0 = Te(0); print('no pulse: theorem', t0, 'program', e[0, 1], 'measured 0.27')
for N, T, d in e: print(int(N), 'program', round(T, 2), 'theorem', round(Te(int(N)), 2), 'measured', *(round(v, 2) for v in c[abs(c[:, 0] - N) < 1.2][:1, 1]))
b.loglog(NN, TT, color=O, label='theory'); b.loglog(c[:, 0], c[:, 1], 's', mfc='none', mec=K, mew=1, ms=4.4, label='measured (2011)'); b.errorbar(e[1:, 0], e[1:, 1], yerr=e[1:, 2], fmt='o', color=B, ms=4.4, label='120 defects'); b.set(xlabel=r'number of half turns $N$', ylabel=r'time to $1/e$ ($\mu$s)', xlim=(.8, 330), ylim=(.9, 30)); b.legend(loc='upper left', bbox_to_anchor=(.07, 1)); letter(b, 'b'); save(f, 'pulses')

# 4 the noise read from the measured times
f, a = plt.subplots(figsize=(4.7, 3.1)); k = c[:, 0] > 3; fr = c[k, 0] / 2 / c[k, 1]; s = (1 / c[k, 1] - 1 / (2 * T1)) / (2 * np.pi ** 2); u = np.geomspace(.7, 13, 50); sl, ic = np.polyfit(np.log(fr), np.log(s), 1); print('noise ~ f^', sl, ' strength at 1 MHz', np.exp(ic), 'MHz^2/MHz, expected', A)
a.loglog(u, A / u, color=O, label=r'$S=A/f$, from the slow noise'); a.loglog(fr, s, 'o', color=B, label='from the measured times'); a.set(xlabel=r'frequency $f=N/2t$ (MHz)', ylabel=r'$S$ (MHz$^2$/MHz)', xlim=(.7, 13)); a.legend(loc='upper right'); save(f, 'noise')

# 5 the four errors
f, a = plt.subplots(figsize=(4.7, 3.4)); p = np.array(R['p']); x, y = np.exp(-u / R['T1']), 0; u = np.linspace(0, 48, 300); x, y = np.exp(-u / R['T1']), np.exp(-u / R['T2'])
for F, i, c, m, ls, n in (((1 + x + 2 * y) / 4, 1, K, 'o', '-', r'$p_I$'), ((1 + x - 2 * y) / 4, 4, O, 's', '--', r'$p_Z$'), ((1 - x) / 4, 2, B, '^', '-.', r'$p_X=p_Y$')): a.plot(u, F, ls, color=c, lw=1.2); a.plot(p[::4, 0], p[::4, i], m, color=c, mfc='none' if m == 's' else c, label=n); print(n, 'largest difference', abs(p[:, i] - np.interp(p[:, 0], u, F)).max())
a.axhline(.25, color=K, ls=':', lw=.8); a.set(xlabel=r'time $t$ ($\mu$s)', ylabel='probability', xlim=(0, 48.5), ylim=(0, 1.05)); a.legend(loc='upper right'); save(f, 'errors')
