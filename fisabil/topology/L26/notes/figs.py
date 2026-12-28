"""figs.py: all figures of the notes of Lecture 26, drawn from the files written by the programs in sim/ (dance, count, vortex, ladder, gates, group) and from sim/measured.json.
   python figs.py SIMDIR OUTDIR
Symbols are those of the notes: alpha (direction of the arrow between the two dancers, or of the momentum), n (number of half turns), s (0 to 1: one dance bent into another), d_min (smallest distance of the two dancers during a dance), mu (height of the sea above the bottom), t (bridge between two rooms), C (number of the lower level), E_min (smallest excitation energy in the zone),
E_j (levels), hbar omega_0 (step of the ladder), j (number of a level), Delta (strength of the bank), k_F (length of the wave vector at the surface of the sea), kappa = Delta / (hbar v_F), r (distance from the heart), u (amplitude of the electron), E_1 (lowest level), d (distance of two vortices), xi (length over which E_1 falls by e),
X, Y, Z (components of the arrow made of four halves), tau (duration of an exchange), W (height of the wall round the open rooms), q (number of eighth turns), N_q (number of different turns
with at most q eighth turns), theta_q (farthest angle between one of 20000 random turns and the nearest of these), E_1 (energy of the common state of two halves during the exchange),
volume bound (the smallest angle for which N_q equal caps could cover the space of all turns)."""
import os, sys, json, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, matplotlib.ticker; from matplotlib.colors import LinearSegmentedColormap
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'sim')); import dance
SIM, OUT = sys.argv[1], sys.argv[2]; B, O, G, K, P, S, Y = '#0b5fa5', '#c4470f', '#17845a', '#222222', '#7a4fa3', '#8a9299', '#a8761a'; J = lambda n: json.load(open(f'{SIM}/{n}.json')); PI = np.pi
KONG = json.load(open(os.path.join(HERE, '..', 'sim', 'measured.json')))['kong']
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'legend.frameon': False, 'legend.fontsize': 9.5, 'lines.linewidth': 1.5, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
PT = dict(ls='', mfc='white', mew=1.2, ms=5); DOT = (0, (1, 2)); DASH = (0, (4, 3)); PAD = dict(fc='white', ec='none', pad=1.2, alpha=.85)


def frame(n, height, w=4.6, gap=.30, **k): f, a = plt.subplots(n, 1, figsize=(w, height), squeeze=False, **k); f.subplots_adjust(hspace=gap); return f, a[:, 0]


def mark(a, low=(), right=(), c=K):
    for i, x in enumerate(a): x.text(.982 if i in right else .018, .045 if i in low else .955, f'({"abcde"[i]})', transform=x.transAxes, va='bottom' if i in low else 'top', ha='right' if i in right else 'left', fontsize=11.5, zorder=9, color=c, bbox=PAD)


def save(f, name): f.savefig(f'{OUT}/{name}.pdf', dpi=400); f.savefig(f'{OUT}/{name}.png', dpi=200); plt.close(f)


def plain(x, axis='y'): getattr(x, axis + 'axis').set_minor_formatter(matplotlib.ticker.NullFormatter())


# ---- 1: three random dances; one dance bent slowly into its mirror image, in the plane and in space
D = J('dance'); rng = np.random.default_rng(2); t = dance.t; got = {}
while len(got) < 3:
    z = np.exp(1j * PI * t); c = (rng.normal(size=5) + 1j * rng.normal(size=5)) * .8 / np.arange(1, 6); z = z + sum(c[k] * np.sin((k + 1) * PI * t) for k in range(5)); m = round(dance.turns(z))
    if m in (-1, 1, 3) and m not in got and abs(z).min() > .12: got[m] = np.concatenate([[0], np.angle(z[1:] / z[:-1]).cumsum()]) / PI
f, a = frame(3, 8.6, gap=.34); x = a[0]
for m, c in ((-1, O), (1, G), (3, B)): x.plot(t, got[m], c=c); x.text(.985, m + .13, f'$n={m}$', color=c, ha='right', va='bottom')
for m in range(-2, 5): x.axhline(m, c=S, lw=.6, ls=DOT, zorder=0)
x.set(xlim=(0, 1), ylim=(-1.9, 3.9), xlabel='time / duration of the exchange', ylabel=r'$(\alpha-\alpha(0))/\pi$'); b = D['bend']; x = a[1]; x.plot(b['s'], b['n'], c=K); x.set(xlim=(0, 1), ylim=(-3.8, 3.8), ylabel='$n$', yticks=[-3, -1, 1, 3], xlabel='$s$')
x = a[2]; x.plot(b['s'], b['d'], c=O); x.plot(b['s'], b['d3'], c=B, ls=DASH); x.set(xlim=(0, 1), ylim=(0, .72), xlabel='$s$', ylabel=r'$d_{\min}$'); x.text(.80, .10, 'plane', color=O, ha='center'); x.text(.50, .49, 'space', color=B, ha='center')
for y in a[1:]: [y.axvline(j, c=S, lw=.8, ls=DOT, zorder=0) for j in b['jumps']]
mark(a, low=(1, 2)); save(f, 'dance')

# ---- 2: the excitation energy round the surface of the sea for two amplitudes; the number and the smallest excitation energy against the height of the sea
C = J('count'); f, a = frame(3, 8.3, gap=.34); x = a[0]; h = np.linspace(0, 2, 401); x.plot(h, abs(np.cos(PI * h)), c=O, ls=DASH); x.plot(h, np.ones_like(h), c=B); x.set(xlim=(0, 2), ylim=(0, 1.22), xlabel=r'$\alpha/\pi$', ylabel=r'excitation energy $/\ \Delta_0$'); x.text(1.0, 1.05, r'$\Delta_0\,\mathrm{e}^{\mathrm{i}\alpha}$', color=B, ha='center'); x.text(1.0, .60, r'$\Delta_0\cos\alpha$', color=O, ha='center')
x = a[1]; m = np.array(C['mu']); ok = [i for i, c in enumerate(C['number']) if c is not None]; ex = np.array([0 if abs(v) > 4 else 1 if v < 0 else -1 for v in m]); ex2 = np.linspace(-6, 6, 1201)
for lo, hi, v in ((-6, -4, 0), (-4, 0, 1), (0, 4, -1), (4, 6, 0)): x.plot([lo, hi], [v, v], c=S, lw=1.2, zorder=1)
x.plot(m[ok], [C['number'][i] for i in ok], c=B, marker='o', **PT); x.set(xlim=(-6, 6), ylim=(-1.6, 1.6), ylabel='$C$', yticks=[-1, 0, 1], xlabel=r'$\mu/t$')
x = a[2]; x.plot(C['fine'], C['energy'], c=G); x.set(xlim=(-6, 6), ylim=(0, 2.3), xlabel=r'$\mu/t$', ylabel=r'$E_{\min}/t$')
for y in a[1:]: [y.axvline(v, c=S, lw=.8, ls=DOT, zorder=0) for v in (-4, 0, 4)]
mark(a, right=(0,), low=(0,)); save(f, 'pairs')

# ---- 3: ladders: rooms with no vortex, one and two; the measured levels of two kinds of vortices; the level at zero against the formula
V, L = J('vortex'), J('ladder'); f, a = frame(3, 9.2, gap=.36); x = a[0]
for i, (k, c, name) in enumerate((('none', S, 'no vortex'), ('one', B, 'one vortex'), ('two', O, 'two vortices'))):
    e = np.array(V[k]['levels'][:5]); st = 2 * e[0] if k == 'none' else e[1] if k == 'one' else 2 * e[1]; [x.plot([i - .30, i + .30], [v / st, v / st], c=c, lw=2) for v in e]
x.set(xlim=(-.55, 2.55), ylim=(-.35, 4.9), ylabel=r'$E/\,(\mathrm{step})$', xticks=[0, 1, 2], yticks=[0, 1, 2, 3, 4]); x.set_xticklabels(['no vortex', 'one vortex', 'two vortices']); x.tick_params(axis='x', which='minor', bottom=False, top=False); [x.axhline(v, c=S, lw=.5, ls=DOT, zorder=0) for v in range(5)]
x = a[1]; w, h = np.array(KONG['whole']), np.array(KONG['half']); jw, jh = np.arange(4.), np.arange(5) + .5; sw, sh = (jw @ w) / (jw @ jw), (jh @ h) / (jh @ jh); g = np.linspace(0, 5, 20); x.plot(g, sw * g, c=B, lw=1); x.plot(g, sh * g, c=O, lw=1); x.errorbar(jw, w, yerr=KONG['resolution'] / 2, c=B, marker='o', capsize=2, elinewidth=.8, **PT); x.errorbar(jh, h, yerr=KONG['resolution'] / 2, c=O, marker='s', capsize=2, elinewidth=.8, **PT)
x.set(xlim=(-.3, 5), ylim=(-.25, 3), xlabel='$j$', ylabel='$E_j$ (meV)', xticks=[0, 1, 2, 3, 4, 5]); x.text(3.0, 2.42, 'vortex with a level at zero', color=B, ha='right'); x.text(3.25, 1.10, 'ordinary vortex', color=O, ha='left'); print('steps of the measured ladders: %.3f and %.3f meV, rms %.3f %.3f' % (sw, sh, np.sqrt(np.mean((w - sw * jw) ** 2)), np.sqrt(np.mean((h - sh * jh) ** 2))))
x = a[2]; R = L['exact']
for k, c, n in (('1', B, '$M=2$'), ('-1', O, '$M=0$')): x.plot(R[k]['r'], R[k]['formula'], c=c, lw=1.1); x.plot(R[k]['r'][::2], R[k]['numeric'][::2], c=c, marker='o' if k == '1' else 's', **{**PT, 'ms': 4})
x.axhline(0, c=S, lw=.6, ls=DOT); x.set(xlim=(0, max(R['1']['r'])), xlabel=r'$k_{\mathrm{F}}\,r$', ylabel='$u$ (arb. units)'); x.text(3.2, .52, '$M=2$', color=B); x.text(.9, .82, '$M=0$', color=O); mark(a, right=(2,)); save(f, 'levels')

# ---- 4: the energy of one more electron against the distance; the way of the two halves in the exchange
f, a = frame(2, 5.2, gap=.42, gridspec_kw=dict(height_ratios=[2.6, 1])); x = a[0]; A = np.array(V['apart']); xi = V['decay']; x.semilogy(A[:, 0], A[:, 1], c=B, marker='o', **PT); q = np.linspace(2, 23, 50); i = A[:, 0] > 5; c0 = np.exp(np.mean(np.log(A[i, 1]) + A[i, 0] / xi)); x.semilogy(q, c0 * np.exp(-q / xi), c=O, lw=1.2); x.set(xlim=(2, 23), ylim=(1e-8, 1), xlabel='$d$ (sites)', ylabel='$E_1/t$'); x.text(14.5, 2.2e-4, r'$\mathrm{e}^{-d/\xi}$', color=O); plain(x)
x = a[1]; F = V['film']; W = F['W']; CM = LinearSegmentedColormap.from_list('bw', ['#0b5fa5', '#9cc3e2', '#ffffff', '#f0b89a', '#c4470f']); im = []
for i in (0, 12, 24, 36, 48): p = [np.array(z, float).reshape(W, W) for z in F['p'][i]]; im.append(p[1].T - p[0].T)
Z = np.concatenate([np.pad(z, 1, constant_values=np.nan) for z in im], 1); x.imshow(np.sign(Z) * abs(Z) ** .8, cmap=CM, vmin=-99 ** .8, vmax=99 ** .8, origin='lower', interpolation='nearest'); [x.axvline(i * (W + 2) - .5, c=K, lw=.8) for i in range(1, 5)]; x.set(xticks=[(i + .5) * (W + 2) - .5 for i in range(5)], yticks=[]); x.set_xticklabels(['0', '1/4', '1/2', '3/4', '1']); x.set_xlabel('share of the half turn'); x.tick_params(which='both', length=0)
q = F['where'][0]; o = (W + 1) / 2; x.text(o + q[0][0], o + q[0][1] + 4.2, r'$\gamma_1$', color=B, ha='center', fontsize=10); x.text(o + q[1][0], o + q[1][1] + 4.2, r'$\gamma_2$', color=O, ha='center', fontsize=10); q = F['where'][48]; o2 = 4 * (W + 2) + o; x.text(o2 + q[0][0], o + q[0][1] + 4.2, r'$\gamma_1$', color=B, ha='center', fontsize=10); x.text(o2 + q[1][0], o + q[1][1] + 4.2, r'$\gamma_2$', color=O, ha='center', fontsize=10)
mark(a[:1]); x.text(.0, 1.06, '(b)', transform=x.transAxes, fontsize=11.5); save(f, 'apart')

# ---- 5: twelve words; the trembling hand
g = J('gates'); f, a = frame(2, 6.6, gap=.34); x = a[0]; W12 = ['', '1', '2', '22', '222', '2222', '12', '21', '121', '212', '11', '1122']
for k, (c, m, n) in enumerate(((O, 's', '$X$'), (G, '^', '$Y$'), (B, 'o', '$Z$'))): x.plot(np.arange(12) + (k - 1) * .22, [g['braid'][w]['xyz'][k] for w in W12], c=c, marker=m, label=n, **PT)
for v in (-1, 0, 1): x.axhline(v, c=S, lw=.7, ls=DOT, zorder=0)
[x.axvline(i + .5, c='#d5dadd', lw=.6, zorder=0) for i in range(11)]; x.set(xlim=(-.5, 11.5), ylim=(-1.35, 1.75), ylabel='component of the Bloch vector', xticks=range(12), yticks=[-1, 0, 1]); x.set_xticklabels(['none'] + W12[1:], rotation=60, fontsize=9.5); x.tick_params(axis='x', which='minor', bottom=False, top=False); x.legend(ncol=3, loc='upper center', borderaxespad=.1, handletextpad=.1)
x = a[1]; H = np.array(g['hand']['data']); ang = np.degrees(np.arccos(np.clip(H[:, 1] / np.linalg.norm(H[:, :3], axis=1), -1, 1))); o1 = abs(H[:, 3] - 90); bins = np.logspace(-3, 2, 26); x.hist(np.maximum(ang, 1.2e-3), bins, color=B, alpha=.75); x.hist(np.maximum(o1, 1.2e-3), bins, color=O, alpha=.75); x.set(xscale='log', xlim=(1e-3, 1e2), ylim=(0, 33), xlabel='distance from the quarter turn (degrees)', ylabel='number of exchanges'); x.text(.0125, 17.0, 'braid', color=B, ha='center'); x.text(3.2, 24.0, 'ordinary qubit', color=O, ha='center', va='bottom')
print('trembling hand: braid at most %.3f degrees, ordinary arrow %.1f to %.1f' % (ang.max(), H[:, 3].min(), H[:, 3].max())); mark(a); save(f, 'words')

# ---- 6: error against the duration of an exchange, for two heights of the wall
f, a = frame(1, 3.5); x = a[0]
for w, c, m in (('8', B, 'o'), ('14', O, 's')): q = np.array(g['speed'][w]['data']); x.loglog(q[:, 0], np.maximum(q[:, 1], 1e-9), c=c, lw=.8); x.loglog(q[:, 0], np.maximum(q[:, 1], 1e-9), c=c, marker=m, **PT)
q = g['speed']['8']; tt = np.logspace(3.2, 4.7, 20); per = q['leak'] * q['moves']; x.loglog(tt, (q['leak'] * tt) ** 2, c=S, ls=DASH, lw=1.2); x.set(xlim=(80, 5e4), ylim=(1e-8, 4), xlabel=r'$\tau\ (\hbar/t)$', ylabel='error'); x.text(2.0e4, 1.2e-3, '$W=8t$', color=B, ha='center'); x.text(9e2, 4e-6, '$W=14t$', color=O, ha='center'); x.text(2.3e4, 8e-6, r'$(E_1\tau/\hbar)^2$', color='#5f6b73', ha='center'); plain(x); print('speed, first columns', q['data'][-1][:4], 'leak', q['leak']); save(f, 'speed')

# ---- 7: how many places of the arrow with q eighth turns, and how far the farthest point of the ball is from them
g = J('group'); q = np.array([[float(v) if v is not None else np.nan for v in r[:3]] for r in g['eighth']]); f, a = frame(2, 5.8, gap=.12); x = a[0]; k = np.linspace(0, q[-1, 0], 50); x.semilogy(k, 24 * (3 * 2 ** k - 2), c=O, lw=1.2); x.semilogy(q[:, 0], q[:, 1], c=B, marker='o', **PT); x.set(xlim=(-.4, q[-1, 0] + .4), ylabel='$N_q$'); x.set_xticklabels([]); x.text(4.1, 3.4e3, r'$24\,(3\cdot 2^{q}-2)$', color=O, ha='right'); plain(x)
x = a[1]; x.plot(q[:, 0], q[:, 2], c=G, marker='o', **PT); x.plot(q[:, 0], q[:, 2], c=G, lw=.8); th = np.linspace(1e-3, np.pi, 20001); bound = lambda k: np.degrees(np.interp(1 / (24 * (3 * 2 ** k - 2)), (th - np.sin(th)) / np.pi, th)); x.plot(k, bound(k), c=O, lw=1.2); x.text(3.2, 5.5, 'volume bound', color=O, ha='center'); print('bound at q = 0 and 8: %.1f %.1f degrees' % (bound(0.), bound(8.))); x.set(xlim=(-.4, q[-1, 0] + .4), ylim=(0, 72), xlabel='$q$', ylabel=r'$\theta_q$ (degrees)'); print(q.tolist()); mark(a, right=(1,)); save(f, 'places')
