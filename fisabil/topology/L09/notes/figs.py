"""figs.py: all figures of the notes of Lecture 9, drawn from the files written by the programs in sim/ (edge, plastic, charge).
   python figs.py SIMDIR OUTDIR
Symbols are those of the notes: a_n, b_n (hands of the first and second atom of cell n), t_1, t_2, t_m (bridges), r = t_1/t_2, E, h, z, w (winding number), n_a, n_b (zero-energy states of the end on first and on second atoms), u_j (shift of atom j), p_j (share of the state at zero on atom j), n_j (electrons on atom j), W (softness of the window), Q (charge in the window), dQ (its spread), dtheta (angle between the two arrows)."""
import sys, json, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
SIM, OUT = sys.argv[1], sys.argv[2]; B, O, G, K, P, R = '#0b5fa5', '#c4470f', '#17845a', '#222222', '#7a4fa3', '#b3123a'; J = lambda n: json.load(open(f'{SIM}/{n}.json')); pi = np.pi
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'legend.frameon': False, 'legend.fontsize': 9.5, 'lines.linewidth': 1.5, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
PT = dict(ls='', mfc='white', mew=1.2, ms=5)


def frame(n, height, w=4.6, side='lll', **k):
    f, a = plt.subplots(n, 1, figsize=(w, height), squeeze=False, **k); a = a[:, 0]
    if n > 1:
        f.subplots_adjust(hspace=.30)
        for i, x in enumerate(a): x.text(.982 if side[i] == 'r' else .018, .045 if side[i] == 'b' else .955, f'({"abcd"[i]})', transform=x.transAxes, va='bottom' if side[i] == 'b' else 'top', ha='right' if side[i] == 'r' else 'left', fontsize=11.5, zorder=9)      # l, r: upper corners; b: lower left
    return f, a


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


e, s, c = J('edge'), J('plastic'), J('charge')
# 1. the state of the end: its share on every atom; the lowest level of chains made by dice
f, (a, b) = frame(2, 6.8, side='rl'); p = np.array(e['end']); x = np.arange(len(p)) // 2 + .5 * (np.arange(len(p)) % 2); r = .5; n = np.arange(8)
a.bar(x[::2], p[::2], .36, color=B, alpha=.45, label='first atoms, computer'); a.plot(n, (1 - r * r) * r**(2 * n), 'o', c=G, label=r'$(1-r^2)\,r^{2n}$', **PT); a.plot(x[1::2], p[1::2], 'x', c=O, ms=5, mew=1.3, label='second atoms, computer'); a.set(xlabel=r'cell, $n$', ylabel='probability', xlim=(-.5, 7.9), ylim=(-.03, .86)); a.legend(loc='upper center', bbox_to_anchor=(.56, .97)); a.xaxis.set_minor_locator(plt.NullLocator())
q = np.array(e['cloud']); b.semilogy(q[:, 0], q[:, 1], 'o', c=B, ms=2, mew=0, alpha=.55, label='chains made by dice'); u = np.linspace(-.62, 0, 9); b.semilogy(u, np.exp(60 * u), c=G, lw=1.3, label=r'$\prod_n(t_1/t_2)$, 60 cells'); b.axvline(0, c='#9aa7ad', lw=.9, ls=':'); b.set(xlabel=r'mean of $\ln(t_1/t_2)$ over the cells', ylabel=r'smallest $|E|$', xlim=(-1.25, 1.25), ylim=(1e-16, 30)); b.yaxis.set_minor_locator(plt.NullLocator()); b.legend(loc='lower right'); save(f, 'end')

# 2. the law: a loop with two turns; residents of the end against the winding number of the ring
f, (a, b) = frame(2, 8.4, side='rl', gridspec_kw=dict(height_ratios=[1.15, 1])); t = (.3, .7, 1.); k = np.linspace(0, 2 * pi, 600); h = sum(v * np.exp(1j * m * k) for m, v in enumerate(t)); a.plot(h.real, h.imag, c=O, label=r'$h(\mathrm{e}^{\mathrm{i}k})$'); a.plot(np.cos(k), np.sin(k), c=K, lw=.9, ls='--', label=r'$|z|=1$'); z = np.roots(t[::-1]); a.plot(z.real, z.imag, 'o', c=B, label=r'$h(z)=0$', **PT); a.plot(0, 0, '+', c=K, ms=8, mew=1.3)
for i in (40, 220, 330, 560): a.annotate('', (h.real[i + 4], h.imag[i + 4]), (h.real[i], h.imag[i]), arrowprops=dict(arrowstyle='-|>', color=O, lw=0, mutation_scale=13))
a.set(xlabel='real part', ylabel='imaginary part', aspect='equal', xlim=(-1.45, 2.3), ylim=(-1.95, 1.95), xticks=[-1, 0, 1, 2], yticks=[-1, 0, 1]); a.legend(loc='lower right', handlelength=1.6)
q = np.array(e['count']); g = np.random.default_rng(3); b.plot([-3, 3.6], [-3, 3.6], c=G, lw=1.2, label=r'$n_a-n_b=w$'); b.plot(q[:, 0] + g.uniform(-.2, .2, len(q)), q[:, 1] + g.uniform(-.2, .2, len(q)), 'o', c=B, ms=2.6, mew=0, alpha=.6, label=f'{len(q)} chains made by dice'); b.set(xlabel=r'$w$, from the ring', ylabel=r'$n_a-n_b$, from the end', xlim=(-2.7, 3.6), ylim=(-2.7, 3.6), xticks=range(-2, 4), yticks=range(-2, 4)); b.xaxis.set_minor_locator(plt.NullLocator()); b.yaxis.set_minor_locator(plt.NullLocator()); b.legend(loc='lower right'); save(f, 'count')

# 3. the soliton: the ring that makes two of them; the state between the two patterns
f, (a, b) = frame(2, 6.6, side='rr'); y = np.array(s['s']); y = .5 * (y + np.roll(y, -1)); u0 = abs(np.array(s['film'][0]['s'])).mean(); a.axhline(0, c='#9aa7ad', lw=.8, ls=':'); a.plot(np.arange(len(y)), 0 * y + np.sign(y[0]) * u0, c=O, ls='--', lw=1.2, label='atoms held still'); a.plot(np.arange(len(y)), y, c=B, label='atoms free to move'); a.set(xlabel=r'atom, $j$', ylabel=r'$(-1)^j(u_j-u_{j+1})/2$ (Å)', xlim=(0, len(y) - 1), ylim=(-.055, .055)); a.legend(loc='lower left')
w = e['wall']; x = np.arange(-40, 41); p, g = np.array(w['p']), np.array(w['f']); o = p > 1e-9; o[1::1] = o[1::1]; k = (x % 2) == (0 if p[40] > p[41] else 1); b.bar(x[k], p[k], 1.1, color=B, alpha=.45, label='computer'); b.plot(x[k], g[k], 'o', c=G, label=r'$\cosh^{-2\delta_0\ell/t}(x/\ell)$', **{**PT, 'ms': 3.4}); b.set(xlabel=r'atom, counted from the soliton', ylabel=r'$p_j$', xlim=(-31, 31), ylim=(0, .125)); b.legend(loc='upper left'); save(f, 'wall')

# 4. half an electron: atom by atom; in a window; with the guard sent away
f, (a, b, d) = frame(3, 9.8, side='rrb'); q = np.array(e['charge']['empty']); a.axhline(0, c='#9aa7ad', lw=.8, ls=':'); a.bar(x[k], q[k], 1.1, color=B, alpha=.45, label='computer'); a.plot(x[k], -.5 * g[k], 'o', c=G, label=r'$-\frac{1}{2}\,p_j$', **{**PT, 'ms': 3.4}); a.set(xlabel=r'atom, counted from the soliton', ylabel=r'$n_j-\frac{1}{2}$', xlim=(-31, 31), ylim=(-.066, .012)); a.legend(loc='lower left')
q = np.array(c['window']); m = np.geomspace(.7, 120, 50); b.semilogx(q[:, 0], q[:, 1], 'o', c=B, label=r'$Q$', **PT); b.semilogx(q[:, 0], q[:, 2], 's', c=O, label=r'$\Delta Q$', **PT); b.semilogx(m, q[-1, 2] * np.sqrt(q[-1, 0] / m), c=O, lw=1.1, ls='--', label=r'$\propto W^{-1/2}$'); b.axhline(-.5, c=G, lw=1.2, label=r'$-\frac{1}{2}$'); b.axhline(0, c='#9aa7ad', lw=.8, ls=':'); b.set(xlabel=r'softness of the window, $W$ (atoms)', ylabel='electrons', xlim=(.7, 120), ylim=(-.62, .62)); b.legend(loc='center', bbox_to_anchor=(.5, .31), ncol=2, columnspacing=2.2)
q = np.array(c['guard']); d.plot([0, .5], [0, -.5], c=G, label=r'$Q=-\Delta\theta/2\pi$'); d.plot(-q[:, 2], q[:, 1], 'o', c=B, label='computer', **PT); d.set(xlabel=r'$\Delta\theta/2\pi$', ylabel=r'$Q$ (electrons)', xlim=(0, .54), ylim=(-.54, 0)); d.legend(loc='upper right'); save(f, 'half')
