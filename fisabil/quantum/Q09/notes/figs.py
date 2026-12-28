"""figs.py: the data figures of the notes of Lecture 9, drawn from the files that sim/protocol.py, sim/listener.py and sim/distill.py write.
   python figs.py protocol.json listener.json distill.json OUTDIR
Symbols are those of the notes: theta (direction of the listener's measurement), Q (error rate), p_E (share of bits that she guesses), D (knowledge), k (bits added into one), h (information entropy), r (share of the key). Points: programs. Lines: the theorems."""
import json, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
P, L, M, OUT = *(json.load(open(f)) for f in sys.argv[1:4]), sys.argv[4]; B, O, V, W, K = '#0b5fa5', '#c4470f', '#17845a', '#6b3fa0', '#222222'
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True,
                     'ytick.right': True, 'xtick.minor.visible': True, 'ytick.minor.visible': True, 'xtick.major.size': 5, 'ytick.major.size': 5, 'xtick.minor.size': 2.5, 'ytick.minor.size': 2.5, 'legend.frameon': False, 'legend.fontsize': 9.5,
                     'legend.handlelength': 1.8, 'lines.linewidth': 1.5, 'lines.markersize': 4.6, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


def letter(x, t, X=.018, Y=.955): x.text(X, Y, f'({t})', transform=x.transAxes, va='top', ha='left', fontsize=11.5, color=K)


def h(q): return -q * np.log2(q) - (1 - q) * np.log2(1 - q)


# 1. the listener: measure and send in every direction; the blind search
f, (a, b) = plt.subplots(2, 1, figsize=(4.7, 6.4)); f.subplots_adjust(hspace=.32); d = np.array(P['direction']); t = np.linspace(0, 90, 200); u = np.radians(t)
a.plot(t, .5 + (np.cos(u) + np.sin(u)) / 4, '-', c=W, label=r'$p_E=\frac{1}{2}+\frac{1}{4}(\cos\theta+\sin\theta)$'); a.plot(d[:, 0], d[:, 2], 'o', c=W, label=r'$p_E$, program'); a.axhline(.25, c=O, label=r'$Q=\frac{1}{4}$'); a.plot(d[:, 0], d[:, 1], 's', c=O, label=r'$Q$, program')
a.set(xlim=(-2, 92), ylim=(0, 1.), xlabel=r'$\theta$ (degrees)', ylabel=r'$Q,\ p_E$'); a.set_xticks(range(0, 91, 15)); a.legend(loc='center', bbox_to_anchor=(.5, .47), ncol=2, columnspacing=1.2); letter(a, 'a')
R = np.array(L['random']); R = R[R[:, 0] <= .5]; q = np.linspace(0, .5, 400); s = np.array(L['best']); b.plot(R[:, 0], 2 * R[:, 1] - 1, '.', c=W, ms=2, alpha=.35, label='random listeners', rasterized=True); b.plot(q, 2 * np.sqrt(q * (1 - q)), '-', c=K, label=r'$D=2\sqrt{Q(1-Q)}$'); b.plot(s[:, 1], 2 * s[:, 2] - 1, 'o', c=O, label='best listeners of the search')
b.plot(q, 1 - 2 * q, '--', c=V, lw=1.2, label=r'$D=1-2Q$ (the receiver)'); b.set(xlim=(0, .5), ylim=(0, 1.55), xlabel=r'$Q$', ylabel=r'$D$', yticks=[0, .2, .4, .6, .8, 1]); b.legend(loc='upper right', ncol=2, columnspacing=1.2, fontsize=8.6, bbox_to_anchor=(1., .93), markerscale=1.2); letter(b, 'b'); save(f, 'listener')

# 2. from the list to the key: bits added into one; parities said aloud, and what is left
f, (a, b) = plt.subplots(2, 1, figsize=(4.7, 6.4)); f.subplots_adjust(hspace=.32)
for (p, c, m) in (('0.9', B, 'o'), ('0.75', V, 's'), ('0.6', O, '^')):
    D = 2 * float(p) - 1; z = np.array(M['mix'][p]); y = 2 * z[:, 1] - 1; g = y > 4 / 400000 ** .5; k = np.linspace(1, 10, 100); a.semilogy(k, D ** k, '-', c=c); a.semilogy(z[g, 0], y[g], m, c=c, label=rf'$D={D:.1f}$')
a.set(xlim=(.7, 10.3), ylim=(3e-3, 1.5), xlabel=r'$k$', ylabel=r'$D_k$'); a.legend(loc='center right', bbox_to_anchor=(1., .42)); letter(a, 'a', .93)
q = np.linspace(1e-6, .125, 500); s = np.array(M['repair']); b.plot(q, h(q), '-', c=B, label=r'$h(Q)$'); b.plot(s[:, 0], s[:, 1], 'o', c=B, label='parities per bit, program'); b.plot(q, 1 - 2 * h(q), '-', c=O, label=r'$r=1-2h(Q)$'); b.axhline(0, c=K, lw=.7); b.axvline(.11, c=K, ls=':', lw=1.1); b.axvline(.011, c=V, ls='--', lw=1.1); b.text(.0125, .93, 'satellite', color=V, fontsize=9.5)
b.set(xlim=(0, .125), ylim=(-.1, 1.02), xlabel=r'$Q$', ylabel=r'$h,\ r$'); b.legend(loc='upper center', bbox_to_anchor=(.62, .98)); letter(b, 'b', .93); save(f, 'key')
