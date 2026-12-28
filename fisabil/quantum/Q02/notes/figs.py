"""figs.py: the data figures of the notes of Lecture 2, drawn from the file that sim/sphere.py writes.
   python figs.py sim.json OUTDIR
Symbols are those of the notes: r = (x, y, z), n, P, mu."""
import json, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
S, OUT = json.load(open(sys.argv[1])), sys.argv[2]; B, O, G, K = '#0b5fa5', '#c4470f', '#17845a', '#222222'
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True,
                     'ytick.right': True, 'xtick.minor.visible': True, 'ytick.minor.visible': True, 'xtick.major.size': 5, 'ytick.major.size': 5, 'xtick.minor.size': 2.5, 'ytick.minor.size': 2.5, 'legend.frameon': False, 'legend.fontsize': 9.5,
                     'legend.handlelength': 1.8, 'lines.linewidth': 1.5, 'lines.markersize': 4.6, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
PI = np.pi


def frame(height, **k):
    f, a = plt.subplots(2, 1, figsize=(4.6, height), **k)
    for x, t in zip(a, 'ab'): x.text(.018, .955, f'({t})', transform=x.transAxes, va='top', ha='left', fontsize=11.5)
    return f, a


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


ex, cum, four, sink, mu = np.array(S['exact']), np.array(S['cum']), np.array(S['four']), np.array(S['sink']), np.array(S['marks'])
r, i = cum[:, :, -1], np.arange(1, len(ex) + 1); N = S['shots']

# 1. the length of the Bloch vector of every state, and a fourth direction
f, (a, b) = frame(6.6, gridspec_kw={'height_ratios': [1, 1.45]}); f.subplots_adjust(hspace=.27)
R = np.linalg.norm(r, axis=1); e = np.sqrt((r ** 2 * (1 - r ** 2)).sum(1) / N) / R
a.axhline(1, c=K, lw=1.2, label=r'$|\vec r|=1$'); a.errorbar(i, R, e, fmt='s', c=O, mfc='white', mew=1.1, elinewidth=1, capsize=2, label=f'counting, $N={N}$'); a.plot(i, np.linalg.norm(ex, axis=1), 'o', c=B, ms=3.6, label='wave equation')
a.set(xlim=(0, len(ex) + 1), ylim=(.9, 1.2), yticks=(.9, 1, 1.1, 1.2), xlabel='state', ylabel=r'$|\vec r|$'); a.legend(loc='upper center', ncol=2, bbox_to_anchor=(.54, 1.0), columnspacing=1.2)
t = np.linspace(-1, 1, 3); b.plot(t, (1 + t) / 2, c=K, lw=1.2, label=r'$\frac{1}{2}(1+\vec r\cdot\vec n)$'); b.plot(four[:, 0], four[:, 1], 's', c=O, mfc='white', mew=1.0, label=f'counting, $N={N}$'); b.plot(four[:, 2], four[:, 3], 'o', c=B, ms=3.0, label='wave equation')
b.set(xlim=(-1.05, 1.05), ylim=(-.05, 1.05), xlabel=r'$\vec r\cdot\vec n$', ylabel='$P$', yticks=(0, .25, .5, .75, 1)); b.legend(loc='lower right'); save(f, 'exam')

# 2. a trace in the surroundings: the shadow is multiplied by cos(mu), the height stays
f, (a, b) = frame(6.9, gridspec_kw={'height_ratios': [1, 1.75]}); f.subplots_adjust(hspace=.26); q = np.linspace(0, PI / 2, 200); sh = np.linalg.norm(sink[:, :, :2], axis=2)
a.plot(q, np.cos(q), c=K, lw=1.2, label=r'$\cos\mu$')
for k in range(len(sink)): a.plot(mu, sh[k] / sh[k, 0], 'o', c=B, ms=3.6, alpha=.45, mew=0, label='wave equation' if k == 0 else None)
a.set(xlim=(-.04, PI / 2 + .04), ylim=(-.05, 1.3), yticks=(0, .5, 1), xticks=[0, PI / 8, PI / 4, 3 * PI / 8, PI / 2], xticklabels=['$0$', r'$\pi/8$', r'$\pi/4$', r'$3\pi/8$', r'$\pi/2$'], xlabel=r'$\mu$', ylabel='shadow / first shadow'); a.legend(loc='upper right', ncol=2)
u = np.linspace(0, PI, 300); b.plot(np.sin(u), np.cos(u), c=K, lw=1.2, label=r'$|\vec r|=1$'); z = sink[:, 0, 2]; pick = [int(np.argmin(abs(z - v))) for v in np.linspace(.88, -.88, 8)]
for j, k in enumerate(dict.fromkeys(pick)): b.plot(sh[k], sink[k, :, 2], 'o-', c=B, lw=.8, ms=3.4, label='wave equation' if j == 0 else None)
b.axvline(0, c='#999999', lw=.8, ls=':'); b.set(xlim=(-.32, 2.05), ylim=(-1.1, 1.1), xticks=(0, .5, 1), xlabel=r'$\sqrt{x^2+y^2}$', ylabel='$z$', aspect='equal'); b.legend(loc='upper right'); save(f, 'sink')
