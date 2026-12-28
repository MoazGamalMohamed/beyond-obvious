"""figs.py: all figures of the notes of Lecture 8, drawn from the files written by the programs in sim/ (pairs, number, walker, ends) and from sim/points.json (measured points of Xie et al. 2019, CC BY, read off their Figure 3).
   python figs.py SIMDIR OUTDIR
Symbols are those of the notes: u (shift of an atom), delta (change of the bridge), t, G (gain of the electrons per atom), t_1, t_2, k, h, E, w, Delta, tau, C (counter), t_1', t_2' (second pair of bridges), W (width of the dice), j (number of the atom)."""
import sys, json, os, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
SIM, OUT = sys.argv[1], sys.argv[2]; B, O, G, K, P, R = '#0b5fa5', '#c4470f', '#17845a', '#222222', '#7a4fa3', '#b3123a'; J = lambda n: json.load(open(f'{SIM}/{n}.json')); pi = np.pi
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'legend.frameon': False, 'legend.fontsize': 9.5, 'lines.linewidth': 1.5, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
PT = dict(ls='', mfc='white', mew=1.2, ms=5); HERE = os.path.dirname(os.path.abspath(__file__))


def frame(n, height, w=4.6, side='lll', **k):
    f, a = plt.subplots(n, 1, figsize=(w, height), squeeze=False, **k); a = a[:, 0]
    if n > 1:
        f.subplots_adjust(hspace=.30)
        for i, x in enumerate(a): x.text(.018 if side[i] == 'l' else .982, .955, f'({"abcd"[i]})', transform=x.transAxes, va='top', ha='left' if side[i] == 'l' else 'right', fontsize=11.5, zorder=9)
    return f, a


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


ticks = lambda a: a.set(xlim=(-pi, pi), xticks=[-pi, 0, pi], xticklabels=[r'$-\pi$', '0', r'$\pi$'])
# 1. the two valleys; the logarithm that beats every spring
q = J('pairs'); f, (a, b) = frame(2, 7.0, side='rr'); v = q['valleys']; u, y, z = (np.array(v[k]) for k in ('u', 'formula', 'ring')); e0 = y[len(y) // 2]; a.plot(u, 1e3 * (y - e0), c=G, lw=1.3, label=r'formula with $\mathrm{E}(\mu)$'); a.plot(u, 1e3 * (z - e0), 'o', c=B, label='ring of 400 atoms', **PT)
a.axhline(0, c='#9aa7ad', lw=.8, ls=':'); a.set(xlabel=r'$u$ (Å)', ylabel=r'energy per atom (meV)', xlim=(-.08, .08), ylim=(-17, 31), xticks=[-.08, -.04, 0, .04, .08]); a.legend(loc='upper center')
v = q['log']; b.semilogx(v['d'], v['gain'], c=G, lw=1.3, label=r'formula with $\mathrm{E}(\mu)$'); b.semilogx(v['pd'], v['points'], 'o', c=B, label='sum over the states', **PT); b.semilogx(v['d'], v['low'], c=O, ls='--', label='lower bound'); b.set(xlabel=r'$\delta/t$', ylabel=r'$G\,t/\delta^2$', xlim=(1e-6, 1), ylim=(0, 10.5)); b.legend(loc='upper right', bbox_to_anchor=(.94, 1.0)); save(f, 'pairs')

# 2. the twins: one set of energies, two circles
q = J('number')['twins']; f, (a, b) = frame(2, 9.0, side='rr', gridspec_kw=dict(height_ratios=[1, 1.5])); s = lambda x: (np.array(x) + pi) % (2 * pi) - pi; x = np.linspace(-pi, pi, 400); y = abs(1 + .5 * np.exp(1j * x)); k = s(q['k']); o = np.argsort(k)
for g in (1, -1): a.plot(x, g * y, c=G, lw=1.3, label=r'$\pm|h|$' if g > 0 else None)
A, C = np.array(q['first'])[o], np.array(q['second'])[o]; a.plot(np.tile(k[o][::2], 2), A[::2].T.ravel(), 'o', c=B, label=r'$t_1=1,\ t_2=\frac{1}{2}$', **PT); a.plot(np.tile(k[o][1::2], 2), C[1::2].T.ravel(), 's', c=O, label=r'$t_1=\frac{1}{2},\ t_2=1$', **PT); ticks(a); a.set(xlabel=r'$k$', ylabel=r'$E$', ylim=(-1.8, 1.8), yticks=[-1, 0, 1]); a.xaxis.set_minor_locator(plt.NullLocator()); a.legend(loc='center', ncol=1, handletextpad=.4)
p = np.linspace(0, 2 * pi, 400)
for t1, t2, c, m in ((1, .5, B, 'o'), (.5, 1, O, 's')): b.plot(t1 + t2 * np.cos(p), t2 * np.sin(p), c=c, label=rf'$t_1={"1" if t1 == 1 else "%s" % chr(92) + "frac{1}{2}"},\ t_2={"1" if t2 == 1 else "%s" % chr(92) + "frac{1}{2}"}$'); j = .22 * 2 * pi; b.annotate('', xy=(t1 + t2 * np.cos(j + .12), t2 * np.sin(j + .12)), xytext=(t1 + t2 * np.cos(j - .12), t2 * np.sin(j - .12)), arrowprops=dict(arrowstyle='-|>', color=c, lw=1.4, mutation_scale=15))
b.plot(0, 0, 'o', c=K, ms=7); b.text(-.07, -.10, r'$h=0$', ha='right', va='top'); b.set(xlabel=r'$\mathrm{Re}\,h$', ylabel=r'$\mathrm{Im}\,h$', xlim=(-.85, 1.85), ylim=(-1.75, 1.3), aspect='equal', xticks=[0, 1], yticks=[-1, 0, 1]); b.legend(loc='lower center', ncol=2, columnspacing=1.6); save(f, 'twins')

# 3. ways from the first twin to the second: on the paper and above it
q = J('number')['guard']; f, (a, b) = frame(2, 6.6); x = np.linspace(0, 1, len(q['show'][0]['paper']))
for i, w in enumerate(q['show']):
    a.plot(x, w['paper'], c=B, lw=.9, alpha=.75); b.plot(x, w['lifted'], c=G, lw=.9, alpha=.75); a.plot(w['at'], 0, 'o', c=R, ms=5, clip_on=False, zorder=8, label=r'$w$ changes from 0' if i == 0 else None)
for z, yl in ((a, r'$\Delta$ with $m=0$'), (b, r'$\Delta$ with $m=\sin\pi s$')): z.set(xlabel=r'fraction of the path, $s$', ylabel=yl, xlim=(0, 1), ylim=(0, 6.8), yticks=[0, 2, 4, 6])
a.legend(loc='upper right', handletextpad=.2); save(f, 'ways')

# 4. rows by dice: the number from the states against the rule of the products
q = np.array(J('number')['winding']); f, (a,) = frame(1, 3.5); r = np.random.default_rng(2); a.plot([-2, 0, 0, 2], [0, 0, 1, 1], c=G, lw=1.4, label='rule of the products'); g = q[:, 1] > 0
for m, c, mk in ((~g, B, 'o'), (g, O, 's')): a.plot(q[m, 1], q[m, 2] + r.uniform(-.07, .07, m.sum()), mk, c=c, **{**PT, 'ms': 2.6, 'mew': .7}, label=None)
m = 1.04 * abs(q[:, 1]).max(); a.set(xlabel=r'$\frac{1}{N}\,\ln\,\prod_j\,|\,t_{2,j}\,/\,t_{1,j}\,|$', ylabel=r'$w$ from the states', xlim=(-m, m), ylim=(-.3, 1.3), yticks=[0, 1]); a.yaxis.set_minor_locator(plt.NullLocator()); a.legend(loc='center left'); save(f, 'dice')

# 5. rows with ends; the ring with an odd number of atoms
q = J('ends'); f, (a, b, c) = frame(3, 9.8, side='rrr'); z = q['open']; E = np.array(z['energies']); r = np.array(z['ratio']); n = E.shape[1]
a.plot(r, E[:, :n // 2 - 1], c=B, lw=.45); a.plot(r, E[:, n // 2 + 1:], c=B, lw=.45); a.plot(r, E[:, n // 2 - 1:n // 2 + 1], c=R, lw=1.7); a.plot(r, abs(1 - r), c=G, lw=1.3, ls='--', label=r'$\pm|t_1-t_2|$'); a.plot(r, -abs(1 - r), c=G, lw=1.3, ls='--'); a.set(xlabel=r'$t_1/t_2$', ylabel=r'$E/t_2$', xlim=(0, 2), ylim=(-3.4, 3.9), xticks=[0, .5, 1, 1.5, 2]); a.legend(loc='upper left')
z = q['odd']; n = len(z['shift']); x = np.arange(n) - n // 2; b.axhline(0, c='#9aa7ad', lw=.8, ls=':'); b.plot(x, z['shift'], 'o-', c=B, lw=.9, mfc='white', mew=1.1, ms=4); b.set(xlabel=r'atom, $j$', ylabel=r'$(-1)^j(u_{j+1}-u_j)/2$ (Å)', xlim=(-31, 31), ylim=(-.058, .058)); c.bar(x, z['place'], .8, color=O, alpha=.9); c.set(xlabel=r'atom, $j$', ylabel='weight of the edge electron', xlim=(-31, 31), ylim=(0, 1.18 * max(z['place']))); save(f, 'ends')

# 6. the counter of the walker: against time; against the ratio of the bridges; the measured points
q = J('walker'); f, (a, b, c) = frame(3, 10.2, side='rll'); T = np.array(q['clean']['time']); kk = 2 * pi * np.arange(4000) / 4000
for (t1, t2), col, m, lab in (((.5, 1), O, 's', r'$t_1=0.5,\ t_2=1$'), ((.8, 1), P, '^', r'$t_1=0.8,\ t_2=1$'), ((1, .5), B, 'o', r'$t_1=1,\ t_2=0.5$')):
    h = t1 + t2 * np.exp(1j * kk); d = np.imag(1j * t2 * np.exp(1j * kk) / h); th = np.array([(d * (1 - np.cos(2 * abs(h) * t))).mean() for t in np.linspace(0, 30, 601)]); a.plot(np.linspace(0, 30, 601), th, c=col, lw=1.1); y = np.array(q['clean']['%g %g' % (t1, t2)]); g = T <= 30; a.plot(T[g][::5], y[g][::5], m, c=col, label=lab, **{**PT, 'ms': 4.4})
a.set(xlabel=r'$\tau$', ylabel=r'$C(\tau)$', xlim=(0, 30), ylim=(-.75, 2.65), yticks=[0, 1, 2]); a.legend(loc='upper center', ncol=1)
z = np.array(q['mean']); b.plot([0, 1, 1, 2.3], [0, 0, 1, 1], c=G, lw=1.4, label=r'$w$'); b.plot(z[:, 0], z[:, 1], 'o', c=B, label=r'mean of $C$, 520 hoppings', **PT); b.set(xlabel=r'$t_2/t_1$', ylabel=r'mean of $C(\tau)$', xlim=(0, 2.3), ylim=(-.2, 1.3), yticks=[0, .5, 1]); b.legend(loc='center right')
z = q['article']; s, l, p = np.array(z['short']), np.array(z['long']), np.array(json.load(open(HERE + '/../sim/points.json'))); c.plot([0, 1, 1, 2], [0, 0, 1, 1], c=G, lw=1.4, label=r'$w$'); c.plot(s[:, 0], s[:, 1], c=O, label='24 hoppings, 1 ms'); c.plot(l[:, 0], l[:, 1], 's', c=B, label='520 hoppings, 18 ms', **PT); c.errorbar(p[:, 0], p[:, 1], p[:, 2], fmt='o', c=K, ms=5, capsize=2.5, lw=1.1, label='Xie et al. 2019'); c.set(xlabel=r'$t_2^{}\,t_2^{\,\prime}\,/\,t_1^{}\,t_1^{\,\prime}$', ylabel=r'mean of $C(\tau)$', xlim=(0, 2), ylim=(-.2, 1.3), yticks=[0, .5, 1]); c.legend(loc='lower right'); save(f, 'walker')

# 7. disorder that makes the number
q = J('walker')['dice']; f, (a, b) = frame(2, 6.6, side='rr'); z = np.array(q['points']); l = np.array(q['line']); x0, x1 = q['cross']
for y in (a, b): y.axvspan(x0, x1, color=P, alpha=.13, lw=0)
a.errorbar(z[:, 0], z[:, 1], z[:, 2], fmt='o', c=B, mfc='white', mew=1.2, ms=5, capsize=2.5, lw=1.1); a.set(xlabel=r'$W$', ylabel=r'mean of $C(\tau)$', xlim=(-.3, 8.3), xticks=[0, 2, 4, 6, 8], ylim=(-.12, 1.15), yticks=[0, .5, 1]); b.plot(l[:, 0], l[:, 1], c=G); b.axhline(0, c='#9aa7ad', lw=.8, ls=':'); b.set(xlabel=r'$W$', ylabel=r'mean of $\ln|t_1|$', xlim=(-.3, 8.3), xticks=[0, 2, 4, 6, 8], ylim=(-.42, .62)); save(f, 'disorder')
print('figures:', ', '.join(('pairs', 'twins', 'ways', 'dice', 'ends', 'walker', 'disorder')))
