"""figs.py: the data figures of the notes of Lecture 16, drawn from the file that the simulation writes.
   python figs.py OUTDIR          (reads foucault.json in OUTDIR)
Symbols are those of the notes: x, y, lambda, alpha, A, R. All lengths of the disk in units of the start, of the storm in units of its size. Points are results of the program or measurements; a line from a formula is named in the caption."""
import json, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
OUT = sys.argv[1]; D = json.load(open(f'{OUT}/foucault.json')); B, O, G, K, P = '#0b5fa5', '#c4470f', '#17845a', '#222222', '#7a4fb5'; pi = np.pi
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True,
                     'ytick.right': True, 'xtick.minor.visible': True, 'ytick.minor.visible': True, 'xtick.major.size': 5, 'ytick.major.size': 5, 'xtick.minor.size': 2.5, 'ytick.minor.size': 2.5, 'legend.frameon': False,
                     'legend.handlelength': 1.8, 'lines.linewidth': 1.5, 'lines.markersize': 4.2, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})


def col(n, h, share=False, s=.3): f, a = plt.subplots(n, 1, figsize=(4.6, h), sharex=share, squeeze=False); f.subplots_adjust(hspace=s); return f, a[:, 0]
def tag(x, t, y=.955, X=.018): x.text(X, y, t, transform=x.transAxes, va='top', fontsize=11.5)
def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


# 1. one motion, two papers; the pendulum over the pole in the axes of the floor
f, (p, z) = col(2, 8.6, s=.24); c = np.linspace(0, 2 * pi, 200); d = D['disk']
p.plot(np.cos(c), np.sin(c), c=K, lw=.8); p.plot(np.array(d['out'][0]) / 1.2, np.array(d['out'][1]) / 1.2, c=B, label='from outside'); p.plot(np.array(d['on'][0]) / 1.2, np.array(d['on'][1]) / 1.2, c=O, label='on the disk'); p.plot(-1, 0, 'o', c=K); p.legend(loc='lower center', ncols=2, bbox_to_anchor=(.5, -.01)); tag(p, '(a)')
z.plot(D['star']['x'], D['star']['y'], c=G, lw=.8); z.plot(1, 0, 'o', c=K); tag(z, '(b)')
for x in (p, z): x.set(aspect='equal', xlim=(-1.15, 1.15), xlabel='$x$', ylabel='$y$')
p.set_ylim(-1.3, 1.15); z.set_ylim(-1.15, 1.15); save(f, 'papers')

# 2. thirteen pendulums on a turning ball; the thin ellipse that turns by itself
f, (p, z) = col(2, 7.0); S = D['pend']; L = np.linspace(-90, 90, 200); p.plot(L, 360 * np.sin(np.radians(L)), c=O); p.plot(S['lat'], S['day'], 'o', c=K); p.plot(S['lat'][-1], S['day'][-1], 'o', c=B, ms=7, mfc='none', mew=1.5); p.set(xlim=(-95, 95), xticks=(-90, -45, 0, 45, 90), ylim=(-400, 400), yticks=(-360, -180, 0, 180, 360), xlabel=r'$\lambda$ (degrees)', ylabel='turn of the line (degrees)'); tag(p, '(a)')
S = D['ellipse']; z.plot(S['x'], S['y'], c=B, lw=.9); z.set(aspect='equal', xlim=(-1.1, 1.1), ylim=(-.62, .62), xlabel='$x/a$', ylabel='$y/a$'); tag(z, '(b)'); save(f, 'paris')

# 3. the arrow: cap and crooked loops
f, (p, z) = col(2, 7.0); S = D['arrow']; L = np.linspace(0, 90, 100); p.plot(L, 360 * (1 - np.sin(np.radians(L))), c=O); p.plot(S['lat'], S['turn'], 'o', c=K); p.set(xlim=(0, 90), xticks=(0, 30, 60, 90), ylim=(0, 380), yticks=(0, 90, 180, 270, 360), xlabel=r'$\lambda$ (degrees)', ylabel=r'$\alpha$ (degrees)'); tag(p, '(a)', X=.93)
q = np.array(S['loops']); z.plot([0, 2.8], [0, 2.8], c=O); z.plot(q[:, 0], q[:, 1], 'o', c=K); z.set(xlim=(0, 2.8), ylim=(0, 2.8), xlabel='$A/R^2$', ylabel=r'$\alpha$ (rad)'); tag(z, '(b)'); save(f, 'arrow')

# 4. air drawn to a low pressure, north and south
f, ax = col(2, 8.6, s=.24)
for x, k, t, c in ((ax[0], 'north', '(a)', B), (ax[1], 'south', '(b)', G)):
    X, Y = (np.array(v) for v in D['storm'][k])
    for j in range(X.shape[1]): x.plot(X[:, j], Y[:, j], c=c, lw=.9); x.plot(X[0, j], Y[0, j], 'o', c=K, ms=3)
    x.plot(0, 0, '+', c=O, ms=9); x.set(aspect='equal', xlim=(-1.15, 1.15), ylim=(-1.15, 1.15), xlabel=r'$x/\ell$', ylabel=r'$y/\ell$'); tag(x, t)
save(f, 'storm')
