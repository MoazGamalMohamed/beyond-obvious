"""figs.py: the figures of the notes of Lecture 14, drawn from the files written by chain.py, starts.py, dead.py, adam.py.
   python figs.py SIMDIR OUTDIR
Symbols are those of the notes: q_l, l, sigma, sigma_*, eta. Circles, squares and triangles are measured, lines are the law or guides."""
import json, sys, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
SIM, OUT = sys.argv[1], sys.argv[2]; B, O, G, V = '#0b5fa5', '#c4470f', '#17845a', '#7a4fa3'; J = lambda n: json.load(open(f'{SIM}/{n}.json')); C, S, D, A = J('chain'), J('starts'), J('dead'), J('adam')
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'legend.frameon': False, 'legend.fontsize': 9.5, 'lines.linewidth': 1.4, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
PT = dict(mfc='white', mew=1.2, ms=5); plain = lambda v, _: f'{v:g}'


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


# ---- loudness through thirty layers, forward and backward
f, a = plt.subplots(figsize=(4.8, 3.5)); l = np.arange(31)
for g, c, m in (('1.25', O, 's'), ('1.0', G, 'o'), ('0.8', V, '^')):
    d = C['chain'][g]; a.semilogy(l, float(g) ** (2 * l), c=c, lw=1.1); a.semilogy(l[::2], np.array(d['forward'])[::2], m, c=c, label=rf'$\sigma/\sigma_*={float(g):g}$', **PT); a.semilogy(30 - l[1::4], np.array(d['backward'])[1::4], m, c=c, ms=3.5)
a.set(xlabel=r'layers crossed, $l$', ylabel=r'mean square, $q_l/q_0$', xlim=(-.5, 30.5), ylim=(1e-7, 1e10)); a.legend(loc='upper left'); save(f, 'chain')
# ---- the window
f, a = plt.subplots(figsize=(4.8, 3.5))
for n, m, c, t in (('scan', 's-', O, 'without levelling'), ('scanlevel', 'o-', B, 'every batch levelled')): d = np.array(S[n]); e = 100 * d[:, 1:]; a.loglog(d[:, 0], e.mean(1), m, c=c, label=t, **PT); a.vlines(d[:, 0], e.min(1), e.max(1), color=c, lw=1.2)
a.set(xlabel=r'width of the start, $\sigma/\sigma_*$', ylabel='validation error (%)', xlim=(.27, 3.3), ylim=(1.5, 130)); a.set_xticks([.3, .5, 1, 2, 3]); a.xaxis.set_major_formatter(plain); a.yaxis.set_major_formatter(plain); a.xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter()); a.legend(loc='center left', bbox_to_anchor=(.0, .3), fontsize=8.5); save(f, 'window')
# ---- sleepers
f, a = plt.subplots(figsize=(4.8, 3.3)); d = np.array(D['asleep']); a.plot(d[:, 0], 100 * d[:, 1], 'o-', c=V, **PT); a.set(xlabel=r'learning rate $\eta$', ylabel='rectifiers asleep (%)', xlim=(0, 2.1), ylim=(-3, 100)); save(f, 'asleep')
# ---- three walks
f, a = plt.subplots(figsize=(4.8, 3.5))
for n, m, c, t in (('adam', 'o-', B, 'Adam'), ('momentum', '^-', G, 'with momentum'), ('sgd', 's-', O, 'plain descent')): d = np.array(A['scan'][n]); a.loglog(d[:, 0], 50 * (d[:, 1] + d[:, 2]), m, c=c, label=t, **PT)
a.set(xlabel=r'learning rate $\eta$', ylabel='validation error (%)', xlim=(2e-5, 1.5), ylim=(2, 130)); a.yaxis.set_major_formatter(plain); a.legend(loc='upper left', bbox_to_anchor=(.0, .93), fontsize=9); save(f, 'walks')
# ---- hot, cold, cooled
f, a = plt.subplots(figsize=(4.8, 3.3)); t = np.arange(1, 21) * .25
for n, m, c, u in (('cold', '^-', B, r'$\eta=0.05$'), ('hot', 's-', O, r'$\eta=0.5$'), ('cooled', 'o-', G, r'$\eta$ from 0.5 to 0')): a.plot(t, 100 * np.array(D['cool'][n]), m, c=c, label=u, **PT)
a.set(xlabel=r'steps (thousands)', ylabel='validation error (%)', xlim=(0, 5.15), ylim=(1, 6.8)); a.legend(loc='upper right'); save(f, 'cool')
