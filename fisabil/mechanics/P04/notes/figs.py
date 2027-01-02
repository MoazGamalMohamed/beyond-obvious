"""figs.py: the four data figures of the written solutions of problem session 4, drawn from the file that sim/voyage.py writes.
   python figs.py OUTDIR          (reads voyage.json in OUTDIR)
Symbols are those of the notes: x, h, v, b, R, A, E, r, t. Lines are formulas, points are simulations."""
import json, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
OUT = sys.argv[1]; D = json.load(open(f'{OUT}/voyage.json')); B, O, G, K, P = '#0b5fa5', '#c4470f', '#17845a', '#222222', '#7a4fb5'
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True,
                     'ytick.right': True, 'xtick.minor.visible': True, 'ytick.minor.visible': True, 'xtick.major.size': 5, 'ytick.major.size': 5, 'xtick.minor.size': 2.5, 'ytick.minor.size': 2.5, 'legend.frameon': False, 'legend.fontsize': 9.5,
                     'legend.handlelength': 1.8, 'lines.linewidth': 1.5, 'lines.markersize': 4.2, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})


def frame(height=3.3): return plt.subplots(figsize=(4.6, height))
def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


# 1. the ship as it is seen from the station
S = D['chase']; f, p = frame(3.0); p.plot(S['x'], S['h'], c=G, label='braking, 3 m/s'); p.plot(S['x2'], S['h2'], c=O, label='pushing, 3 m/s'); p.plot(0, 0, 's', c=K, ms=7, label='station'); p.plot(-50, 0, 'o', c=B, ms=6, label='start')
p.set(xlim=(-112, 12), ylim=(-14, 21), xlabel='$x$ (km)', ylabel='$h$ (km)'); p.legend(loc='upper right', ncol=2, columnspacing=1.2); save(f, 'chase')

# 2. the net of the Earth against the speed far away
S = D['net']; f, p = frame(3.0); v = np.linspace(2.9, 32, 300); p.plot(v, 1 + (S['ve'] / v) ** 2, c=B, label=r'$1+v_e^2/v^2$'); p.plot(S['v'], S['area'], 'o', c=K, label='last stone that touches'); p.axhline(1, c='#999999', lw=.8, ls='--'); p.set(xlim=(0, 32), ylim=(0, 16), xlabel='$v$ (km/s)', ylabel=r'$b^2/R^2$'); p.legend(); save(f, 'net')

# 3. the energy that comes back from a nucleus
S = D['stone']; f, p = frame(3.0); a = np.linspace(4, 62, 300); p.plot(a, ((a - 4) / (a + 4)) ** 2, c=B, label=r'$\left(\frac{A-4}{A+4}\right)^2$')
for n, (A, s, _) in S.items(): p.plot(A, s, 'o', c=K, label='electric push only' if n == 'C' else None); p.annotate(n, (A, s), xytext=(-5, 6) if n != 'Si' else (6, -12), textcoords='offset points', ha='right' if n != 'Si' else 'left')
p.set(xlim=(0, 62), ylim=(0, .9), xlabel='$A$', ylabel="$E'/E$"); p.legend(loc='lower right'); save(f, 'stone')

# 4. past Jupiter, seen from Jupiter and from the Sun
S = D['swing']; f, p = frame(3.9); x, y, py = (np.array(S[k]) for k in ('x', 'y', 'py')); p.plot(x, y, c=B, label='seen from Jupiter'); p.plot(x, y + py, c=G, label='seen from the Sun'); p.axvline(0, c=O, lw=.9, ls=':'); p.plot(0, 0, 'o', c=O, ms=6, label='Jupiter'); p.set(xlim=(-55, 30), ylim=(-65, 100), xlabel='$x\\,/\\,R_J$', ylabel='$y\\,/\\,R_J$'); p.legend(loc='upper left'); save(f, 'swing')
