"""figs.py: the figures of the notes of Lecture 18, drawn from the files written by latch.py, slope.py, recall.py, bag.py.
   python figs.py SIMDIR OUTDIR
Symbols are those of the notes: h, w, x, x_c, s, T, z, n, d. Markers are measured; full lines without markers are the formulas of the notes; dotted lines guide the eye."""
import json, sys, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
SIM, OUT = sys.argv[1], sys.argv[2]; B, O, G = '#0b5fa5', '#c4470f', '#17845a'; J = lambda n: json.load(open(f'{SIM}/{n}.json')); L, S, R, C = J('latch'), J('slope'), J('recall'), J('bag')
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'legend.frameon': False, 'legend.fontsize': 9.5, 'lines.linewidth': 1.4, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
PT = dict(mfc='white', mew=1.2, ms=5)


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


# ---- one bit in one neuron: pushed there and back
f, a = plt.subplots(figsize=(4.8, 3.2)); x, h = np.array(L['loop']['x']), np.array(L['loop']['h']); n = len(x) // 2; xc = 2 * np.sqrt(.5) - np.arctanh(np.sqrt(.5))
a.plot(x[:n], h[:n], 'o-', c=B, label='push growing', **{**PT, 'ms': 3.5}); a.plot(x[n:], h[n:], 's-', c=O, label='push falling', **{**PT, 'ms': 3.5}); [a.axvline(v, c='k', ls='--', lw=.9) for v in (-xc, xc)]; a.text(xc + .03, -.75, r'$x_c$'); a.text(-xc - .03, .65, r'$-x_c$', ha='right')
a.set(xlabel='push, $x$', ylabel='memory at rest, $h$', xlim=(-1, 1), ylim=(-1.15, 1.15)); a.legend(loc='center', fontsize=8.5); save(f, 'loop')
# ---- the price: a safe memory or a message that arrives
f, a = plt.subplots(figsize=(4.8, 3.2)); r = np.linspace(.02, .9995, 600); w = np.arctanh(r) / r; c = np.sqrt(1 - 1 / w); a.plot(w * c - np.arctanh(c), w * (1 - r * r), c='k', label='theorem 3'); a.plot(L['push'], L['slope'], 'o', c=B, label='measured', **PT)
for p, s, v in zip(L['push'], L['slope'], L['w']):
    if v in (1.25, 1.5, 2, 3): a.annotate(f'$w={v:g}$', (p, s), (7, 5), textcoords='offset points', fontsize=9)
a.set(xlabel='largest push the bit survives, $x_c$', ylabel='left of the message after a step, $s$', xlim=(0, 1.6), ylim=(0, 1.05)); a.legend(loc='upper right'); save(f, 'price')
# ---- the message walks back
f, a = plt.subplots(figsize=(4.8, 3.2)); k = np.arange(62)
for name, m, c, t in (('plain0', 'o', O, 'plain, before learning'), ('gated0', 's', G, 'with a gate, before learning'), ('gated', '^', B, 'with a gate, after learning')): v = np.array(S[name]['slope'][::-1]); ok = v > 1e-24; a.semilogy(k[ok][::3], v[ok][::3], m + ':', c=c, label=t, **{**PT, 'ms': 4})
a.set(xlabel='steps back from the end of the text', ylabel=r'length of $\partial L/\partial\mathbf{h}_t$', xlim=(-1, 62), ylim=(1e-24, 1e14)); a.legend(loc="upper right"); save(f, 'back')
# ---- the key and T empty letters
f, a = plt.subplots(figsize=(4.8, 3.2))
for name, m, c, t in (('plain', 'o', O, r'plain, $W$ small at the start'), ('turned', '^', B, r'plain, $W$ a rotation at the start'), ('gated', 's', G, 'with a gate')):
    T = [int(i) for i in R[name]]; v = np.array([[100 * q for q, _ in R[name][str(i)]] for i in T]); a.plot(T, v.mean(1), m + ':', c=c, label=t, **PT); a.vlines(T, v.min(1), v.max(1), color=c, lw=1)
a.axhline(12.5, c='k', ls='--', lw=.9, label='guessing'); a.set(xlabel='empty letters, $T$', ylabel='right answers (%)', xlim=(0, 104), ylim=(0, 109)); a.legend(loc='center right', bbox_to_anchor=(1, .52)); save(f, 'recall')
# ---- how much fits
f, a = plt.subplots(figsize=(4.8, 3.2))
for d, m, c in (('16', 'o', O), ('64', 's', B)): n = [int(i) for i in C[d]]; a.plot(n, [100 * C[d][str(i)]['digit'] for i in n], m + ':', c=c, label=f'$d={d}$', **PT)
a.axhline(10, c='k', ls='--', lw=.9, label='guessing'); a.set(xlabel='digits read, $n$', ylabel='digits said right (%)', xlim=(0, 25), ylim=(0, 109)); a.legend(loc='upper right', bbox_to_anchor=(1, .9)); save(f, 'bag')
