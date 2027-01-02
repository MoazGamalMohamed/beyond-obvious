"""figs.py: the data figures of the notes of Lecture 1, drawn from the files that the three simulations write.
   python figs.py OUTDIR          (reads action.json, neutron.json and ramps.json in OUTDIR)
Symbols are those of the notes: y, t, tau, h_0 (height of the triangle), S, eps, eta, Delta S = S_2 - S_1, h, alpha. Lines are formulas, points are simulations."""
import json, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
OUT = sys.argv[1]; AC, NE = json.load(open(OUT + '/action.json')), json.load(open(OUT + '/neutron.json')); B, O, G, K, P = '#0b5fa5', '#c4470f', '#17845a', '#222222', '#7a4fb5'
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True,
                     'ytick.right': True, 'xtick.minor.visible': True, 'ytick.minor.visible': True, 'xtick.major.size': 5, 'ytick.major.size': 5, 'xtick.minor.size': 2.5, 'ytick.minor.size': 2.5, 'legend.frameon': False, 'legend.fontsize': 9.5,
                     'legend.handlelength': 1.8, 'lines.linewidth': 1.5, 'lines.markersize': 4.6, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
m, g, tau = AC['m'], AC['g'], AC['tau']; t = np.linspace(0, tau, 400); par = .5 * g * t * (tau - t); S0 = -m * g ** 2 * tau ** 3 / 24


def frame(n, height, share=True, side='left', **k):
    f, a = plt.subplots(n, 1, figsize=(4.6, height), sharex=share, squeeze=False, **k); a = a[:, 0]
    for i, x in enumerate(a if n > 1 else []): x.text(.975 if side[i:i + 1] == 'r' else .018, .955, f'({"abc"[i]})', transform=x.transAxes, va='top', ha='right' if side[i:i + 1] == 'r' else 'left', fontsize=11.5)
    return f, a


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


# 1. the meter along the true path: the two energies, and the action collected so far
M = AC['meter']; s = np.array(M['t']); f, (a, b) = frame(2, 5.2, side='lr', gridspec_kw={'height_ratios': [1.35, 1]}); f.subplots_adjust(hspace=.07)
a.plot(s, M['T'], c=O, label='$T$'); a.plot(s, M['U'], c=P, label='$U$'); a.plot(s, np.array(M['T']) - M['U'], c=K, label='$L=T-U$'); a.plot(s, np.array(M['T']) + M['U'], c='#888888', ls='--', label='$T+U$'); a.axhline(0, c='#aaaaaa', lw=.7)
a.set(ylim=(-3.6, 5.4), ylabel='energy (J)'); a.legend(loc='upper center', ncol=4, columnspacing=1.1, bbox_to_anchor=(.54, 1.0)); ex = m * g ** 2 * (tau ** 2 * s / 8 - tau * s ** 2 / 2 + s ** 3 / 3); b.plot(s, ex, c=K, lw=1.2, label='formula')
b.plot(s[::10], np.array(M['S'])[::10], 'o', c=B, label='sum over small times'); b.axhline(0, c='#aaaaaa', lw=.7); b.set(xlim=(0, tau), ylim=(-1.42, .62), xlabel='$t$ (s)', ylabel=r'$\int_0^t L\,\mathrm{d}t^\prime$ (J s)'); b.legend(loc='lower left'); save(f, 'meter')

# 2. triangles and polygons: how the action tells the paths apart
Q = np.array(AC['triangles']); C = np.array(AC['corners']); h0 = np.linspace(0, 3.2, 300); f, (a, b) = frame(2, 5.9, share=False, side='lr', gridspec_kw={'height_ratios': [1.3, 1]}); f.subplots_adjust(hspace=.27)
a.plot(h0, 2 * m * h0 ** 2 / tau - m * g * h0 * tau / 2, c=K, lw=1.2, label=r'$2mh_0^2/\tau-mgh_0\tau/2$'); a.plot(Q[::4, 0], Q[::4, 1], 'o', c=B, label='triangular paths, simulation'); a.axhline(S0, c=G, ls='--', lw=1.3, label=r'parabola, $-mg^2\tau^3/24$'); a.axhline(0, c='#aaaaaa', lw=.7)
a.set(xlim=(0, 3.2), ylim=(-1.25, 2.5), xlabel='$h_0$ (m)', ylabel='$S$ (J s)'); a.legend(loc='upper center', bbox_to_anchor=(.44, 1.0)); nn = np.linspace(1, 11, 200); b.plot(nn, S0 * (1 - 1 / nn ** 2), c=K, lw=1.2, label=r'$-(mg^2\tau^3/24)(1-1/n^2)$'); b.plot(C[:7, 0], C[:7, 1], 'o', c=B, label='$n$ straight pieces, simulation')
b.axhline(S0, c=G, ls='--', lw=1.3); b.set(xlim=(.5, 10.5), ylim=(-1.12, .32), xticks=(1, 2, 4, 6, 8, 10), xlabel='$n$', ylabel='$S$ (J s)'); b.legend(loc='upper center'); save(f, 'compare')

# 3. the heart of the proof: the change of S grows with the square of eps
e = np.array(AC['eps']); V = AC['variation']; dt = {'one': (.5 * np.pi) ** 2 * 2, 'two': (np.pi) ** 2 * 2, 'bump': np.pi ** 2 / .3 / 2}; f, (a, b) = frame(2, 5.9, share=False, side='lr', gridspec_kw={'height_ratios': [1, 1.3]}); f.subplots_adjust(hspace=.27)
SH = {'one': np.sin(np.pi * t), 'two': np.sin(2 * np.pi * t), 'bump': np.where(abs(t - .3) < .15, np.cos(np.pi * (t - .3) / .3) ** 2, 0)}; a.plot(t, par, c=K, lw=1.8, label='$y$')
for (k, c, lab) in (('one', B, r'$\eta_1$'), ('two', O, r'$\eta_2$'), ('bump', G, r'$\eta_3$')):
    a.plot(t, par + .3 * SH[k], c=c, ls='--', lw=1.3, label=r'$y+\varepsilon\,$' + lab); d = np.trapezoid(np.gradient(SH[k], t) ** 2, t); b.plot(e, .5 * m * d * e ** 2, c=c, lw=1.2); b.plot(e[::2], np.array(V[k])[::2] - S0, 'os^'[('one', 'two', 'bump').index(k)], c=c, label=lab)
a.set(xlim=(0, tau), ylim=(-.05, 2.15), xlabel='$t$ (s)', ylabel='height (m)'); a.legend(loc='upper center', ncol=4, columnspacing=.9, handlelength=1.4, bbox_to_anchor=(.53, 1.0)); b.plot([], [], c=K, lw=1.2, label=r'$\varepsilon^2\int_0^\tau\frac{1}{2}m\dot\eta^2\,\mathrm{d}t$')
b.set(xlim=(-.53, .53), ylim=(-.03, 1.02), xlabel=r'$\varepsilon$ (m)', ylabel=r'$S[y+\varepsilon\eta]-S[y]$ (J s)'); b.legend(loc='upper center'); save(f, 'variation')

# 4. the computer looks for the path of least action
R = AC['search']; x = np.array(R['t']); F = {q[0]: q for q in R['frames']}; f, (a, b) = frame(2, 6.0, share=False, side='rr', gridspec_kw={'height_ratios': [1.25, 1]}); f.subplots_adjust(hspace=.27)
for k, c, mk in ((0, '#9a9a9a', '.'), (18, O, 's'), (60, G, '^'), (10000, B, 'o')): a.plot(x, F[k][2], mk + '-', c=c, lw=.8 if k < 10000 else 0, ms=4.2, label='start' if k == 0 else f'step {k}'.replace('10000', '$10^4$'))
a.plot(t, par, c=K, lw=1.2, label=r'$\frac{1}{2}gt(\tau-t)$'); a.set(xlim=(0, tau), ylim=(-.75, 3.75), xlabel='$t$ (s)', ylabel='$y$ (m)'); a.legend(loc='upper left', ncol=3, columnspacing=1, handlelength=1.5)
H = np.array(R['hist']); H = H[np.argsort(H[:, 0])]; b.loglog(H[1:, 0], H[1:, 1] - R['S_end'], c=B); b.set(xlabel='step', ylabel=r'$S-S_{\min}$ (J s)', xlim=(1, 8000), ylim=(1e-12, 1e3)); save(f, 'descent')

# 5. the neutron: the wave equation above the difference of the actions
T = np.array(NE['tilt']); z = np.linspace(-4.9, 4.9, 900); f, (a, b) = frame(2, 5.2, side='rl', gridspec_kw={'height_ratios': [1.35, 1]}); f.subplots_adjust(hspace=.07)
a.plot(z, np.cos(np.pi * z) ** 2, c=K, lw=1, label=r'$\cos^2(\pi\,\Delta S/h)$'); a.plot(T[:, 3], T[:, 1], 'o', c=B, ms=3.2, label='wave equation'); a.set(ylim=(-.05, 1.38), yticks=(0, .5, 1), ylabel='share at one exit'); a.legend(loc='upper center', ncol=2)
b.plot(NE['n90'] * np.sin(np.radians(np.linspace(-31, 31, 200))), np.linspace(-31, 31, 200), c=K, lw=1.2, label=r'$m^2g\lambda A\sin\alpha/h^2$'); b.plot(T[::6, 3], T[::6, 0], 's', c=O, ms=3.6, label='sum of $(T-U)\\,\\mathrm{d}t$'); b.set(xlim=(-4.95, 4.95), ylim=(-36, 36), yticks=(-30, 0, 30), xticks=range(-4, 5), xlabel=r'$\Delta S/h$', ylabel=r'$\alpha$ (degrees)'); b.legend(loc='lower right'); save(f, 'neutron')

# 6. why one path is left: the sum of the arrows exp(i k eps^2)
k, n = 20., 401; e = np.linspace(-1, 1, n); z = np.exp(1j * k * e ** 2); s = np.concatenate([[0], np.cumsum(z)]) * 2 / n; f, (a, b) = frame(2, 6.4, share=False, side='ll', gridspec_kw={'height_ratios': [1, 1.25]}); f.subplots_adjust(hspace=.27)
a.plot(e, np.cos(k * e ** 2), c=B, label=r'$\cos\varphi$'); a.plot(e, k * e ** 2 / 20, c=O, ls='--', label=r'$\varphi/20$'); a.axvspan(-np.sqrt(np.pi / 2 / k), np.sqrt(np.pi / 2 / k), color='#e3f1ea', lw=0); a.set(xlim=(-1, 1), ylim=(-1.15, 1.75), xlabel=r'$\varepsilon$', ylabel=r'$\cos\varphi,\ \varphi/20$'); a.legend(loc='upper right', ncol=2)
i = abs(e) < np.sqrt(np.pi / 2 / k); b.plot(s.real, s.imag, c='#888888', lw=1.1); j = np.where(i)[0]; b.plot(s.real[j[0]:j[-1] + 2], s.imag[j[0]:j[-1] + 2], c=G, lw=2.4); b.annotate('', (s.real[-1], s.imag[-1]), (0, 0), arrowprops=dict(arrowstyle='-|>', color=B, lw=1.6)); b.set(xlabel='real part of the sum', ylabel='imaginary part of the sum', aspect='equal', xlim=(-.12, .42), ylim=(-.12, .42)); save(f, 'arrows')
assert np.max(abs(np.array(M['S']) - ex)) < 2e-3 and np.max(abs(T[:, 1] - np.cos(np.pi * T[:, 3]) ** 2)) < .03; print('six figures written')
