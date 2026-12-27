"""figs.py: the figures of the notes of Lecture 17, drawn from the files written by small.py, facts.py, problems.py.
   python figs.py SIMDIR OUTDIR
Symbols are those of the notes: w.c, P(c|w), q(c), k, d, m."""
import json, sys, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
SIM, OUT = sys.argv[1], sys.argv[2]; B, O, G = '#0b5fa5', '#c4470f', '#17845a'; J = lambda n: json.load(open(f'{SIM}/{n}.json')); S, F, Q = J('small'), J('facts'), J('problems')
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'legend.frameon': False, 'legend.fontsize': 9.5, 'lines.linewidth': 1.4, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


# ---- the theorem of the game, not squeezed and squeezed
f, a = plt.subplots(figsize=(4.8, 4)); s, l = np.array(S['cloud5']), np.array(S['cloud60'])
a.plot(s[:, 0], s[:, 1], 's', c=O, ms=3, mfc='none', mew=.6, label='$d=5$'); a.plot(l[:, 0], l[:, 1], 'o', c=B, ms=3, mfc='white', mew=.8, label='$d=60$'); a.plot([-6, 6], [-6, 6], 'k--', lw=.9, label='theorem 1')
a.set(xlabel=r'counted in the text, $\ln[P(c|w)/q(c)]$', ylabel=r'after the game, $\mathbf{w}\cdot\mathbf{c}+\ln k$', xlim=(-5, 5), ylim=(-5, 5)); a.legend(loc='upper left'); save(f, 'theorem')
# ---- the price of squeezing
f, a = plt.subplots(figsize=(4.8, 3)); d = [2, 5, 10, 20, 60]; a.semilogy(d, [S[str(i)]['rms'] for i in d], 'o-', c=B, mfc='white', mew=1.2, ms=5, label='distance from theorem 1'); a.axhline(S['spread'], c='k', ls='--', lw=.9, label='all counts replaced by their mean')
a.set(xlabel='numbers in one arrow, $d$', ylabel='root mean square distance', xlim=(0, 62), ylim=(1e-4, 10)); a.legend(loc='lower left'); save(f, 'price')
# ---- capitals and countries
EN = 'Cairo Egypt;Paris France;London Britain;Berlin Germany;Rome Italy;Madrid Spain;Tokyo Japan;Moscow Russia;Beijing China;Baghdad Iraq;Damascus Syria;Beirut Lebanon;Riyadh Saudi-Arabia;Sanaa Yemen;Khartoum Sudan;Tripoli Libya;Rabat Morocco;Ankara Turkey;Tehran Iran;Athens Greece;Vienna Austria;Warsaw Poland;Lisbon Portugal;Stockholm Sweden;Oslo Norway;Brussels Belgium;Kabul Afghanistan;Doha Qatar;Havana Cuba;Budapest Hungary;Prague Czechia;Kyiv Ukraine;Helsinki Finland'.split(';')
f, a = plt.subplots(figsize=(6.2, 4)); c, l = np.array(F['flat']['cap']), np.array(F['flat']['land'])
for u, v in zip(l, c): a.plot(*zip(u, v), c='.75', lw=.7, zorder=0)
a.plot(*c.T, 'o', c=B, mfc='white', mew=1.2, ms=5, label='capitals'); a.plot(*l.T, 's', c=O, mfc='white', mew=1.2, ms=5, label='countries')
for i in (0, 13, 17, 2, 1, 20):
    a.plot(*zip(l[i], c[i]), c='.25', lw=1); a.plot(*c[i], 'o', c=B, ms=5.5); a.plot(*l[i], 's', c=O, ms=5.5); n = EN[i].split(); a.text(.49, c[i][1], n[0], fontsize=9.5, va='center'); a.text(-.46, l[i][1], n[1], fontsize=9.5, va='center', ha='right')
r = max(abs(np.r_[c, l][:, 0])) * 1.5; a.set(xlabel='along the mean step from country to capital', ylabel='largest spread of the rest', xlim=(-r, r), ylim=(-.75, .95)); a.legend(loc='upper center', ncol=2); save(f, 'capitals')
# ---- the step averaged
f, a = plt.subplots(figsize=(4.8, 3)); m = [1, 2, 5, 10, 34]; a.semilogx(m, [100 * Q['8'][str(i)] for i in m], 'o-', c=G, mfc='white', mew=1.2, ms=5); a.set(xlabel='countries in the mean step, $m$', ylabel='right capitals (%)', xlim=(.9, 40), ylim=(0, 100)); save(f, 'mean')
