"""figs.py: the data figures of the notes of Lecture 1, drawn from the file that sim/chip.py writes.
   python figs.py sim.json OUTDIR
Symbols are those of the notes: P(0), P(1), phi, n, V, D, mu."""
import json, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
S, OUT = json.load(open(sys.argv[1])), sys.argv[2]; B, O, G, K = '#0b5fa5', '#c4470f', '#17845a', '#222222'
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True,
                     'ytick.right': True, 'xtick.minor.visible': True, 'ytick.minor.visible': True, 'xtick.major.size': 5, 'ytick.major.size': 5, 'xtick.minor.size': 2.5, 'ytick.minor.size': 2.5, 'legend.frameon': False, 'legend.fontsize': 9.5,
                     'legend.handlelength': 1.8, 'lines.linewidth': 1.5, 'lines.markersize': 4.6, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
PI = np.pi; TICK = dict(xticks=[0, PI / 2, PI, 3 * PI / 2, 2 * PI], xticklabels=['$0$', r'$\pi/2$', r'$\pi$', r'$3\pi/2$', r'$2\pi$'])


def frame(n, height, share=True, right=(), **k):
    f, a = plt.subplots(n, 1, figsize=(4.6, height), sharex=share, squeeze=False, **k); a = a[:, 0]
    for i, x in enumerate(a if n > 1 else []): x.text(.975 if i in right else .018, .955, f'({"abc"[i]})', transform=x.transAxes, va='top', ha='right' if i in right else 'left', fontsize=11.5)
    return f, a


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


x = np.linspace(0, 2 * PI, 400); F = np.array(S['fringe'])

# 1. the fringes: wave equation against the formula, and the difference
f, (a, b) = frame(2, 5.2, gridspec_kw={'height_ratios': [1.5, 1]}); f.subplots_adjust(hspace=.07)
a.plot(x, np.cos(x / 2) ** 2, c=K, lw=1.2, label=r'$\cos^2(\varphi/2)$'); a.plot(x, np.sin(x / 2) ** 2, c=K, lw=1.2, ls='--', label=r'$\sin^2(\varphi/2)$'); a.plot(F[:, 0], F[:, 1], 'o', c=B, label='$P(0)$, wave equation'); a.plot(F[:, 0], F[:, 2], 's', c=O, mfc='white', mew=1.1, label='$P(1)$, wave equation')
a.plot(x, 0 * x + .5, c='#777777', ls=':', lw=1.4, label='mixture'); a.set(xlim=(0, 2 * PI), ylim=(-.05, 1.72), yticks=(0, .5, 1), ylabel='probability'); a.legend(loc='upper center', ncol=2, columnspacing=1.2, bbox_to_anchor=(.54, 1.0))
b.plot(F[:, 0], 1e3 * (F[:, 1] - np.cos(F[:, 0] / 2) ** 2), 'o-', c=B, lw=1); b.axhline(0, c='#999999', lw=.8); b.set(ylim=(-6, 6), ylabel=r'$10^3\,[P(0)-\cos^2(\varphi/2)]$', xlabel=r'$\varphi$', **TICK); b.xaxis.set_minor_locator(matplotlib.ticker.MultipleLocator(PI / 8)); save(f, 'fringe')

# 2. photon by photon: share of the clicks in exit 0 after n photons
C = np.array(S['clicks']); M = 24; g = np.linspace(0, 2 * PI, M); f, A = frame(3, 6.0); f.subplots_adjust(hspace=.08)
for q, n in zip(A, (48, 600, 12000)):
    k, h = C[:n, 0], C[:n, 1]; m = np.bincount(k, minlength=M); s = np.bincount(k, h, minlength=M); ok = m > 0; r = s[ok] / m[ok]; p = (s[ok] + .5) / (m[ok] + 1)
    q.plot(x, np.cos(x / 2) ** 2, c=K, lw=1.2, label=r'$\cos^2(\varphi/2)$'); q.errorbar(g[ok], r, np.sqrt(p * (1 - p) / m[ok]), fmt='o', c=B, elinewidth=1, capsize=2, label=f'$n={n}$'); q.set(xlim=(-.12, 2 * PI + .12), ylim=(-.2, 1.24), yticks=(0, .5, 1)); q.legend(loc='upper center', ncol=1, bbox_to_anchor=(.5, .98))
A[1].set_ylabel('share of clicks in exit 0'); A[2].set(xlabel=r'$\varphi$', **TICK); A[2].xaxis.set_minor_locator(matplotlib.ticker.MultipleLocator(PI / 8)); save(f, 'clicks')

# 3. the trade between the fringes and the knowledge of the path
v = np.array(S['vd']); t = np.linspace(0, PI / 2, 200); f, (a, b) = frame(2, 6.6, share=False, right=(1,), gridspec_kw={'height_ratios': [1, 1.42]}); f.subplots_adjust(hspace=.26)
a.plot(t, np.cos(t), c=K, lw=1.2, label=r'$\cos\mu$'); a.plot(t, np.sin(t), c=K, lw=1.2, ls='--', label=r'$\sin\mu$'); a.plot(v[:, 0], v[:, 1], 'o', c=B, label='$V$, wave equation'); a.plot(v[:, 0], v[:, 2], 's', c=O, mfc='white', mew=1.1, label='$D$, wave equation')
a.set(xlim=(0, PI / 2), ylim=(-.05, 1.62), yticks=(0, .5, 1), xticks=[0, PI / 8, PI / 4, 3 * PI / 8, PI / 2], xticklabels=['$0$', r'$\pi/8$', r'$\pi/4$', r'$3\pi/8$', r'$\pi/2$'], xlabel=r'$\mu$', ylabel='$V,\\ D$'); a.legend(loc='upper center', ncol=2, bbox_to_anchor=(.55, 1.0))
b.fill_between(np.sin(t), np.cos(t), color='#e8eff5', lw=0); b.plot(np.sin(t), np.cos(t), c=K, lw=1.2, label='$V^2+D^2=1$'); b.plot(v[:, 2], v[:, 1], 'o', c=B, label='wave equation'); b.set(xlim=(0, 1.08), ylim=(0, 1.08), xlabel='$D$', ylabel='$V$', aspect='equal'); b.legend(loc='lower left', bbox_to_anchor=(.06, .06)); save(f, 'trade')
