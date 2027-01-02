"""figs.py: the data figures of the notes of Lecture 17, drawn from the file that the simulation writes.
   python figs.py OUTDIR          (reads nut.json in OUTDIR)
Symbols are those of the notes: I_1 < I_2 < I_3, omega_2, theta, varepsilon, T, ell. Points are results of the program; a line from a formula is named in the caption."""
import json, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
OUT = sys.argv[1]; D = json.load(open(f'{OUT}/nut.json')); B, O, G, K, P = '#0b5fa5', '#c4470f', '#17845a', '#222222', '#7a4fb5'; pi = np.pi
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True,
                     'ytick.right': True, 'xtick.minor.visible': True, 'ytick.minor.visible': True, 'xtick.major.size': 5, 'ytick.major.size': 5, 'xtick.minor.size': 2.5, 'ytick.minor.size': 2.5, 'legend.frameon': False,
                     'legend.handlelength': 1.8, 'lines.linewidth': 1.5, 'lines.markersize': 4.2, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})


def col(n, h, share=False, s=.3): f, a = plt.subplots(n, 1, figsize=(4.6, h), sharex=share, squeeze=False); f.subplots_adjust(hspace=s); return f, a[:, 0]
def tag(x, t, y=.955, X=.018): x.text(X, y, t, transform=x.transAxes, va='top', fontsize=11.5)
def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


# 1. six masses on springs: the flips, and the waiting time against the size of the push
f, (p, z) = col(2, 6.6); S = D['nut']; t = np.arange(len(S['angle'])) * .04; p.plot(t, S['angle'], c=B)
for c in S['euler']:
    if c < t[-1]: p.axvline(c, c=O, lw=1, ls='--')
p.set(xlim=(0, 12), ylim=(-6, 198), yticks=(0, 45, 90, 135, 180), xlabel='$t$ (s)', ylabel=r'$\theta$ (degrees)'); tag(p, '(a)', X=.03)
S = D['wait']; z.semilogx(S['push'], S['gap'], 'o', c=K); q = np.array([3e-7, 3e-1]); z.plot(q, S['gap'][-1] - S['rule'] * np.log10(q / S['push'][-1]), c=O); z.set(xlim=(3e-7, 3e-1), ylim=(0, 10), xlabel=r'$\varepsilon$', ylabel='time between flips (s)'); tag(z, '(b)', X=.93); save(f, 'flip')

# 2. the light rod and the bead on the hoop; the phone
f, (p, z) = col(2, 6.6); S = D['hoop']; b = np.degrees(np.array(S['bead'])); p.plot(np.arange(len(b)) * .01, b, c=O, label='bead on the hoop'); u = np.degrees(np.array(S['nut'])); p.plot(np.array(S['t'])[::8], u[::8], 'o', c=K, label='light rod'); p.set(xlim=(0, 3), ylim=(-6, 198), yticks=(0, 45, 90, 135, 180), xlabel='$t$ (s)', ylabel=r'$\theta$ (degrees)'); p.legend(loc='lower center', bbox_to_anchor=(.47, .08)); tag(p, '(a)', X=.03)
S = D['phone']; w = np.array(S['w']); [z.plot(S['t'], w[:, i], c=c, label=rf'$\omega_{i + 1}$') for i, c in enumerate((B, O, G))]; z.axhline(0, c=K, lw=.6); z.set(xlim=(0, .6), ylim=(-21, 21), xlabel='$t$ (s)', ylabel='spin (rad/s)'); z.legend(loc='lower left'); tag(z, '(b)', X=.93); save(f, 'rod')

# 3. rubbing springs: the energy, and which axis points along ell
f, (p, z) = col(2, 6.2, share=True, s=.08); S = D['rub']; p.plot(S['t'], S['E'], c=O); p.axhline(S['rule'], c=K, lw=1, ls='--'); p.set(ylim=(0, 1.08), ylabel='$T/T(0)$'); tag(p, '(a)', X=.93)
q = np.degrees(np.arccos(np.clip(np.abs(S['small']), 0, 1))); z.plot(S['t'], q, c=B, label='smallest axis'); q = np.degrees(np.arccos(np.clip(np.abs(S['large']), 0, 1))); z.plot(S['t'], q, c=G, label='largest axis'); z.set(xlim=(0, 260), ylim=(0, 108), yticks=(0, 30, 60, 90), xlabel='$t$ (s)', ylabel=r'angle with $\vec\ell$ (degrees)'); z.legend(loc='center right'); tag(z, '(b)', X=.93); save(f, 'rub')
