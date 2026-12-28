"""figs.py: the data figures of the notes of Lecture 6, drawn from the files that sim/gate.py, sim/ions.py, sim/pairs.py and sim/message.py write.
   python figs.py gate.json ions.json pairs.json message.json OUTDIR
Symbols are those of the notes: f_0, f_1, J, Omega, T, phi, E_z, E_x, C, C_12, C_13."""
import json, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
G, I, P, M, OUT = *(json.load(open(f)) for f in sys.argv[1:5]), sys.argv[5]; B, O, V, W, K = '#0b5fa5', '#c4470f', '#17845a', '#6b3fa0', '#222222'
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True,
                     'ytick.right': True, 'xtick.minor.visible': True, 'ytick.minor.visible': True, 'xtick.major.size': 5, 'ytick.major.size': 5, 'xtick.minor.size': 2.5, 'ytick.minor.size': 2.5, 'legend.frameon': False, 'legend.fontsize': 9.5,
                     'legend.handlelength': 1.8, 'lines.linewidth': 1.5, 'lines.markersize': 4.6, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


def letter(x, t, X=.018, Y=.955): x.text(X, Y, f'({t})', transform=x.transAxes, va='top', ha='left', fontsize=11.5, color=K)


def flip(om, de, t): r = np.hypot(om, de); return (om / r) ** 2 * np.sin(np.pi * r * t) ** 2          # the law of the resonance (Lecture 3); om, de in MHz, t in microseconds


# 1. the gate in silicon: in time, against the frequency, against the length of the pulse
J, R = G['J'], G['rabi']; t = np.array(G['time']); q = np.linspace(0, t[-1], 300); f, (a, c, d) = plt.subplots(3, 1, figsize=(4.7, 8.6)); f.subplots_adjust(hspace=.36)
a.plot(q * 1e3, flip(R, 0, q), '-', c=K, lw=1); a.plot(q * 1e3, flip(R, J, q), '-', c=K, lw=1, label='formula'); s = slice(None, None, 3)
a.plot(t[s] * 1e3, np.array(G['flip1'])[s], 'o', c=O, ms=4.6, mfc='none', mew=1.2, label='first is 1'); a.plot(t[s] * 1e3, np.array(G['flip0'])[s], 's', c=B, ms=4.2, mfc='none', mew=1.2, label='first is 0'); a.plot(t * 1e3, G['C'], '--', c=V, label='$C$')
a.set(xlim=(0, 180), ylim=(0, 1.08), xlabel='time (ns)', ylabel='second qubit flips'); a.legend(loc='upper left', bbox_to_anchor=(.02, .88)); letter(a, 'a')
F, w = np.array(G['scan']['f']), .35; z = np.linspace(F[0], F[-1], 600); g0, g1 = G['f0'] - G['F2'], G['f1'] - G['F2']
c.plot(z, flip(w, z - g0, 1 / (2 * w)), '-', c=K, lw=1); c.plot(z, flip(w, z - g1, 1 / (2 * w)), '-', c=K, lw=1, label='formula'); c.plot(F, G['scan']['zero'], 's', c=B, ms=3.6, mfc='none', mew=1, label='first is 0'); c.plot(F, G['scan']['one'], 'o', c=O, ms=3.8, mfc='none', mew=1, label='first is 1')
c.annotate('', (g0, 1.07), (g1, 1.07), arrowprops=dict(arrowstyle='<->', color=V, lw=1.1)); c.text((g0 + g1) / 2, 1.10, '$J$', ha='center', color=V); c.text(g0 - .3, .93, '$f_0$', ha='right', color=B); c.text(g1 + .3, .93, '$f_1$', ha='left', color=O)
c.set(xlim=(F[0], F[-1]), ylim=(0, 1.42), yticks=(0, .5, 1), xlabel='frequency $-$ 18.5 GHz (MHz)', ylabel='second qubit flips'); c.legend(loc='upper right', ncol=3, columnspacing=.9, handletextpad=.4); letter(c, 'b')
S = np.array(G['short']); T = np.linspace(20, 430, 900) * 1e-3; o = 1 / (2 * T); d.plot(T * 1e3, flip(o, J, T), '-', c=K, lw=1.1, label='formula'); d.plot(S[:, 1], S[:, 2], 's', c=B, ms=5, mfc='none', mew=1.2, label='first is 0'); d.axvline(1e3 / J, c=V, ls=':', lw=1.2); d.text(1e3 / J + 5, .55, '$1/J$', color=V)
d.set(xlim=(0, 430), ylim=(0, 1.08), xlabel='length of the pulse $T$ (ns)', ylabel='flips by mistake'); d.legend(loc='upper right'); letter(d, 'c', X=.10, Y=.12); save(f, 'gate')

# 2. the second pulse on two and on four ions
f, X = plt.subplots(2, 1, figsize=(4.7, 5.6), sharex=True); f.subplots_adjust(hspace=.10); shifts = []
for x, key, n, l in ((X[0], 'two', 2, 'a'), (X[1], 'four', 4, 'b')):
    r = np.array([v[:2] for v in I[key]['rows']]); L = np.array(I['measured'][key], float); amp, ang = I[key]['fit']; sgn = lambda u: amp * np.cos(n * np.radians(u) - np.radians(n * ang)); u = np.linspace(0, 360, 721)
    # the zero of the axis angle is free in the laboratory: least squares for the shift, with the sign of the turn and one factor
    best = min((np.sum((v * sgn(L[:, 0] + h) - L[:, 1]) ** 2), h, v) for h in np.arange(0, 360 / n, .1) for v in [np.sum(sgn(L[:, 0] + h) * L[:, 1]) / np.sum(sgn(L[:, 0] + h) ** 2)] if v > 0); shifts.append(best[1:])
    x.plot(u, sgn(u), '-', c=K, lw=1.1, label=rf'$\propto\cos({n}\varphi-\chi)$'); x.plot(r[:, 0], r[:, 1], 's', c=B, ms=4, mfc='none', mew=1.1, label='simulation'); x.plot((L[:-1, 0] + best[1]) % 360, L[:-1, 1], 'o', c=O, ms=4, label='Boulder 2000'); x.axhline(0, c='#b58a1f', lw=1.6, label='coin'); x.set(xlim=(0, 360), ylim=(-1.12, 1.72), xticks=(0, 90, 180, 270, 360), yticks=(-1, 0, 1), ylabel=('two ions: ' if n == 2 else 'four ions: ') + 'mean parity'); letter(x, l)
X[0].legend(loc='upper right', ncol=2, columnspacing=1, handletextpad=.5); X[1].set(xlabel=r'$\varphi$ (degrees)'); save(f, 'ions')

# 3. the map of all pairs; two amounts of entanglement of one qubit
f, (a, c) = plt.subplots(2, 1, figsize=(4.5, 8.7)); f.subplots_adjust(hspace=.24); D = np.array([[1, 0], [0, 1], [-1, 0], [0, -1], [1, 0]]); pt = lambda k: np.array(P[k]['points']).T
a.plot(*pt('any'), 'o', c='#e2a04a', ms=2.2, mec='none', label='random states'); a.plot(*pt('alone'), 'o', c=B, ms=1.9, mec='none', alpha=.7, label='independent pairs'); a.plot(*pt('coins'), 'o', c='#7fb2dc', ms=1.9, mec='none', alpha=.7, label='mixtures'); a.plot(*D.T, '-', c=K, lw=1.3); h = np.array(P['path']); a.plot(h[:, 1], h[:, 2], '-', c=V, lw=2.4, clip_on=False, zorder=4); b = np.array(list(P['bell'].values())); a.plot(*b.T, 'D', c=V, ms=6, clip_on=False, zorder=5, label='Bell states'); a.plot(1, 0, 'o', c='#b58a1f', ms=7, clip_on=False, zorder=5, label='coin'); a.plot(.78, .77, '*', c=O, ms=12, zorder=6, label='Boulder 2000')
a.set(xlim=(-1, 1), ylim=(-1, 1), aspect='equal', xticks=(-1, 0, 1), yticks=(-1, 0, 1), xlabel='$E_z$', ylabel='$E_x$'); a.legend(loc='lower center', bbox_to_anchor=(.5, 1.0), ncol=3, columnspacing=.9, handletextpad=.3, markerscale=1.3); a.text(-.21, 1.0, '(a)', transform=a.transAxes, fontsize=11.5, va='center')
c.plot(*np.array(P['share']['points']).T, 'o', c=B, ms=2.4, mec='none', alpha=.6, label='random states of three qubits'); c.plot([0, 1], [1, 0], '-', c=K, lw=1.3, label=r'$C_{12}^2+C_{13}^2=1$'); c.plot(*P['named']['W'], 'D', c=O, ms=6, label='$W$'); c.plot(0, 0, 's', c=V, ms=7, clip_on=False, zorder=5, label='GHZ'); c.set(xlim=(0, 1), ylim=(0, 1.02), aspect='equal', xticks=(0, .5, 1), yticks=(0, .5, 1), xlabel='$C_{12}^2$', ylabel='$C_{13}^2$'); c.legend(loc='upper right'); c.text(-.21, 1.0, '(b)', transform=c.transAxes, fontsize=11.5, va='center'); save(f, 'pairs')

# 4. the word that stands in neither list
f, X = plt.subplots(3, 1, figsize=(3.4, 7.7)); f.subplots_adjust(hspace=.18)
for x, k, l, s in zip(X, ('first', 'second', 'compare'), 'abc', ('list of the first station', 'list of the second station', 'the lists compared')): x.imshow([[int(v) for v in r] for r in M[k]], cmap='Blues' if l != 'c' else 'Oranges', vmin=0, vmax=1.25, interpolation='nearest'); x.set_xticks([]); x.set_yticks([]); x.set_title(f'({l}) {s}', fontsize=10.5, pad=4)
save(f, 'message')
print('gate: C = %.4f | ions: shift %.1f and %.1f degrees, laboratory / simulation %.2f and %.2f | pairs: %d of %d independent pairs and mixtures above 1 | message: %d wrong points' % (G['C'][-1], shifts[0][0], shifts[1][0], shifts[0][1], shifts[1][1], P['alone']['over'] + P['coins']['over'], 2 * P['n'], M['share']['wrong']))
