"""figs.py: all figures of the notes of Lecture 25, drawn from the files written by the programs in sim/ (lead, cooper, grain, core, dots, peak, chain, problems, wire, josephson).
   python figs.py SIMDIR OUTDIR
Symbols are those of the notes: T (temperature), T_c (temperature below which lead is a superconductor), U_1, U_2, U_3 (the three waits between four peaks of current, in volts), dE (difference of two waits that follow each other, as an energy), Delta (energy that joins an empty place and a pair; Delta(T) at the temperature T, Delta_0 at zero),
E_b (binding energy of a pair), w (width of the layer of places that attract), V (attraction between two places), N_0 (places per energy and arrow at the surface of the sea), N_e (number of electrons), N (number of rooms), d (distance of two levels), p (energy of N_e electrons against the mean of its neighbours N_e - 1 and N_e + 1),
F (free energy per place), mu_1, mu_2, mu_j, mu (what an electron gains when it lives in a room), t (bridge between two rooms), E_even, E_odd (lowest energies with an even and with an odd number of electrons), E_1 (energy of one more electron: the difference of the two), G (conductance at the voltage U), U_p (voltage of the peak),
n_j (chance that room j is occupied; delta n_j = change of it by one more electron), W (width of the random mu_j), B (magnetic field), B_c (field at which the condition of the wire is met), x (place along the wire of length L), a^2 and b^2 (density of the left and of the right half), varphi (difference of the phases of two banks), t_w (weak bridge between two chains), r = mu / 2t, delta (lowest energy of the level of an ordinary junction), omega (speed at which varphi turns), P (chance that the level jumps to its partner)."""
import os, sys, json, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, matplotlib.ticker; from matplotlib.colors import LinearSegmentedColormap
SIM, OUT = sys.argv[1], sys.argv[2]; B, O, G, K, P, S, Y = '#0b5fa5', '#c4470f', '#17845a', '#222222', '#7a4fa3', '#8a9299', '#a8761a'; J = lambda n: json.load(open(f'{SIM}/{n}.json')); PI = np.pi
MEAS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'sim', 'measured.json')))['lead']
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'legend.frameon': False, 'legend.fontsize': 9.5, 'lines.linewidth': 1.5, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
PT = dict(ls='', mfc='white', mew=1.2, ms=5); DOT = (0, (1, 2)); DASH = (0, (4, 3)); PAD = dict(fc='white', ec='none', pad=1.2, alpha=.85); TWO = LinearSegmentedColormap.from_list('two', ['#0b5fa5', '#9cc3e2', '#ffffff', '#f0c987', '#b06a00'])


def frame(n, height, w=4.6, gap=.30, **k):
    f, a = plt.subplots(n, 1, figsize=(w, height), squeeze=False, **k); f.subplots_adjust(hspace=gap); return f, a[:, 0]


def mark(a, low=(), right=(), c=K):
    for i, x in enumerate(a): x.text(.982 if i in right else .018, .045 if i in low else .955, f'({"abcde"[i]})', transform=x.transAxes, va='bottom' if i in low else 'top', ha='right' if i in right else 'left', fontsize=11.5, zorder=9, color=c, bbox=PAD)


def save(f, name): f.savefig(f'{OUT}/{name}.pdf', dpi=400); f.savefig(f'{OUT}/{name}.png', dpi=200); plt.close(f)


def ten(x, axis='y'): getattr(x, axis + 'axis').set_minor_formatter(matplotlib.ticker.NullFormatter())


# ---- 1: the lead crystal of Paris: the three waits; the difference of two waits and the free energy from the theory
L = J('lead'); f, a = frame(2, 6.6, gap=.12); x = a[0]; T = MEAS['T']
for k, c, m, n, h in (('odd1', B, 'o', '$U_1$', .4866), ('even', O, 's', '$U_2$', .5445), ('odd2', G, '^', '$U_3$', .4975)): x.plot(T, MEAS[k], c=c, lw=.8, zorder=1); x.plot(T, MEAS[k], c=c, marker=m, **PT); x.text(3.35 if k != 'even' else 3.3, h + (.0065 if k == 'odd2' else .0075 if k == 'even' else -.008), n, color=c, ha='center', va='center')
x.axvline(MEAS['Tc'], c=K, lw=.8, ls=DOT); x.set(xlim=(0, 9.5), ylim=(.47, .56), ylabel='voltage step (V)'); x.set_xticklabels([]); x.text(7.35, .475, '$T_c$')
x = a[1]; c = np.array(L['curve']); x.fill_between(c[:, 0], c[:, 1], c[:, 2], color=O, alpha=.22, lw=0); x.plot(c[:, 0], c[:, 1], c=O, lw=1); x.plot(c[:, 0], c[:, 2], c=O, lw=1); x.plot(c[:, 0], c[:, 3], c=S, ls=DASH, lw=1.2); x.plot(L['T'], L['dE'], c=K, marker='o', **PT); x.axhline(0, c=K, lw=.6, ls=DOT); x.axvline(MEAS['Tc'], c=K, lw=.8, ls=DOT)
x.set(xlim=(0, 9.5), ylim=(-.6, 5.9), xlabel='$T$ (K)', ylabel=r'$\delta E$ (meV)'); x.text(4.6, 5.0, r'$4\Delta(T)$', color=S); x.text(1.35, 2.35, 'theory', color=O); x.annotate('', xy=(2.55, 3.15), xytext=(2.1, 2.62), arrowprops=dict(arrowstyle='-', color=O, lw=.7)); mark(a, right=(0, 1)); save(f, 'lead')

# ---- 2: Cooper: two electrons above a full sea, and the same two in empty space
C = J('cooper'); r = np.array(C['bind']); f, a = frame(2, 6.2, gap=.30); x = a[0]; g = np.linspace(.09, .55, 200); x.plot(g, 2 / (np.exp(2 / g) - 1), c=B, zorder=1); x.plot(r[:, 0], r[:, 1], c=B, marker='o', **PT); x.set(yscale='log', xlim=(.08, .55), ylim=(1e-10, 1), xlabel='$N_0V$', ylabel='$E_b/w$'); x.yaxis.set_major_locator(matplotlib.ticker.LogLocator(10, numticks=6)); ten(x); x.text(.33, 1e-6, 'above a Fermi sea', color=B, ha='center')
r = np.array(C['free']); x = a[1]; x.plot(r[:, 0], r[:, 1], c=O, lw=.8, zorder=1); x.plot(r[:, 0], r[:, 1], c=O, marker='s', **PT); x.axvline(1, c=K, lw=.8, ls=DOT); x.set(xlim=(.4, 2.1), ylim=(-.02, .42), xlabel='$N_0V$', ylabel='$E_b/w$'); x.text(.72, .05, 'no pair', ha='center'); x.text(1.33, .24, 'in empty space', color=O, ha='center'); mark(a); save(f, 'cooper')

# ---- 3: the box of pairs: extra energy of every number of electrons
g = J('grain'); f, a = frame(1, 3.5); x = a[0]
for k, c, m, n in (('strong', O, 's', r'$V/d=1$'), ('weak', B, 'o', r'$V/d=0.45$'), ('normal', S, '^', r'$V=0$')): x.plot(g[k]['N'], g[k]['extra'], c=c, lw=.8, zorder=1); x.plot(g[k]['N'], g[k]['extra'], c=c, marker=m, label=n, **PT)
x.axhline(0, c=K, lw=.6, ls=DOT); x.set(xlim=(6.4, 17.6), ylim=(-7.4, 8.6), xlabel='$N_e$', ylabel='$p/d$'); x.set_xticks(range(7, 18, 2)); x.xaxis.set_minor_locator(matplotlib.ticker.MultipleLocator(1)); x.legend(ncol=3, loc='upper center', columnspacing=1.2, handletextpad=.3); save(f, 'grain')

# ---- 4: the bowl of the free energy; the depth against the short formula
R = J('core'); f, a = frame(2, 6.4, gap=.30); x = a[0]; q = np.array(R['curves']['D']); b = R['series']['fb']
for t, F, c, h in zip(R['curves']['T'], R['curves']['F'], (O, K, B), (-.0098, .012, .0365)): x.plot(q, F, c=c); y = q <= .9; x.plot(q[y], np.log(t) * q[y] ** 2 + b / 2 * q[y] ** 4, c=c, ls='', marker='.', ms=4)
x.axhline(0, c=K, lw=.6, ls=DOT); x.set(xlim=(0, 1.2), ylim=(-.06, .16), xlabel=r'$\Delta/k_BT_c$', ylabel=r'$F/N_0(k_BT_c)^2$'); x.text(.33, -.043, '$T=0.9\\,T_c$', color=O, ha='center'); x.text(.98, .028, '$T_c$', color=K); x.text(.50, .068, '$1.1\\,T_c$', color=B, ha='center')
r = np.array(R['depth']); u = np.array(C['curve']); x = a[1]; x.plot(u[:, 0], u[:, 1], c=B); v = np.linspace(.45, 1, 200); x.plot(v, np.sqrt(-np.log(v) / b) / R['size']['D0'], c=O, ls=DASH, lw=1.2); x.plot(r[:, 0], r[:, 1] / R['size']['D0'], c=B, marker='o', **PT); x.set(xlim=(0, 1.05), ylim=(0, 1.45), xlabel='$T/T_c$', ylabel=r'$\Delta(T)/\Delta_0$'); x.text(.30, .86, 'gap equation', color=B, ha='center'); x.text(.80, 1.17, 'Ginzburg\nand Landau', color=O, ha='center', va='center', linespacing=1.0); mark(a, right=(1,)); save(f, 'bowl')

# ---- 5: two rooms: which number of electrons lies lower
D = J('dots')['map']; f, a = frame(3, 9.3, w=3.5, gap=.10, sharex=True); m = np.array(D['mu']); two = {'bridge': (1., .5), 'equal': (1., 1.), 'bank': (.5, 1.)}
for x, (k, (t, d)) in zip(a, two.items()):
    Z = np.array(D[k]).T; s = 1 / 1.; im = x.pcolormesh(m, m, Z, cmap=TWO, vmin=-2.6, vmax=2.6, shading='gouraud', rasterized=True); h = t * t - d * d
    for q in ([np.linspace(-3, -.02, 300), np.linspace(.02, 3, 300)]):
        if h: y = h / q; y[abs(y) > 3] = np.nan; x.plot(q, y, c=K, lw=1.1)
    if not h: x.axhline(0, c=K, lw=1.1); x.axvline(0, c=K, lw=1.1)
    x.set(xlim=(-3, 3), ylim=(-3, 3), ylabel=r'$\mu_2$', aspect='equal'); x.set_xticks([-2, 0, 2]); x.set_yticks([-2, 0, 2]); [x.text(p, q, n, ha='center', va='center', fontsize=10, color='white' if n == 'even' else '#3a2400') for p, q, n in ((2, 2, 'even'), (-2, -2, 'even'), (-2, 2, 'odd'), (2, -2, 'odd'))]; x.text(1.03, .5, {'bridge': r'$t>\Delta$', 'equal': r'$t=\Delta$', 'bank': r'$t<\Delta$'}[k], transform=x.transAxes, rotation=-90, va='center')
a[2].set_xlabel(r'$\mu_1$'); q = f.colorbar(im, ax=list(a), location='top', shrink=.72, pad=.02, aspect=22); q.set_label(r'$E_{\mathrm{even}}-E_{\mathrm{odd}}$', labelpad=5); q.ax.tick_params(which='both', direction='out', top=True, bottom=False); q.ax.minorticks_off(); mark(a, low=(0, 1, 2)); save(f, 'rooms')

# ---- 6: the peak at zero voltage: before, one room moved, both moved; where the two peaks go
Q = J('peak'); f, a = frame(2, 6.6, gap=.30); x = a[0]; V = np.array(Q['V'])
for k, c, n in (('none', K, r'$\mu_1=\mu_2=0$'), ('one', B, r'$\mu_2=40\ \mu\mathrm{eV}$'), ('both', O, r'$\mu_1=\mu_2=40\ \mu\mathrm{eV}$')): x.plot(V, Q['lines'][k]['left'], c=c, label=n)
x.set(xlim=(-100, 100), ylim=(0, .8), xlabel=r'$U$ ($\mu$V)', ylabel=r'$G$ ($e^2/h$)'); x.legend(loc='upper right', handlelength=1.4, borderaxespad=.3)
H = J('dots')['touch']; m = np.array(H['mu']); x = a[1]; x.plot(m, H['formula'], c=O, zorder=1); x.plot(m[::3], np.array(H['both'])[::3], c=O, marker='s', **PT); x.plot(m[::3], np.array(H['one'])[::3], c=B, marker='o', **PT); x.axhline(0, c=B, lw=1, zorder=1); r = np.array(Q['split']) / Q['t']; x.plot(r[:, 0], r[:, 1], c=K, marker='x', ls='', ms=6, mew=1.3); x.set(xlim=(0, 2.08), ylim=(-.12, float(max(H['formula'])) * 1.12), xlabel=r'$\mu/t$', ylabel=r'$U_p/t$'); x.text(.62 * m.max(), .2, r'one dot: $\mu_2=\mu$', color=B, ha='center'); x.text(.42 * m.max(), .62 * max(H['formula']), r'both: $\mu_1=\mu_2=\mu$', color=O, ha='center'); mark(a); save(f, 'peak')

# ---- 7: the chain: what one more electron changes in every room; E_1 against the length; E_1 against mu
h = J('chain'); f, a = frame(3, 9.0, gap=.33); x = a[0]; j = np.arange(1, 13)
for k, c, m, n, y in (('no halves', O, 's', r'$\mu=3t$', 4.2e-1), ('push', G, '^', r'$\mu=0.8t$, neighbours repel', 1.1e-3), ('two halves', B, 'o', r'$\mu=0.8t$', 4e-7)): z = abs(np.array(h[k]['odd']) - np.array(h[k]['even'])); x.plot(j, z, c=c, lw=.8, zorder=1); x.plot(j, z, c=c, marker=m, **PT); x.text(6.5, y, n, color=c, ha='center')
x.set(yscale='log', xlim=(.4, 12.6), ylim=(1e-7, 2), xlabel='$j$', ylabel=r'$|\delta n_j|$'); x.set_xticks(range(2, 13, 2)); x.yaxis.set_major_locator(matplotlib.ticker.LogLocator(10, numticks=5)); ten(x)
r = np.array(h['size']); x = a[1]; x.plot(r[:, 0], r[:, 3], c=B, zorder=1); x.plot(r[:, 0], r[:, 1], c=B, marker='o', **PT); x.set(yscale='log', xlim=(3.5, 12.5), ylim=(1e-5, .2), xlabel='$N$', ylabel='$E_1/t$'); ten(x); x.text(9.3, 2.2e-3, r'$2t\,(1-r^2)\,r^N$', color=B, ha='center')
g = h['gap']; x = a[2]; m = np.array(g['mu']); x.plot(m, g['long'], c=S, zorder=1); x.plot(m, g['many'], c=O, marker='s', **PT); x.axvline(2, c=K, lw=.8, ls=DOT); x.set(xlim=(0, float(m.max()) * 1.05), ylim=(-.08, float(max(g['many'])) * 1.12), xlabel=r'$\mu/t$', ylabel='$E_1/t$'); x.text(1.0, .30, 'Majorana modes', ha='center'); x.text(3.12, .22, 'no Majorana modes', ha='center'); mark(a, right=(1,)); save(f, 'chain')

# ---- 8: random rooms
q = J('problems'); r = np.array(q['p8']['rows']); f, a = frame(1, 3.3); x = a[0]; w = np.linspace(2.5, 4 * np.e, 200); x.plot(w, np.log(w / 4) - 1, c=B, zorder=1); x.plot([4 * np.e, 16], [0, 0], c=B, zorder=1); x.plot(r[:, 0], r[:, 1], c=B, marker='o', **PT); x.axvline(4 * np.e, c=K, lw=.8, ls=DOT); x.set(xlim=(2, 15), ylim=(-1.6, .2), xlabel='$W/t$', ylabel=r'$\langle\ln(E_1/2t)\rangle/N$'); x.text(11.1, -1.45, r'$4\mathrm{e}$'); x.text(6.2, -1.15, r'$\ln(W/4t)-1$', color=B); save(f, 'random')

# ---- 9: the wire with a smooth left end and a sharp right end
M = J('wire'); f, a = plt.subplots(4, 1, figsize=(4.6, 9.4), gridspec_kw=dict(height_ratios=[1.15, 1.15, 1, 1])); f.subplots_adjust(hspace=.38); b, V = np.array(M['map']['B']), np.array(M['map']['V'])
for x, k in zip(a, ('left', 'right')): im = x.pcolormesh(b, V, np.array(M['map'][k]).T, cmap='Blues', vmin=0, vmax=2.2, shading='gouraud', rasterized=True); x.axvline(M['numbers']['Bc'], c=O, lw=1.2, ls=DASH); x.set(xlim=(0, float(b.max())), ylim=(-.3, .3), ylabel='$U$ (mV)'); x.text(.985, .06, {'left': 'left end', 'right': 'right end'}[k], transform=x.transAxes, ha='right', bbox=PAD)
a[0].set_xticklabels([]); a[1].set_xlabel('$B$ (T)'); a[1].text(M['numbers']['Bc'] + .02, .21, '$B_c$', color=O, bbox=PAD); q = f.colorbar(im, ax=list(a[:2]), pad=.02, aspect=28); q.set_label(r'$G$ ($e^2/h$)'); q.ax.tick_params(which='both', direction='out'); q.ax.minorticks_off(); s = np.linspace(0, 1, len(M['halves']['true']['one']))
for x, k, n in ((a[2], 'impostor', '$B<B_c$'), (a[3], 'true', '$B>B_c$')): y = M['halves'][k]; c = max(max(y['one']), max(y['two'])); x.plot(s, np.array(y['one']) / c, c=B, lw=1.1); x.plot(s, np.array(y['two']) / c, c=O, lw=1.1); x.set(xlim=(0, 1), ylim=(0, 1.12), ylabel='density'); x.text(.5, .8, n, ha='center')
a[2].set_xticklabels([]); a[3].set_xlabel('$x/L$'); a[2].text(.045, .55, '$a^2$', color=B, bbox=PAD); a[2].text(.20, .55, '$b^2$', color=O); a[3].text(.09, .45, '$a^2$', color=B); a[3].text(.88, .45, '$b^2$', color=O, ha='right'); mark(a, right=(2, 3)); save(f, 'wire')

# ---- 10: a weak bridge with a phase: two turns for a single electron; an ordinary junction that jumps
q = J('josephson'); T2 = q['two']; f, a = frame(2, 6.2, gap=.34); x, y = a; p = np.array(T2['phi']); u = np.linspace(0, 4 * PI, 400); top = abs(np.array(T2['formula'])).max(); s = np.sign(T2['even'][0])
x.plot(u, s * np.cos(u / 2), c=B, zorder=1); x.plot(u, -s * np.cos(u / 2), c=O, zorder=1); x.plot(p[::4], np.array(T2['even'])[::4] / top, c=B, marker='o', **PT); x.plot(p[::4], np.array(T2['odd'])[::4] / top, c=O, marker='s', **PT)
x.set(xlim=(0, float(4 * PI)), ylim=(-1.45, 1.45), xlabel=r'$\varphi$', ylabel=r'$E/[t_{\mathrm{w}}(1-r^2)/2]$'); x.set_xticks([0, PI, 2 * PI, 3 * PI, 4 * PI]); x.set_xticklabels(['0', r'$\pi$', r'$2\pi$', r'$3\pi$', r'$4\pi$']); x.axhline(0, c=K, lw=.6, ls=DOT); x.text(2 * PI, s * -1.2, 'even', color=B, ha='center', va='center'); x.text(2 * PI, s * 1.2, 'odd', color=O, ha='center', va='center')
w = np.linspace(.02, .9, 300)
for share, c, m, X, Yp in ((.97, G, 'o', .24, .55), (.90, P, 's', .62, .13)): v = [r for r in q['jump'] if r[0] == share]; d = v[0][5]; y.plot(w, np.exp(-2 * PI * d * d / (np.sqrt(1 - d * d) * w)), c=c, zorder=1); y.plot([r[1] for r in v], [r[2] for r in v], c=c, marker=m, **PT); y.text(X, Yp, r'$\delta=%.2f\,\Delta$' % d, color=c)
y.set(xlim=(0, .9), ylim=(0, .8), xlabel=r'$\hbar\omega/\Delta$', ylabel='$P$'); mark(a); save(f, 'joint')
print('10 figures in', OUT)
