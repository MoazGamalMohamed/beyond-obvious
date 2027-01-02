"""figs.py: the data figures of the notes of Lecture 3, drawn from the files that the two simulations write.
   python figs.py OUTDIR          (reads double.json and lift.json in OUTDIR)
Symbols are those of the notes: t, r, theta_1, theta_2, F_1, F_2, z, a, b, v, g. Lines are formulas, points are simulations."""
import json, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
OUT = sys.argv[1]; D, LI = (json.load(open(f'{OUT}/{k}.json')) for k in ('double', 'lift')); B, O, G, K, P = '#0b5fa5', '#c4470f', '#17845a', '#222222', '#7a4fb5'
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True,
                     'ytick.right': True, 'xtick.minor.visible': True, 'ytick.minor.visible': True, 'xtick.major.size': 5, 'ytick.major.size': 5, 'xtick.minor.size': 2.5, 'ytick.minor.size': 2.5, 'legend.frameon': False, 'legend.fontsize': 9.5,
                     'legend.handlelength': 1.8, 'lines.linewidth': 1.5, 'lines.markersize': 4.2, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})


def frame(n, height, share=True, side='left', **k):
    f, a = plt.subplots(n, 1, figsize=(4.6, height), sharex=share, squeeze=False, **k); a = a[:, 0]
    for i, x in enumerate(a if n > 1 else []): x.text(.975 if side[i:i + 1] == 'r' else .018, .955, f'({"abc"[i]})', transform=x.transAxes, va='top', ha='right' if side[i:i + 1] == 'r' else 'left', fontsize=11.5)
    return f, a


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


# 1. a free ball on a straight line, seen in polar coordinates: points = numerical differences of places on the line
b, v = 1., 2.; u = np.linspace(-1.5, 1.5, 400); h = 1e-3; far = lambda t: np.hypot(b, v * t); s = np.linspace(-1.4, 1.4, 21); acc = (far(s + h) - 2 * far(s) + far(s - h)) / h ** 2; ang = (np.arctan2(v * (s + h), b) - np.arctan2(v * (s - h), b)) / (2 * h)
f, (p, q) = frame(2, 5.0, side='ll'); f.subplots_adjust(hspace=.07); p.plot(u, np.sqrt(b * b + v * v * u * u), c=B, label=r'$r=\sqrt{b^2+v^2t^2}$'); p.plot(s, far(s), 'o', c=K, label='straight line'); p.set(ylabel='$r$ (m)', ylim=(0, 3.5)); p.legend(loc='upper center')
q.plot(u, b ** 4 * v ** 2 / b ** 2 / np.sqrt(b * b + v * v * u * u) ** 3, c=O, label=r'$r\,\dot\theta^{\,2}=b^2v^2/r^3$'); q.plot(s, acc, 'o', c=K, label=r'$\ddot r$ of the straight line'); q.set(xlim=(-1.5, 1.5), ylim=(0, 5.4), xlabel='$t$ (s)', ylabel=r'acceleration of $r$ (m/s$^2$)'); q.legend(loc='upper right', fontsize=9); save(f, 'free'); assert np.abs(acc - far(s) * ang ** 2).max() < 1e-3

# 2. the double pendulum: the two equations and Newton's law alone
dt = D['dt']; A, N, F, E = np.array(D['ang']), np.array(D['newton']), np.array(D['ten']), np.array(D['dist']); k = round(6 / dt) + 1; t = np.arange(k) * dt
n1 = np.unwrap(np.arctan2(N[:k, 0], -N[:k, 1])); n2 = np.unwrap(np.arctan2(N[:k, 2] - N[:k, 0], -(N[:k, 3] - N[:k, 1])))
f, (p, q, w) = frame(3, 7.6, side='lrl', gridspec_kw={'height_ratios': [1.25, 1, 1]}); f.subplots_adjust(hspace=.07)
p.plot(t, A[:k, 0], c=O, label=r'$\theta_1$'); p.plot(t, A[:k, 1], c=B, label=r'$\theta_2$'); p.plot(t[::20], n1[::20], 'o', c=O, ms=3.6, mfc='w', label=r"$\theta_1$, Newton's law"); p.plot(t[::20], n2[::20], 's', c=B, ms=3.4, mfc='w', label=r"$\theta_2$, Newton's law"); lo, hi = min(A[:k].min(), 0), A[:k].max(); p.set(ylabel='angle (rad)', ylim=(lo - .8, hi + 3.2)); p.legend(ncol=2, loc='upper right', columnspacing=1.2)
q.plot(t, F[:k, 0], c=O, label=r'$F_1/mg$'); q.plot(t, F[:k, 1], c=B, ls='--', lw=1.2, label=r'$F_2/mg$'); q.axhline(0, c='#aaaaaa', lw=.7); q.set(ylabel='force in the rod / $mg$', ylim=(min(F[:k].min() * 1.15, -1), F[:k].max() * 1.28)); q.legend(loc='upper left', ncol=2)
w.semilogy(t[1:], np.maximum(E[1:k], 1e-9), c=K); w.axhline(1e-3, c='#888888', ls='--', lw=1.1); w.text(.12, 1.5e-3, '1 mm', fontsize=9.5); w.set(xlim=(0, 6), ylim=(1e-7, 1e-1), xlabel='$t$ (s)', ylabel='distance (m)'); f.align_ylabels(); save(f, 'race'); assert E[:round(5 / dt)].max() < 1e-3

# 3. two copies
l = D['l']; C = [np.array(c) for c in D['copies']]; low = lambda c: np.c_[l * np.sin(c[:, 0]) + l * np.sin(c[:, 1]), -l * np.cos(c[:, 0]) - l * np.cos(c[:, 1])]; d = np.hypot(*(low(C[0]) - low(C[1])).T); t = np.arange(len(d)) * dt
f, (p,) = frame(1, 3.3); p.semilogy(t, np.maximum(d, 1e-5), c=B); p.axhline(4 * l, c='#888888', ls='--', lw=1.1); p.text(.4, 4.7 * l, r'$4\ell$, the largest possible', fontsize=9.5); p.set(xlim=(0, 8), ylim=(1e-4, 20), xlabel='$t$ (s)', ylabel='distance between the lower balls (m)'); save(f, 'chaos')

# 4. the lift
f, (p,) = frame(1, 3.5); g = 10.
for name, a, c, mk, lab in (('fall', -g, G, '^', r'$a=-g$'), ('rest', 0., B, 'o', r'$a=0$'), ('up', 2., O, 's', r'$a=2$ m/s$^2$')):
    z = np.array(LI['rest'][name]); t = np.arange(len(z)) * .01; ok = z >= 0; u = np.linspace(0, min(.5, np.sqrt(3 / (g + a)) if g + a > 0 else .5), 200); p.plot(u, 1.5 - .5 * (g + a) * u ** 2, c=c, lw=1.2); p.plot(t[ok][::3], z[ok][::3], mk, c=c, label=lab)
p.set(xlim=(0, .5), ylim=(0, 1.8), xlabel='$t$ (s)', ylabel='height above the floor $z$ (m)'); p.legend(loc='lower left'); save(f, 'lift'); print('four figures written')
