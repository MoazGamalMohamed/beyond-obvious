"""figs.py: the figures of the notes of Lecture 16, drawn from the files written by main.py and tune.py.
   python figs.py SIMDIR OUTDIR
Symbols are those of the notes: theta, R(theta), D. Circles and squares are measured, lines are guides."""
import json, sys, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
SIM, OUT = sys.argv[1], sys.argv[2]; B, O, G, V = '#0b5fa5', '#c4470f', '#17845a', '#7a4fa3'; J = lambda n: json.load(open(f'{SIM}/{n}.json')); P, M, T = J('plain'), J('moved'), J('tune')
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'legend.frameon': False, 'legend.fontsize': 9.5, 'lines.linewidth': 1.4, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
PT = dict(mfc='white', mew=1.2, ms=5)


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


# ---- moved digits
f, a = plt.subplots(figsize=(4.8, 3.3))
for d, m, c, t in ((P, 's-', O, 'trained on the pictures as they are'), (M, 'o-', G, 'trained on moved pictures')): s = np.array(d['shift']); a.plot(s[:, 0], 100 * s[:, 1], m, c=c, label=t, **PT)
a.axvline(4, c='k', ls='--', lw=.9); a.set(xlabel='digit moved by (points)', ylabel='test error (%)', xlim=(-.2, 6.2), ylim=(-2, 72)); a.legend(loc='upper left'); save(f, 'moved')
# ---- the first layer
f, a = plt.subplots(2, 8, figsize=(8.2, 2.5)); W = np.array(T['plain']['filters'])
for x, w, d in zip(a.ravel(), W, T['plain']['narrow']): x.imshow(w, cmap='RdBu_r', vmin=-abs(w).max(), vmax=abs(w).max(), interpolation='nearest'); x.set_xticks([]); x.set_yticks([]); x.set_title(rf'$D={d:.2f}$', fontsize=9.5)
save(f, 'filters')
# ---- three tuning curves
f, a = plt.subplots(figsize=(4.8, 3.3)); C = np.maximum(np.array(T['plain']['curves']), 0); D = np.array(T['plain']['narrow']); best = C.argmax(1) * 5; pick = []
for goal in (60, 180, 300): k = min((i for i in np.where(D > .7)[0] if i not in pick), key=lambda i: abs((best[i] - goal + 180) % 360 - 180)); pick.append(k)
for k, c, m in zip(pick, (B, O, G), 'os^'): v = np.append(C[k], C[k][0]) / C[k].max(); t = np.arange(73) * 5; a.plot(t, v, c=c); a.plot(t[::4], v[::4], m, c=c, label=rf'$D={D[k]:.2f}$', **PT)
a.set(xlabel=r'direction of the edge, $\theta$ (degrees)', ylabel=r'loudest answer, $R(\theta)/R_{\max}$', xlim=(0, 360), ylim=(-.04, 1.35)); a.set_xticks(range(0, 361, 60)); a.legend(loc='upper center', ncol=3); save(f, 'tuning')
