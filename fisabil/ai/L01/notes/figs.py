"""figs.py: all figures of the notes of Lecture 1, drawn from the files written by the programs in sim/ (leftright, converge, forever, hand, letters6, limits).
   python figs.py SIMDIR OUTDIR
Symbols are those of the notes: x_1, x_2, w, d, b, s, u, g, R, M, h_1, h_2."""
import json, os, sys, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
SIM, OUT = sys.argv[1], sys.argv[2]; B, O, G, K, P, Y = '#0b5fa5', '#c4470f', '#17845a', '#222222', '#7a4fa3', '#b8860b'; J = lambda n: json.load(open(f'{SIM}/{n}.json'))
HERE = os.path.dirname(os.path.abspath(__file__)); AR = next(p for p in (HERE + '/fonts/Amiri-Regular.ttf', '/usr/share/fonts/opentype/fonts-hosny-amiri/Amiri-Regular.ttf') if os.path.exists(p))
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'legend.frameon': False, 'legend.fontsize': 9.5, 'lines.linewidth': 1.5, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
PT = dict(ls='', mfc='white', mew=1.2, ms=5); YES = dict(ls='', marker='o', c=B, mfc=B, ms=8); NO = dict(ls='', marker='s', c=O, mfc=O, ms=7.5)


def frame(n, height, w=4.6, side='lll', **k):
    f, a = plt.subplots(n, 1, figsize=(w, height), squeeze=False, **k); a = a[:, 0]
    if n > 1:
        f.subplots_adjust(hspace=.30)
        for i, x in enumerate(a): x.text(.018 if side[i] == 'l' else .982, .955, f'({"abc"[i]})', transform=x.transAxes, va='top', ha='left' if side[i] == 'l' else 'right', fontsize=11.5, zorder=9)
    return f, a


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


def arrow(a, p, q, c, lw=2): a.annotate('', q, p, arrowprops=dict(arrowstyle='-|>', color=c, lw=lw, mutation_scale=17, shrinkA=0, shrinkB=0), zorder=6)


# 1. the line of the neighbourhood: weights (-1, -3), bias 2
f, (a,) = frame(1, 4.5); w, b = np.array([-1., -3.]), 2.; x = np.array([-1.2, 2.6]); L = (b + w[0] * x) / -w[1]; a.fill_between(x, L, -3, color=B, alpha=.09, lw=0); a.fill_between(x, L, 3, color=O, alpha=.09, lw=0); a.plot(x, L, c=K, lw=1.8)
p = np.array([1.7, .1]); arrow(a, p, p + .32 * w, Y, 2.4); arrow(a, p, p + np.array([-.9, .3]), G, 2.2); e = np.array([-3, 1]) / np.sqrt(10) * .13; v = w / np.sqrt(10) * .13; a.plot(*np.array([p + e, p + e + v, p + v]).T, c=K, lw=1); a.text(1.50, -.92, r'$\mathbf{w}$', color=Y, fontsize=15); a.text(1.02, .43, r'$\mathbf{d}$', color=G, fontsize=15)
for q in ((0, 0), (1, 0), (0, 1), (1, 1)): a.plot(*q, **(YES if w @ q + b > 0 else NO), zorder=7)
a.text(-1.0, -.75, r'$s>0$', color=B, fontsize=13); a.text(1.8, 1.15, r'$s<0$', color=O, fontsize=13); a.text(-1.05, 1.13, r'$s=0$', color=K, fontsize=13); a.set(xlim=(-1.2, 2.6), ylim=(-1.2, 1.6), xlabel=r'$x_1$', ylabel=r'$x_2$', aspect='equal'); save(f, 'line')

# 2. the squares: the weights after the hundred squares; right answers on new squares
q = J('leftright'); W = np.array(q['run']['W'][-1]); m = np.abs(W).max(); f, (a, c) = plt.subplots(2, 1, figsize=(4.6, 8.0), gridspec_kw=dict(height_ratios=[1.12, 1], hspace=.27)); im = a.imshow(W, cmap='RdBu', vmin=-m, vmax=m, extent=(.5, 20.5, 20.5, .5)); a.axvline(10.5, c=K, lw=1, ls='--'); a.minorticks_off(); a.set(xticks=[1, 5, 10, 15, 20], yticks=[1, 5, 10, 15, 20], xlabel='column', ylabel='row'); h = f.colorbar(im, ax=a, fraction=.046, pad=.03, ticks=range(-m, m + 1)); h.set_label(r'weight $w_i$'); h.ax.minorticks_off(); a.text(.03, .965, '(a)', transform=a.transAxes, va='top', fontsize=11.5)
for k, col, mk, lab in (('direct', B, 'o', 'the points themselves'), ('random', O, 's', 'through fixed random wires')): z = q[k]; t = z['marks']; c.plot(t, 100 * np.array(z['new']), c=col, marker=mk, label=lab, **{**PT, 'ls': '-', 'ms': 4.5})
c.axhline(50, c=K, lw=.8, ls=':'); c.set(xlabel='squares shown', ylabel='right answers on new squares (%)', xlim=(-2, 102), ylim=(45, 102)); c.legend(loc='lower right', bbox_to_anchor=(1, .14)); c.text(.018, .955, '(b)', transform=c.transAxes, va='top', fontsize=11.5); save(f, 'squares')

# 3. the traveller: advance and distance; the points that are wrong after every correction
q = J('converge'); H = np.array([h[:4] for h in q['H']]); m = np.arange(0, 27.1, .1); f, (a, b) = frame(2, 7.0, side='lr'); a.plot(m, q['R'] * np.sqrt(m), c=O, lw=1.4, label=r'$R\sqrt{M}$'); a.plot(H[:, 0], H[:, 2], 's', c=O, label=r'$|\mathbf{w}_M|$', **PT); a.plot(H[:, 0], H[:, 1], 'o', c=B, label=r'$\mathbf{u}\cdot\mathbf{w}_M$', **PT); a.plot(m, q['g'] * m, c=B, lw=1.4, label=r'$g\,M$')
a.set(xlabel=r'$M$', ylabel='advance and distance', xlim=(0, 27), ylim=(0, 9)); a.legend(loc='upper left', bbox_to_anchor=(.09, 1)); b.step(H[:, 0], H[:, 3], where='mid', c=K, lw=1); b.plot(H[:, 0], H[:, 3], 'o', c=G, **PT); b.set(xlabel=r'$M$', ylabel='wrong points, of 60', xlim=(0, 27), ylim=(-1, 34)); save(f, 'traveller')

# 4. the ceiling: every experiment of the lecture in one picture
z = np.array(q['all']); L = J('limits'); F = J('forever'); f, (a,) = frame(1, 4.4); g = np.array([1, 1e5]); a.loglog(g, g, c=G, lw=1.6, label=r'$M=(R/g)^2$'); a.loglog(z[:, 3], z[:, 2], '.', c=B, ms=3.5, alpha=.6, label='480 sets of 100 points'); T = np.array(L['tight']); a.loglog(T[:, 2], T[:, 1], 'D', c=K, label='one lamp for every example', **{**PT, 'ms': 5.5}); S = np.array(L['sizes']); a.loglog(S[:, 3], S[:, 1], 's', c=O, label='squares of one size', **{**PT, 'ms': 5.5}); a.loglog([F['bound']], [np.mean([len(t) for t in F['mistakes']])], '*', c=P, ms=12, label='squares of 4 to 7 points')
a.fill_between(g, g, 1e6, color=K, alpha=.07, lw=0); a.text(4.2, 1.3e4, 'forbidden', color='#555555', fontsize=12); a.set(xlabel=r'$(R/g)^2$', ylabel=r'mistakes $M$', xlim=(1.5, 3e4), ylim=(1, 1e5)); a.legend(loc='upper center', bbox_to_anchor=(.46, -.15), ncol=2, handletextpad=.4, columnspacing=1.2); save(f, 'ceiling')

# 5. the lamp on the stairs: the weights go round; three neurons, two lines
q = np.array([h[4:7] for h in J('hand')['lamp']][:24]); f, (a, b) = frame(2, 7.6, side='rl', gridspec_kw=dict(height_ratios=[.72, 1])); t = np.arange(1, 25)
for i, (c, l, mk, o) in enumerate(((B, r'$w_1$', 'o', .05), (O, r'$w_2$', 's', 0), (G, r'$b$', '^', -.05))): a.plot(t, q[:, i] + o, c=c, marker=mk, label=l, **{**PT, 'ls': '-', 'ms': 4.6})
a.set(xlabel='looks', ylabel='weights', xlim=(0, 25), ylim=(-1.45, 3.1), yticks=[-1, 0, 1, 2], xticks=range(0, 25, 4)); a.xaxis.set_minor_locator(plt.NullLocator()); a.yaxis.set_minor_locator(plt.NullLocator()); a.legend(loc='upper left', ncol=3, columnspacing=1.2)
x = np.array([-.6, 1.6]); b.fill_between(x, .5 - x, 1.5 - x, color=B, alpha=.13, lw=0); b.plot(x, .5 - x, c=K, lw=1.6); b.plot(x, 1.5 - x, c=K, lw=1.6); b.text(-.50, .74, r'$h_1$', fontsize=13, rotation=0); b.text(.13, 1.40, r'$h_2$', fontsize=13)
for p in ((1, 0), (0, 1)): b.plot(*p, zorder=7, **YES)
for p in ((0, 0), (1, 1)): b.plot(*p, zorder=7, **NO)
b.set(xlabel=r'$x_1$', ylabel=r'$x_2$', xlim=(-.6, 1.6), ylim=(-.6, 1.6), aspect='equal'); save(f, 'lamp')

# 6. a teacher who sometimes lies: mistakes that never stop; the averaged weights
f, (a, b) = frame(2, 7.0, side='lr')
for (k, M), c in zip(L['curves'].items(), (K, G, B, O)): a.plot([0, *M, 4000], [0, *range(1, len(M) + 1), len(M)], c=c, lw=1.4); a.text(4060, len(M), '%g%%' % (100 * float(k)), color=c, va='center', fontsize=10)
a.set(xlabel='squares shown', ylabel=r'mistakes $M$', xlim=(0, 4000), ylim=(-15, 850)); Q = np.array(L['noise']); b.plot(100 * Q[:, 0], 100 * Q[:, 4], c=G, marker='o', label='averaged weights', **{**PT, 'ls': '-'}); b.plot(100 * Q[:, 0], 100 * Q[:, 3], c=O, marker='s', label='last weights', **{**PT, 'ls': '-'}); b.set(xlabel='wrong answers of the teacher (%)', ylabel='right answers on new squares (%)', xlim=(-.4, 10.4), ylim=(87, 102.6), yticks=[88, 92, 96, 100]); b.legend(loc='lower left'); save(f, 'noise')

# 7. what the neuron of one letter learned
q = J('letters6'); AB, V, k = q['AB'], np.array(q['V']), q['K']; n = len(AB); t = V[AB.index('ة')][:-1].reshape(k, n); m = np.abs(t).max(); f, a = plt.subplots(figsize=(6.4, 2.0)); im = a.imshow(t, cmap='RdBu', vmin=-m, vmax=m, aspect='auto'); a.minorticks_off(); a.tick_params(length=0); fp = FontProperties(fname=AR, size=9); a.set_xticks(range(n)); a.set_xticklabels(['␣' if c == ' ' else c for c in AB]); [l.set_fontproperties(fp if l.get_text() != '␣' else FontProperties(family='DejaVu Sans', size=8)) for l in a.get_xticklabels()]; a.set_yticks(range(k)); a.set_yticklabels(range(1, k + 1)); a.set_ylabel('places before'); h = f.colorbar(im, ax=a, pad=.015, fraction=.03); h.ax.minorticks_off(); h.set_label('weight'); save(f, 'letters')
