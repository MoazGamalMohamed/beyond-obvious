"""figs.py: the data figures of the notes of Lecture 5, drawn from the files that sim/pair.py, sim/tables.py, sim/grow.py and sim/geneva.py write.
   python figs.py pair.json tables.json grow.json geneva.json OUTDIR
Symbols are those of the notes: x1, x2, phi1, phi2, C, r, n, t1, t2."""
import base64, json, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
P, T, W, E, OUT = *(json.load(open(f)) for f in sys.argv[1:5]), sys.argv[5]; B, O, G, V, K = '#0b5fa5', '#c4470f', '#17845a', '#6b3fa0', '#222222'
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True,
                     'ytick.right': True, 'xtick.minor.visible': True, 'ytick.minor.visible': True, 'xtick.major.size': 5, 'ytick.major.size': 5, 'xtick.minor.size': 2.5, 'ytick.minor.size': 2.5, 'legend.frameon': False, 'legend.fontsize': 9.5,
                     'legend.handlelength': 1.8, 'lines.linewidth': 1.5, 'lines.markersize': 4.6, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
DEG = lambda s: s + r'$^\circ$'


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


def letter(x, t, c=K, X=.018, Y=.955): x.text(X, Y, f'({t})', transform=x.transAxes, va='top', ha='left', fontsize=11.5, color=c)


# 1. the wave of two particles in the plane of their two places, and the law of the interference of the pair
D, n, h = P['film']['frames'], P['film']['n'], P['film']['half']; pic = lambda k, i: np.frombuffer(base64.b64decode(D[k][i]), np.uint8).reshape(n, n).T / 255.
f = plt.figure(figsize=(5.6, 5.5)); gs = f.add_gridspec(2, 3, height_ratios=(1, 1.45), hspace=.34, wspace=.09)
for j, (k, i, ttl) in enumerate(((0, 0, 'start'), (0, -1, r'$\varphi_1+\varphi_2=0$'), (1, -1, r'$\varphi_1+\varphi_2=180^\circ$'))):
    a = f.add_subplot(gs[0, j]); a.imshow(pic(k, i), origin='lower', extent=(-h, h, -h, h), cmap='GnBu', vmin=0, vmax=1, interpolation='bilinear'); a.axhline(0, c=K, lw=.8); a.axvline(0, c=K, lw=.8); a.set(xlabel='$x_1$', xticks=(-15, 0, 15), yticks=(-15, 0, 15)); a.set_title(f'({"abc"[j]}) {ttl}', fontsize=10.5, pad=4)
    if j: a.set_yticklabels([])
    else: a.set_ylabel('$x_2$', labelpad=-4)
    for (u, v, s) in (((.60, .40, '00'), (.60, .60, '01'), (.40, .40, '10'), (.40, .60, '11')) if j else ()): a.text(u, v, s, transform=a.transAxes, fontsize=10, color=O, ha='center', va='center')     # the result in every corner, written beside the centre, where the density is zero
a = f.add_subplot(gs[1, :]); R = P['runs']; x = np.degrees([r['phi1'] + r['phi2'] for r in R]); q = np.linspace(-10, 490, 400)
a.plot(q, (1 + np.cos(np.radians(q))) / 2, '-', c=K, lw=1.2, label=r'$\frac{1}{2}\,[1+\cos(\varphi_1+\varphi_2)]$'); a.plot(x, [r['same'] for r in R], 'o', c=B, mfc='none', mew=1.2, ms=6, label=r'$P(00)+P(11)$'); a.plot(x, [r['one'] for r in R], '^', c=G, mfc='none', mew=1.1, ms=4.6, label=r'$P(0)$, first particle'); a.plot(x, [r['two'] for r in R], 'x', c=O, mew=1.1, ms=4, label=r'$P(0)$, second particle')
a.set(xlim=(-10, 490), ylim=(-.05, 1.52), xticks=(0, 90, 180, 270, 360, 450), xticklabels=[DEG(str(v)) for v in (0, 90, 180, 270, 360, 450)], yticks=(0, .5, 1), xlabel=r'$\varphi_1+\varphi_2$', ylabel='probability'); a.legend(loc='upper right', ncol=2, columnspacing=1.2, handletextpad=.5); letter(a, 'd', X=.012); save(f, 'pair')

# 2. random states: the length of the Bloch vector of one qubit and the concurrence, and how often each concurrence comes
f, (a, c) = plt.subplots(2, 1, figsize=(4.4, 6.3), height_ratios=(1.45, 1)); f.subplots_adjust(hspace=.30); u = np.linspace(0, np.pi / 2, 200)
a.plot(np.sin(u), np.cos(u), '-', c=K, lw=1.1, label='$r^2+C^2=1$', zorder=3); a.plot(T['C'], T['r'], 'o', c=B, ms=3, mec='none', alpha=.45, label='2000 random states'); a.set(xlim=(0, 1.05), ylim=(0, 1.05), aspect='equal', xticks=(0, .5, 1), yticks=(0, .5, 1), xlabel='$C$', ylabel='$r$'); a.legend(loc='lower left'); letter(a, 'a', X=.90)
m = len(T['hist']); e = np.linspace(0, 1, m + 1); q = np.linspace(0, 1, 300); c.stairs(T['hist'], e, fill=True, color='#a9c6e2', label=r'$10^6$ random states'); c.plot(q, 3 * q * np.sqrt(1 - q * q), '-', c=K, lw=1.2, label=r'$3C\sqrt{1-C^2}$'); c.set(xlim=(0, 1), ylim=(0, 1.75), xticks=(0, .5, 1), yticks=(0, .5, 1, 1.5), xlabel='$C$', ylabel='density'); c.legend(loc='upper left', bbox_to_anchor=(.0, .88)); letter(c, 'b'); save(f, 'tables')

# 3. the cost of a simulation
L = W['rows']; N = np.array([r['n'] for r in L]); f, (a, c) = plt.subplots(2, 1, figsize=(4.6, 5.0), sharex=True); f.subplots_adjust(hspace=.08)
a.semilogy(N, 16. * 2. ** N, '-', c=K, lw=1.1, label=r'$16\times2^n$'); a.semilogy(N, [r['bytes'] for r in L], 's', c=B, ms=5, label='memory'); a.set(ylabel='bytes', ylim=(5e3, 2e10)); a.legend(loc='lower right'); letter(a, 'a')
t = np.array([r['time'] for r in L]); big = N >= 22; k = np.exp(np.mean(np.log(t[big] / 2. ** N[big]))); c.semilogy(N, k * 2. ** N, '-', c=K, lw=1.1, label=r'$\propto 2^n$'); c.semilogy(N, t, 'o', c=O, ms=5, label='one gate'); c.set(xlabel='$n$', ylabel='time (s)', xlim=(9.3, 27.7), ylim=(2e-7 if (k * 2. ** N).min() < 1e-6 else 1e-6, 4)); c.legend(loc='lower right'); letter(c, 'b')
for q in (a, c): q.yaxis.set_minor_locator(matplotlib.ticker.NullLocator())
save(f, 'grow')

# 4. the Geneva experiment pair by pair, with the numbers of the paper
f, (a, c) = plt.subplots(2, 1, figsize=(4.6, 5.8), height_ratios=(1, 1.25)); f.subplots_adjust(hspace=.36); e = np.linspace(*E['edges'], len(E['hist']) + 1); H = np.array(E['hist']); w = H * 0 + 0.; mid = abs((e[1:] + e[:-1]) / 2) < .275
a.stairs(H / 1e3, e, fill=True, color='#c9d3dc'); a.stairs(np.where(mid, H, 0) / 1e3, e, fill=True, color='#8cc5ad'); a.set(xlim=E['edges'], ylim=(0, H.max() / 1e3 * 1.22), xlabel='$t_1-t_2$ (ns)', ylabel=r'pairs ($10^3$)')
for z, s in ((-1.2, '01'), (0, '00 or 11'), (1.2, '10')): a.text(z, H[abs((e[1:] + e[:-1]) / 2 - z) < .3].max() / 1e3 * 1.05, s, ha='center', fontsize=10, color=O)
letter(a, 'a'); R = E['rows']; x = np.array([r['phi'] for r in R]); y = np.array([r['same'] for r in R]); q = np.linspace(0, 720, 500); M = np.mean(y[:-1])
c.axhspan(0, 2 * E['acc'], color='#e6b8a6', lw=0, label='accidental pairs'); c.plot(q, M * (1 + E['V'] * np.cos(np.radians(q))), '-', c=K, lw=1.1, label=f"$V={E['V']:.2f}$"); c.errorbar(x, y, yerr=np.sqrt(y), fmt='o', c=B, ms=3.6, lw=.9, label='equal results'); c.set(xlim=(0, 720), ylim=(0, 1420), xticks=(0, 180, 360, 540, 720), xticklabels=[DEG(str(v)) for v in (0, 180, 360, 540, 720)], xlabel=r'$\varphi_1+\varphi_2$', ylabel='pairs in 30 s'); c.legend(loc='upper right', ncol=3, columnspacing=1.0, handletextpad=.5); letter(c, 'b'); save(f, 'geneva')
print('pair: largest distance from the law %.1e' % P['worst'], '| tables: mean C %.4f, law %.4f' % (T['mean'], 3 * np.pi / 16), '| grow: factor of the time %.2f' % W['factor'], '| geneva: V = %.3f' % E['V'])
