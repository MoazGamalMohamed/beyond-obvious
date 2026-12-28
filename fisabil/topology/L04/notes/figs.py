"""figs.py: all figures of the notes of Lecture 4, drawn from the files written by the programs in sim/ (split, turn, cup, gaps, dots, touch, walk).
   python figs.py SIMDIR OUTDIR
Symbols are those of the notes: a, b, w, beta, phi, m, d, E, x, Delta, alpha, I, epsilon, B, B_0, theta, h_0, h_r, vartheta, C, Q, s, z."""
import sys, json, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import Arc
SIM, OUT = sys.argv[1], sys.argv[2]; B, O, G, K, P = '#0b5fa5', '#c4470f', '#17845a', '#222222', '#7a4fa3'; J = lambda n: json.load(open(f'{SIM}/{n}.json')); pi = np.pi
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'legend.frameon': False, 'legend.fontsize': 9.5, 'lines.linewidth': 1.5, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
PT = dict(ls='', mfc='white', mew=1.2, ms=5)


def frame(n, height, **k):
    f, a = plt.subplots(n, 1, figsize=(4.6, height), squeeze=False, **k); a = a[:, 0]
    if n > 1:
        for i, x in enumerate(a): x.text(.018, .955, f'({"abc"[i]})', transform=x.transAxes, va='top', ha='left', fontsize=11.5)
    return f, a


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


# 1. the sheet becomes a ball: a cut through the axis; the thread from the south pole
f, (a,) = frame(1, 3.5); a.set_aspect('equal'); a.set_axis_off(); t = np.linspace(0, 2 * pi, 300); a.plot(np.sin(t), np.cos(t), c=K, lw=1.2); a.plot([-1.25, 2.35], [0, 0], c='#777777', lw=1.2)
for b_, c in ((1.1, B), (1.95, O)):
    p, u = np.array([np.sin(b_), np.cos(b_)]), np.tan(b_ / 2); end = (u, 0) if u > p[0] else p; a.plot([0, end[0]], [-1, end[1]], c=c, lw=1.3); a.plot(*p, 'o', c=c, ms=6); a.plot(u, 0, 's', mfc='white', c=c, ms=6, mew=1.3)
p = np.array([np.sin(1.1), np.cos(1.1)]); a.annotate('', p, (0, 0), arrowprops=dict(arrowstyle='-|>', color=B, lw=1.4, shrinkA=0, shrinkB=2)); a.plot([0, 0], [-1, 1.0], c='#999999', lw=.9, ls='--'); a.add_patch(Arc((0, 0), .56, .56, theta1=90 - np.degrees(1.1), theta2=90, color=K)); a.text(.13, .33, r'$\beta$', fontsize=13)
a.add_patch(Arc((0, -1), .9, .9, theta1=90 - np.degrees(.55), theta2=90, color=K)); a.text(.055, -.50, r'$\beta/2$', fontsize=12); a.plot([0, 0], [1, -1], 'o', c=K, ms=4.5); a.text(0, 1.10, r'$|\!\uparrow\rangle,\ w=0$', ha='center', fontsize=12); a.text(0, -1.24, r'$|\!\downarrow\rangle,\ w=\infty$', ha='center', fontsize=12); a.text(1.86, .10, r'$|w|=\tan(\beta/2)$', ha='center', fontsize=12); a.text(p[0] + .06, p[1] + .05, r'$\mathbf{m}$', fontsize=13, color=B); a.set(xlim=(-1.3, 2.4), ylim=(-1.35, 1.3)); save(f, 'ball')

# 2. the beam: a picture and a count
q, z = J('split'), np.load(f'{SIM}/split.npz'); f, (a, b) = frame(2, 6.6); f.subplots_adjust(hspace=.27); y, x = z['y'], z['z']; k = abs(x) < 15; u, d = z['up'][:, k], z['down'][:, k]; M = max((u + d).max(axis=1).max() * .55, 1e-9); im = np.ones((k.sum(), len(y), 3)); im -= np.clip(u.T / M, 0, 1)[..., None] * (1 - np.array([.04, .37, .65])); im -= np.clip(d.T / M, 0, 1)[..., None] * (1 - np.array([.77, .28, .06]))
a.imshow(np.clip(im, 0, 1), origin='lower', aspect='auto', extent=(y[0], y[-1], x[k][0], x[k][-1])); a.axvspan(*z['magnet'], color='#888888', alpha=.18, lw=0); a.set(xlabel=r'$y/L_0$', ylabel=r'$z/L_0$'); a.text(.97, .90, r'$|\!\uparrow\rangle$', color=B, transform=a.transAxes, ha='right', fontsize=12); a.text(.97, .06, r'$|\!\downarrow\rangle$', color=O, transform=a.transAxes, ha='right', fontsize=12); a.text(np.mean(z['magnet']), x[k][-1] * .80, 'magnet', ha='center', fontsize=10)
t = np.linspace(0, pi, 200); e = np.array(q['count']); b.plot(t / pi, (1 + np.cos(t)) / 2, c=K, lw=1.2, label=r'$(1+\cos\beta)/2$'); b.errorbar(np.array(q['beta']) / pi, e, np.sqrt(e * (1 - e) / q['atoms']), fmt='o', c=B, mfc='white', mew=1.2, ms=5, lw=1, label='1000 atoms counted'); b.set(xlim=(-.02, 1.02), ylim=(-.04, 1.19), xlabel=r'$\beta/\pi$', ylabel=r'$P(\uparrow)$'); b.legend(loc='upper right'); save(f, 'split')

# 3. the neutron's two ways
q = J('turn'); R, X = np.array(q['rows']), np.array(q['mixed']); f, (a,) = frame(1, 3.5); t = np.linspace(0, 4 * pi, 400); a.plot(t / 2 / pi, (1 + np.cos(t / 2)) / 2, c=K, lw=1.2, label=r'$[1+\cos(\alpha/2)]/2$'); a.plot(t / 2 / pi, (1 + np.cos(t)) / 2, c='#999999', lw=1.1, ls='--', label=r'$(1+\cos\alpha)/2$'); r = R[::2]
a.plot(r[:, 0] / 2 / pi, r[:, -1], 'o', c=B, label='one Bloch vector', **PT); a.plot(X[:, 0] / 2 / pi, X[:, 1], 's', c=O, label='Bloch vectors in all directions', **PT); a.set(xlim=(0, 2), ylim=(-.04, 1.34), xlabel=r'$\alpha/2\pi$', ylabel=r'$I$', yticks=[0, .5, 1]); a.legend(loc='upper center', ncol=2, columnspacing=1.0, handlelength=1.6); save(f, 'turn')

# 4. one turn is a way between opposite points, two turns are a loop that shrinks: q = (q0, q1, q3) on the ball |q| = 1 (q2 = 0)
f = plt.figure(figsize=(4.6, 7.2)); az, el = .55, .30; R3 = np.array([[-np.sin(az), np.cos(az), 0], [-np.cos(az) * np.sin(el), -np.sin(az) * np.sin(el), np.cos(el)], [np.cos(az) * np.cos(el), np.sin(az) * np.cos(el), np.sin(el)]]); qs = lambda th, u: np.array([np.cos(u) * np.sin(th), np.sin(u) * np.cos(u) * (1 - np.cos(th)), np.sin(u) ** 2 + np.cos(u) ** 2 * np.cos(th)])
for i, (top, lab) in enumerate(((pi, 'one turn'), (2 * pi, 'two turns'))):
    a = f.add_axes([.12, .52 - .5 * i, .76, .46]); a.set_aspect('equal'); a.set(xlim=(-1.3, 1.3), ylim=(-1.3, 1.3), xticks=[], yticks=[]); a.text(.018, .955, f'({"ab"[i]})', transform=a.transAxes, va='top', fontsize=11.5); a.text(.97, .955, lab, transform=a.transAxes, va='top', ha='right'); a.add_patch(plt.Circle((0, 0), 1, fc='#eef4f8', ec=K, lw=1.1)); t = np.linspace(0, 2 * pi, 200)
    for c in [np.array([np.cos(t), np.sin(t), 0 * t])] + [np.array([np.sin(t) * np.cos(p), np.sin(t) * np.sin(p), np.cos(t)]) for p in (0, pi / 3, 2 * pi / 3)]: v = R3 @ c; w = np.where(v[2] > 0, 1, np.nan); a.plot(v[0] * w, v[1] * w, c='#a9bdc9', lw=.7)
    for j, uu in enumerate((0,) if i == 0 else (0, .35, .7, 1.05, 1.3)):
        th = np.linspace(0, top, 300); v = R3 @ qs(th, uu); c = B if j == 0 else plt.cm.Blues(.85 - .13 * j); front = np.where(v[2] >= 0, 1, np.nan); back = np.where(v[2] < 0, 1, np.nan); a.plot(v[0] * front, v[1] * front, c=c, lw=2); a.plot(v[0] * back, v[1] * back, c=c, lw=1.1, ls=':')
    for s, n in ((1, r'$1$'), (-1, r'$-1$')): v = R3 @ np.array([0, 0, s]); a.plot(v[0], v[1], 'o', c=O, ms=6); a.text(v[0] + .07, v[1] + (.07 if s > 0 else -.19), n, fontsize=13, color=O)
save(f, 'loop')

# 5. seven levels against one knob
q = J('gaps')['cross']; f, (a, b) = frame(2, 7.0); f.subplots_adjust(hspace=.24); x, E, E1, bl = np.array(q['x']) / 2 / pi, np.array(q['E']), np.array(q['E1']), q['block']; a.plot(x, E, c=B, lw=1.3); a.set(ylabel=r'$E$ (arb. units)')
if isinstance(bl[0], list):
    for part, c in zip(bl, (B, O)): b.plot(x, np.array(part) if np.array(part).shape[0] == len(x) else np.array(part).T, c=c, lw=1.3)
else: b.plot(x, E1, c=B, lw=1.3)
for v in (a, b): v.set(xlim=(0, 1), ylim=(-5.6, 6.6), xlabel=r'$x/2\pi$')
b.set(ylabel=r'$E$ (arb. units)'); save(f, 'cross')

# 6. the chance of a small gap
q = J('gaps')['chance']; f, (a,) = frame(1, 3.9)
for k, c, n in (('1', G, 'conserved quantity'), ('2', O, 'real'), ('3', B, 'complex')):
    e, p = np.array(q[k]['e']), np.array(q[k]['P']); s = int(k); i = len(e) // 3; g = np.geomspace(e[0], 1.1, 50); a.loglog(g, p[i] * (g / e[i]) ** s, c=c, lw=1.1); a.loglog(e[::2], p[::2], 'o', c=c, label=f'{n}: ' + rf'$\epsilon^{s}$', **PT)
a.set(xlim=(.015, 4), ylim=(3e-4, 3), xlabel=r'$\epsilon$', ylabel=r'$P(\mathrm{gap}<\epsilon)$'); a.legend(loc='lower right'); save(f, 'chance')

# 7. two electrons in a wire
q, z = J('dots'), np.load(f'{SIM}/dots.npz'); f, (a, b) = frame(2, 6.8); f.subplots_adjust(hspace=.27); g = z['gap']; i = a.imshow(g, origin='upper', aspect='auto', cmap='viridis', extent=(-180, 180, 180, 0), vmin=0); c = f.colorbar(i, ax=a, pad=.02); c.set_label(r'$E_2-E_1$ (meV)'); c.ax.tick_params(direction='in')
for v in q['points']: v = np.array(v); th, ph = np.degrees(np.arccos(v[2] / np.linalg.norm(v))), np.degrees(np.arctan2(v[1], v[0])); a.plot(ph, th, 'o', mfc='none', c=O, ms=11, mew=1.8)
a.texts[0].set_color('w'); a.set(xlabel=r'$\phi$ (deg)', ylabel=r'$\theta$ (deg)', xticks=[-180, -90, 0, 90, 180], yticks=[0, 45, 90, 135, 180]); a.tick_params(color='w', which='both'); x = np.array(q['B']) * 1e3; e, u = np.array(q['good']), np.array(q['other'])
b.plot(x, e[:, 1] - e[:, 0], c=B, label=r'$\theta=130^\circ$'); b.plot(x, u[:, 1] - u[:, 0], c=O, ls='--', label=r'$\theta=60^\circ$'); b.axvline(q['B0'] * 1e3, c='#999999', lw=.8, ls=':'); b.set(xlim=(0, x[-1]), ylim=(0, .108), xlabel=r'$B$ (mT)', ylabel=r'$E_2-E_1$ (meV)'); b.legend(loc='upper center'); f.canvas.draw(); p, r = a.get_position(), b.get_position(); b.set_position([p.x0, r.y0, p.width, r.height]); save(f, 'dots')

# 8. the number measured from the sideways deflection
q = J('touch'); r = q['ramp']; D = np.array(q['path']); f, (a, b) = frame(2, 6.6); f.subplots_adjust(hspace=.27); A = D[:, 0]; h0, T, fr = .5, 600e-9, 10e6; my = D[:, 5]; F = fr * T * np.sin(A) * my; vt = np.arctan2(np.sin(A), h0 + np.cos(A)); S = np.gradient(vt, A) * np.sin(vt) / 2
a.plot(A / pi, F, c=B, lw=1.4, label=r'$T=600$ ns'); a.plot(A / pi, S, c=K, lw=1.2, ls='--', label=r'$T\to\infty$'); a.fill_between(A / pi, 0, F, color=B, alpha=.12, lw=0); a.set(xlim=(0, 1), ylim=(0, 1.0), xlabel=r'$\vartheta/\pi$', ylabel=r'$\mathrm{d}C/\mathrm{d}\vartheta$'); a.legend(loc='upper right')
x, C = np.array(r['h0']), np.array(r['C']); k = x >= -1e-9; b.plot([0, 1, 1, 2], [1, 1, 0, 0], c=K, lw=1.2, label=r'$Q$'); b.plot(x[k][::4], C[k][::4], 'o', c=B, label=r'$C$, $T=600$ ns', **PT); W = np.array(q['slow']); b.plot([.5], [W[-1, 1]], 'D', c=G, label=r'$C$, $T=9.6\ \mu$s', **PT); b.plot([1.5], [W[-1, 2]], 'D', c=G, **PT); b.set(xlim=(0, 2), ylim=(-.06, 1.24), xlabel=r'$h_0/h_r$', ylabel=r'$Q$ and $C$'); b.legend(loc='upper right'); save(f, 'ramp')

# 9. two points of opposite sign meet
D = q['pair']; f, (a,) = frame(1, 3.6)
for r in D:
    P0 = r.get('points') or []; Qs = r.get('Q') or r.get('charge') or [1, -1]
    for p, c in zip(sorted(P0, key=lambda v: -v[2]), (O, B)): a.plot(r['s'], p[2], 'o', c=c, **PT)
g = np.array([[r['s'], r.get('gap', 0)] for r in D]); k = np.array([not (r.get('points') or []) for r in D]); s = np.linspace(0.02, 1, 100); a.plot([], [], 'o', c=O, label=r'$Q=+1$', **PT); a.plot([], [], 'o', c=B, label=r'$Q=-1$', **PT); a.plot(g[k, 0], g[k, 1], c=G, lw=1.6, label='smallest gap'); a.axhline(0, c='#999999', lw=.7); a.set(xlim=(1.04, -.64), ylim=(-1.15, 1.35), xlabel=r'$s$', ylabel=r'$z$ of the point, or gap'); a.legend(loc='lower right'); save(f, 'pair')

# 10. walks of rotations
q = J('walk'); n = q['near']; f, (a, b) = frame(2, 6.6); f.subplots_adjust(hspace=.27); e = np.array(n['e']); g = np.geomspace(e[0], e[-1], 50); a.loglog(g, 2 * g / pi, c=O, lw=1.2, label=r'$2\epsilon/\pi$'); a.loglog(e, n['half'], 's', c=O, label='from a half turn', **PT); a.loglog(g, g ** 3 / 6 / pi, c=B, lw=1.2, label=r'$\epsilon^3/6\pi$'); a.loglog(e, n['none'], 'o', c=B, label='from no turn', **PT); a.set(xlabel=r'$\epsilon$ (rad)', ylabel=r'$P(\mathrm{distance}<\epsilon)$', ylim=(4e-6, 30)); a.legend(loc='upper left', ncol=2, bbox_to_anchor=(.08, 1.0), columnspacing=1.1)
b.hist(q['once'], bins=np.arange(0, 126, 5), color=B, alpha=.30, edgecolor=B, lw=1, label='after one walk'); b.axvline(0, c=G, lw=5, label='after two walks'); b.set(xlim=(-14, 122), xlabel='nearest approach (deg)', ylabel='number of walks'); b.legend(loc='upper right'); save(f, 'walk'); print('figures written to', OUT)
