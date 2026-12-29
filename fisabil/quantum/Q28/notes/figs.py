"""figs.py: the data figures of the notes of Lecture 28, drawn from the file that sim/nature.py writes and from the measured numbers in sim/measured.json.
   python figs.py nature.json OUTDIR
Symbols are those of the notes: N (number of spins or qubits), t (time, hbar = 1), m (number of steps), J (energy of a pair of neighbours; in the Hubbard model the hopping energy), U (repulsion), E (energy), r (distance of the spin that is flipped from the first one).
Points and solid curves of the echo: program. Dashed lines: theory (the bound t^2 |[A,C]| / 2m, the slope 1/m^2, the energies (U -+ sqrt(U^2 + 16 J^2)) / 2, the gate count (4N - 3) m). Solid line of the first panel: the exact motion."""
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

# 1 the motion of eight spins and the error of the steps
f, a, b = two(); I, S = D['ising'], D['steps']; e = V(I['exact']); a.plot(e[:, 0], e[:, 1], '-', color=K, label='exact')
for m, c, k in (('2', RED, 'o'), ('4', ORA, 'D'), ('16', GRN, '^')): w = V(I[m]); a.plot(w[:, 0], w[:, 1], k, color=c, label=rf'$m={m}$')
a.axhline(0, color='#999999', lw=.6); a.set(xlabel=r'time, $t$ (units of $\hbar/J$)', ylabel=r'mean of $Z$', xlim=(-.05, 2.05), ylim=(-.55, 1.1)); a.legend(loc='upper right'); letter(a, 'a', X=.04, Y=.10)
s, y = V(S['simple']), V(S['symmetric']); u = np.array([.8, 170]); b.plot(u, S['commutator'] / u, '--', color=RED, label=r'bound $t^2\|[A,C]\|/2m$'); b.plot(u, y[-1, 1] * (y[-1, 0] / u) ** 2, '--', color=BLU, label=r'$\propto1/m^2$'); b.plot(s[:, 0], s[:, 1], 'o', color=RED, label='simple step'); b.plot(y[:, 0], y[:, 1], 's', color=BLU, label='symmetric step')
b.set(xscale='log', yscale='log', xlabel=r'number of steps, $m$', ylabel='error of the state', xlim=(.8, 170), ylim=(3e-5, 40)); b.set_xticks([1, 2, 4, 8, 16, 32, 64, 128], ['1', '2', '4', '8', '16', '32', '64', '128']); b.xaxis.set_minor_locator(matplotlib.ticker.NullLocator()); b.legend(loc='lower left'); letter(b, 'b', X=.93); save(f, 'steps')

# 2 what the simulation needs
f, a, b = two(); w = V(S['need']); a.plot(w[:, 0], w[:, 1], 'o', color=RED, label='simple step'); a.plot(w[:, 0], w[:, 2], 's', color=BLU, label='symmetric step'); a.set(yscale='log', xlabel=r'number of spins, $N$', ylabel=r'steps for an error below $0.01$, $m$', xlim=(2.5, 10.5), ylim=(4, 900)); a.set_xticks(range(3, 11)); a.xaxis.set_minor_locator(matplotlib.ticker.NullLocator()); a.legend(loc='upper left', bbox_to_anchor=(.08, 1)); letter(a, 'a')
n = np.linspace(3, 60, 200); c = np.mean(w[:, 2] / np.sqrt(w[:, 0])); b.plot(n, 2 ** n, '-', color=RED, label=r'amplitudes, $2^N$'); b.plot(n, (4 * n - 3) * c * np.sqrt(n), '--', color=BLU, label=r'gates, $(4N-3)\,m$ with $m\propto\sqrt{N}$'); b.plot(w[:, 0], (4 * w[:, 0] - 3) * w[:, 2], 's', color=BLU, label='gates, program')
b.set(yscale='log', xlabel=r'number of spins, $N$', ylabel='number', xlim=(0, 62), ylim=(5, 1e20)); b.legend(loc='upper left', bbox_to_anchor=(.08, 1)); letter(b, 'b'); save(f, 'need'); print('steps = %.2f sqrt(N); N = 50: %.0f steps, %.0f gates' % (c, c * 50 ** .5, 197 * c * 50 ** .5))

# 3 two places, two electrons
f, a, b = two(); H = D['hubbard']; l = V(H['levels']); u = np.linspace(0, 12.5, 200); q = np.sqrt(u * u + 16); a.plot(u, (u + q) / 2, '--', color=RED); a.plot(u, u, '--', color=ORA); a.plot(u, 0 * u, '--', color='#777777'); a.plot(u, (u - q) / 2, '--', color=BLU)
for k, c, m in ((6, RED, 'o'), (5, ORA, 'D'), (3, '#777777', '^'), (1, BLU, 's')): a.plot(l[::2, 0], l[::2, k], m, color=c)
a.text(1.0, 8.6, r'$\frac{1}{2}(U+\sqrt{U^2+16J^2})$', ha='left', color=RED, fontsize=10); a.text(9.2, 6.6, r'$U$', color=ORA); a.text(8, .45, 'three states', color='#555555', fontsize=10); a.text(6.3, -2.9, r'$\frac{1}{2}(U-\sqrt{U^2+16J^2})$', color=BLU, fontsize=10); a.set(xlabel=r'repulsion, $U/J$', ylabel=r'energy, $E/J$', xlim=(-.3, 12.5), ylim=(-4.2, 13.5)); letter(a, 'a')
g = V(H['spectrum']); [b.axvline(v, ls='--', color='#777777', lw=1.1) for v in (H['exact'][0], H['exact'][-1])]; b.plot(g[:, 0], g[:, 1], '-', color=GRN); b.set(xlabel=r'energy, $E/J$', ylabel='strength of the frequency', xlim=(-3, 7), ylim=(0, 1.05)); b.text(-.45, .9, r'$U=4J$', color='#555555'); letter(b, 'b'); save(f, 'hubbard')

# 4 the echo
f, a, b = two(); E = D['echo']; T = V(E['t'])
for r, c, m in ((1, RED, 'o'), (3, GRN, '^'), (6, BLU, 's'), (9, ORA, 'D')): a.plot(T, E['M'][r], m + '-', color=c, lw=.9, label=rf'$r={r}$')
a.axhline(.8, ls=':', color='#777777', lw=1); a.set(xlabel=r'time, $t$ (units of $\hbar/J$)', ylabel=r'echo, $F_r$', xlim=(-.1, 6.1), ylim=(-.6, 1.25)); a.legend(loc='lower right', ncol=2); letter(a, 'a', Y=.12)
w = V(E['arrive']); p = np.polyfit(w[2:, 0], w[2:, 1], 1); u = np.array([0, 10]); b.plot(u, np.polyval(p, u), '--', color='#777777', label=rf'line, {1 / p[0]:.2f} places in the unit of time'); b.plot(w[:, 0], w[:, 1], 's', color=BLU, label=r'program, $F_r=0.8$'); b.set(xlabel=r'distance, $r$ (places)', ylabel=r'time of arrival, $t_r$', xlim=(0, 10), ylim=(0, 6.8)); b.set_xticks(range(0, 11)); b.xaxis.set_minor_locator(matplotlib.ticker.NullLocator()); b.legend(loc='lower right'); letter(b, 'b'); save(f, 'echo'); print('speed', 1 / p[0], 'arrival at 12:', np.polyval(p, 12))
