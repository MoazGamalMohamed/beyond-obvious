"""figs.py: the data figures of the notes of Lecture 29, drawn from the file that sim/nisq.py writes.
   python figs.py nisq.json OUTDIR
Symbols are those of the notes: theta (angle of the circuit), R (distance of the nuclei), E (energy in hartree), f (stray turn of a gate), M (measurements of each term), p (layers), e (error of a two-qubit gate), n (qubits), D (depth), lambda (noise factor), t (time).
Points: program. Lines: theory (E_0 + 2 r sin^2(theta - theta*), slopes 1 and 2, sigma / sqrt(M), (2p+1)/(2p+2) and the theorem for one layer, the bound 1/(2^n + 1), the exact motion)."""
import json, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
D, OUT = json.load(open(sys.argv[1])), sys.argv[2]; K = '#222222'; 
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True,
                     'ytick.right': True, 'xtick.minor.visible': True, 'ytick.minor.visible': True, 'xtick.major.size': 5, 'ytick.major.size': 5, 'xtick.minor.size': 2.5, 'ytick.minor.size': 2.5, 'legend.frameon': False, 'legend.fontsize': 9.5,
                     'legend.handlelength': 1.8, 'lines.linewidth': 1.2, 'lines.markersize': 4.6, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


def two(): f, x = plt.subplots(2, 1, figsize=(4.7, 6.6)); f.subplots_adjust(hspace=.32); return f, *x


def letter(x, t, X=.018, Y=.955): x.text(X, Y, f'({t})', transform=x.transAxes, va='top', ha='left', fontsize=11.5, color=K)



RED, BLU, GRN, ORA = '#c4470f', '#0b5fa5', '#17845a', '#8a6d00'; V = lambda q: np.array(q, float)

# 1 hydrogen: the valley over the angle, the lowest energy over the distance
f, a, b = two(); H = D['hydrogen']; w = V(H['scan']); g = H['terms']; E0, th = D['stray']['E0'], D['stray']['angle']; x = np.linspace(-np.pi / 2, np.pi / 2, 300); G = [-.4347, .3435, .5716, .0910, .0910]; lo, hi, off = .2252 + G[0] - G[1] - G[2], .2252 - G[0] + G[1] - G[2], G[3] + G[4]; r = np.hypot((lo - hi) / 2, off)
a.plot(x, (lo + hi) / 2 - r + 2 * r * np.sin(x - .5 * np.arctan2(-2 * off, hi - lo)) ** 2, '-', color=BLU, label=r'$E_0+2r\,\sin^2(\theta-\theta^*)$'); a.plot(w[::6, 0], w[::6, 1], 'o', color=RED, label='program'); a.axhline(E0, ls='--', color='#777777', lw=1); a.text(-1.5, E0 + .04, r'$E_0$', color='#555555')
a.set(xlabel=r'angle, $\theta$', ylabel=r'energy, $E$ (hartree)', xlim=(-1.62, 1.62), ylim=(-1.3, .75)); a.set_xticks([-np.pi / 2, 0, np.pi / 2], [r'$-\pi/2$', '0', r'$\pi/2$']); a.legend(loc='upper center'); letter(a, 'a', X=.93)
c = V([q[:5] for q in H['curve']]); b.plot(c[:, 0], c[:, 3], '-', color=BLU, label='lowest energy of the matrix'); b.plot(c[::2, 0], c[::2, 1], 'o', color=RED, label=r'best angle, program'); b.annotate('', (2.1, c[-1, 1]), (2.1, E0), arrowprops=dict(arrowstyle='<->', color='#555555', lw=1)); b.axhline(E0, ls='--', color='#777777', lw=1); b.text(2.15, -1.06, f'{c[-1, 1] - E0:.3f}', color='#555555')
b.set(xlabel=r'distance of the nuclei, $R$ (Å)', ylabel=r'lowest energy (hartree)', xlim=(.2, 2.95), ylim=(-1.2, -.5)); b.legend(loc='upper right'); letter(b, "b", X=.93, Y=.80); save(f, "hydrogen"); print('r', r, 'E0', (lo + hi) / 2 - r, 'theta*', .5 * np.arctan2(-2 * off, hi - lo))

# 2 the errors: a stray turn, the number of measurements
f, a, b = two(); w = V(D['stray']['rows']); w = w[(w[:, 0] > 0) & (w[:, 0] <= .2)]; u = np.array([.008, .25]); a.plot(u, w[0, 3] / w[0, 0] * u, '--', color=RED, label=r'$\propto f$'); a.plot(u, w[0, 2] / w[0, 0] ** 2 * u ** 2, '--', color=BLU, label=r'$\propto f^2$'); a.plot(w[:, 0], w[:, 3], 'o', color=RED, label='phase estimation'); a.plot(w[:, 0], w[:, 2], 's', color=BLU, label='search')
a.set(xscale='log', yscale='log', xlabel=r'stray turn of a gate, $f$', ylabel='error of the energy (hartree)', xlim=(.008, .25), ylim=(1e-4, 60)); a.legend(loc='upper left', bbox_to_anchor=(.09, 1), ncol=2); letter(a, 'a')
s = V(D['shots']['spread']); sg = np.sqrt(sum(c * c * (1 - q * q) for c, q in zip(G, D['shots']['exact']))); u = np.array([5, 2e6]); b.plot(u, sg / np.sqrt(u), '-', color=BLU, label=rf'${sg:.3f}/\sqrt{{M}}$'); b.plot(s[:, 0], s[:, 1], 'o', color=RED, label='program'); b.axhline(.0016, ls='--', color='#777777', lw=1); b.text(7, .00115, r'$0.0016$', color='#555555', va='top')
b.set(xscale='log', yscale='log', xlabel=r'measurements of each term, $M$', ylabel=r'spread, $\Delta$ (hartree)', xlim=(5, 2e6), ylim=(1e-4, .2)); b.legend(loc='upper right'); letter(b, 'b', Y=.12); save(f, 'errors'); print('sigma', sg, 'M', (sg / .0016) ** 2)

# 3 cutting a graph
f, a, b = two(); q, o = D['qaoa']['petersen'], D['qaoa']['ring']; I = V(o['ideal']); a.plot(I[:4, 0], (2 * I[:4, 0] + 1) / (2 * I[:4, 0] + 2), "--", color=BLU); a.plot(I[:, 0], I[:, 1], 's', color=BLU, label='ring of ten'); I = V(q['ideal']); a.plot(I[:, 0], I[:, 1], 'o', color=RED, label='Petersen graph'); a.plot([1], [15 / 12 * (.5 + .5 / 3 ** .5 * 2 / 3)], '_', color=RED, ms=22, mew=1.4); a.axhline(1, ls=':', color='#777777', lw=1); a.text(2.15, .795, r'$\frac{2p+1}{2p+2}$', color=BLU, fontsize=13)
a.set(xlabel=r'layers, $p$', ylabel=r'$C$ / largest $C$', xlim=(.6, 6.4), ylim=(.7, 1.04)); a.xaxis.set_minor_locator(matplotlib.ticker.NullLocator()); a.legend(loc='lower right'); letter(a, 'a')
for k, c, m in (('ideal', K, 'o'), ('0.003', GRN, '^'), ('0.01', BLU, 's'), ('0.03', RED, 'D')): w = V(q[k]); b.plot(w[:, 0], w[:, 1], m + '-', color=c, lw=.9, label='no error' if k == 'ideal' else rf'$e={k}$')
b.axhline(.625, ls=':', color='#777777', lw=1); b.text(.7, .632, 'random', color='#555555', fontsize=9.5); b.set(xlabel=r'layers, $p$', ylabel=r'$C$ / largest $C$', xlim=(.6, 6.4), ylim=(.6, 1.19)); b.xaxis.set_minor_locator(matplotlib.ticker.NullLocator()); b.legend(loc='upper right', ncol=2); letter(b, 'b'); save(f, 'cut')

# 4 the slope of random circuits
f, a, b = two(); w = V(D['plateau']['n']); n = np.linspace(1.6, 10.4, 50); a.plot(n, 1 / (2 ** n + 1), '--', color=BLU, label=r'bound $1/(2^n+1)$'); a.plot(w[:, 0], w[:, 1], 'o', color=RED, label=r'program, depth $8n$'); a.set(yscale='log', xlabel=r'number of qubits, $n$', ylabel='mean square of the slope', xlim=(1.6, 10.4), ylim=(2e-4, .6)); a.xaxis.set_minor_locator(matplotlib.ticker.NullLocator()); a.legend(loc='upper right'); letter(a, 'a', Y=.12)
for k, c, m in (('4', K, 'o'), ('6', GRN, '^'), ('8', BLU, 's'), ('10', RED, 'D')): w = V(D['plateau']['depth'][k]); b.plot(w[:, 0], w[:, 1], m + '-', color=c, lw=.9, label=rf'$n={k}$')
b.set(xscale='log', yscale='log', xlabel=r'depth of the circuit, $D$', ylabel='mean square of the slope', xlim=(.8, 80), ylim=(5e-4, .3)); b.set_xticks([1, 2, 4, 8, 16, 32, 64], ['1', '2', '4', '8', '16', '32', '64']); b.xaxis.set_minor_locator(matplotlib.ticker.NullLocator()); b.legend(loc='lower left'); letter(b, 'b', X=.93); save(f, 'plateau')

# 5 back to zero noise
f, a, b = two(); m = D['mitigate']; s = 5; L = V([1, 1.2, 1.6]); Y = V([m['curves'][k][s][1] for k in ('1', '1.2', '1.6')]); x = np.linspace(0, 1.75, 80); P, Q = np.polyfit(L, Y, 1), np.polyfit(L, np.log(Y), 1); a.plot(x, np.exp(np.polyval(Q, x)), '-', color=BLU, label='exponential'); a.plot(x, np.polyval(P, x), '--', color=ORA, label='straight line'); a.plot(L, Y, 'o', color=RED, label='machine'); a.axhline(m['curves']['0'][s][1], ls=':', color='#777777', lw=1.2); a.text(1.05, m['curves']['0'][s][1] + .012, 'gates without noise', color='#555555', fontsize=9.5)
a.set(xlabel=r'noise factor, $\lambda$', ylabel=r'mean of $Z$ at $t=1$', xlim=(-.05, 1.75), ylim=(.35, .95)); a.legend(loc='lower left', bbox_to_anchor=(0, .02)); letter(a, 'a', X=.93)
c = lambda k: V(m[k] if k in m else m['curves'][k]); w = c('schroedinger'); b.plot(w[:, 0], w[:, 1], '-', color=K, label='exact motion'); w = c('exponential'); b.plot(w[:, 0], w[:, 1], 's', color=BLU, label=r'drawn back to $\lambda=0$'); w = c('1'); b.plot(w[:, 0], w[:, 1], 'o', color=RED, label=r'machine, $\lambda=1$')
b.set(xlabel=r'time, $t$ (units of $\hbar/J$)', ylabel=r'mean of $Z$', xlim=(-.05, 2.45), ylim=(.1, 1.08)); b.legend(loc='lower left'); letter(b, 'b', X=.93); save(f, 'mitigate')
