"""figs.py: the data figures of the notes of Lecture 3, drawn from the files that sim/neutron.py and sim/chips.py write.
   python figs.py neutron.json chips.json OUTDIR
Symbols are those of the notes: B, B_1, m, P, delta, r_j."""
import json, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
S, C, OUT = json.load(open(sys.argv[1])), json.load(open(sys.argv[2])), sys.argv[3]; B, O, G, K = '#0b5fa5', '#c4470f', '#17845a', '#222222'
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True,
                     'ytick.right': True, 'xtick.minor.visible': True, 'ytick.minor.visible': True, 'xtick.major.size': 5, 'ytick.major.size': 5, 'xtick.minor.size': 2.5, 'ytick.minor.size': 2.5, 'legend.frameon': False, 'legend.fontsize': 9.5,
                     'legend.handlelength': 1.8, 'lines.linewidth': 1.5, 'lines.markersize': 4.6, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})


def frame(height, **k):
    f, a = plt.subplots(2, 1, figsize=(4.6, height), **k)
    for x, t in zip(a, 'ab'): x.text(.018, .955, f'({t})', transform=x.transAxes, va='top', ha='left', fontsize=11.5)
    return f, a


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


# 1. the neutron: its moment is back after one turn, the count after two. B_1 is the field that brings the moment back for the first time (read from the wave)
b, m, P, lots = np.array(S['u']) / S['one'], np.array(S['moment'])[:, 1], np.array(S['P']), np.array(S['lots']); q = np.linspace(0, b[-1], 600)
f, (a, c) = frame(5.6, sharex=True); f.subplots_adjust(hspace=.08)
a.plot(q, np.cos(2 * np.pi * q), c=K, lw=1.2, label=r'$\cos\delta$'); a.plot(b, m, 'o', c=B, label='wave equation'); a.set(ylim=(-1.2, 1.85), yticks=(-1, 0, 1), ylabel=r'$m$'); a.legend(loc='upper right', ncol=2)
c.plot(q, (1 + np.cos(np.pi * q)) / 2, c=K, lw=1.2, label=r'$\frac{1}{2}(1+\cos\frac{\delta}{2})$')
for k in range(lots.shape[1] if lots.shape[0] == len(b) else lots.shape[0]): c.plot(b, lots[:, k] if lots.shape[0] == len(b) else lots[k], '.', c=O, ms=4.6, alpha=.6, mew=0, label='12 start directions' if k == 0 else None)
c.plot(b, P, 'o', c=B, mfc='none', mew=1.1, label='unpolarized'); c.set(xlim=(-.03, b[-1] + .03), ylim=(-.06, 1.62), yticks=(0, .5, 1), xticks=(0, .5, 1, 1.5, 2), xlabel=r'$B/B_1$', ylabel='$P$'); c.legend(loc='upper right', ncol=2, columnspacing=1.2)
for x in (a, c): [x.axvline(v, c='#999999', lw=.8, ls=':', ymax=.7) for v in (1, 2)]
save(f, 'neutron')

# 2. twelve gates drawn by lot: distances between the points stay, and the angle of the rotation
r = np.array(C['before']); i, j = np.triu_indices(len(r), 1); d = lambda p: np.linalg.norm(p[i] - p[j], axis=1)


def spin(axis, t):
    co, s = np.cos(t), np.sin(t); return np.array([[1, 0, 0], [0, co, -s], [0, s, co]]) if axis == 'x' else np.array([[co, -s, 0], [s, co, 0], [0, 0, 1]])


def board(areas):
    R = np.eye(3)
    for t, k in zip(areas, 'mdmdm'): R = (spin('x', 2 * t) if k == 'm' else spin('z', -t)) @ R
    return np.degrees(np.arccos((np.trace(R) - 1) / 2))


f, (a, c) = frame(7.4); f.subplots_adjust(hspace=.28)
a.plot((0, 2), (0, 2), c=K, lw=1.2, label='no change')
for k, g in enumerate(C['gates']): a.plot(d(r), d(np.array(g['after'])), '.', c=B, ms=3.0, alpha=.35, mew=0, label='wave equation' if k == 0 else None)
a.set(xlim=(0, 2.05), ylim=(0, 2.05), xticks=(0, .5, 1, 1.5, 2), yticks=(0, .5, 1, 1.5, 2), xlabel=r'$|\vec r_j-\vec r_k|$ before the gate', ylabel=r'$|\vec r_j-\vec r_k|$ behind the gate'); a.legend(loc='lower right', markerscale=2.4)
t = [board(g['areas']) for g in C['gates']]; c.plot((0, 180), (0, 180), c=K, lw=1.2, label='equal angles'); c.plot(t, [g['angle'] for g in C['gates']], 'o', c=O, mfc='white', mew=1.2, label='12 gates')
c.set(xlim=(0, 185), ylim=(0, 185), xticks=(0, 45, 90, 135, 180), yticks=(0, 45, 90, 135, 180), xlabel=r'$\delta$ from the matrices (degrees)', ylabel=r'$\delta$ from the points (degrees)'); c.legend(loc='lower right'); save(f, 'chips')
print('largest difference of the angles', round(max(abs(x - g['angle']) for x, g in zip(t, C['gates'])), 2), 'degrees; largest change of a distance', round(max(float(abs(d(np.array(g['after'])) - d(r)).max()) for g in C['gates']), 5))
