"""figs.py: the figures of the notes of Lecture 15, drawn from the files written by edge.py, find.py, walk.py, price.py, problems.py and Lecture 13's shift test (shift.json).
   python figs.py SIMDIR OUTDIR
Symbols are those of the notes: k, |w^(k)|, rho, M, places moved. Circles and squares are measured, lines are the theory or guides."""
import json, sys, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
SIM, OUT = sys.argv[1], sys.argv[2]; B, O, G, V = '#0b5fa5', '#c4470f', '#17845a', '#7a4fa3'; J = lambda n: json.load(open(f'{SIM}/{n}.json')); E, F, W, P, Q, S = [J(n) for n in ('edge', 'find', 'walk', 'price', 'problems', 'shift')]
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'legend.frameon': False, 'legend.fontsize': 9.5, 'lines.linewidth': 1.4, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
PT = dict(mfc='white', mew=1.2, ms=5)


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


# ---- one picture and its three maps
f, a = plt.subplots(1, 4, figsize=(8.2, 2.3)); d = [E['digit'], E['maps']['side'], E['maps']['down'], E['maps']['blur']]
for x, z, t, c, r in zip(a, d, ('picture $x$', 'upright edges', 'level edges', 'mean of nine'), ('gray', 'RdBu_r', 'RdBu_r', 'gray'), ((0, 1), (-3, 3), (-3, 3), (0, 1))): x.imshow(z, cmap=c, vmin=r[0], vmax=r[1], interpolation='nearest'); x.set_xticks([]); x.set_yticks([]); x.set_title(t, fontsize=11)
save(f, 'maps')
# ---- what a layer does to waves
f, a = plt.subplots(figsize=(4.8, 3.3)); k = np.linspace(0, np.pi, 200)
for n, m, c, t, y in (('diff', 's', O, 'difference of neighbours', 2 * np.sin(k / 2)), ('blur', 'o', B, 'mean of three neighbours', abs(1 + 2 * np.cos(k)) / 3)): d = np.array(Q['3'][n]); a.plot(k, y, c=c); a.plot(d[:, 0], d[:, 1], m, c=c, label=t, **PT)
a.set(xlabel=r'wave number $k$ (radians per point)', ylabel=r'height out / height in, $|\hat w(k)|$', xlim=(-.05, np.pi + .05), ylim=(-.05, 2.35)); a.legend(loc='upper left'); save(f, 'waves')
# ---- the five in the noise
from math import erf
def theory(r, M): v = np.linspace(-8, r + 9, 6001); g = np.array([.5 * (1 + erf(t / 2 ** .5)) for t in v]); return (np.exp(-(v - r) ** 2 / 2) / np.sqrt(2 * np.pi) * g ** (M - 1)).sum() * (v[1] - v[0])
f, a = plt.subplots(figsize=(4.8, 3.4)); r = np.linspace(0, 8.4, 60); d = np.array(F['found']); a.plot(r, [100 * theory(v, F['places']) for v in r], c='k', label='theory, eq. (8)'); a.plot(d[:, 0], 100 * d[:, 1], 'o', c=B, label='measured', **PT); a.axvline(F['wall'], c=V, ls='--', lw=1.1); a.text(F['wall'] + .12, 6, r'$\sqrt{2\,\ln M}$', color=V)
a.set(xlabel=r'signal over noise, $\rho=|\mathbf{w}|/\sigma$', ylabel='found at the right place (%)', xlim=(0, 8.4), ylim=(-3, 104)); a.legend(loc='upper left'); save(f, 'wall')
# ---- moving the digit
f, a = plt.subplots(figsize=(4.8, 3.3)); d, e = np.array(S), np.array(W['place']); a.plot(d[:, 0], 100 * d[:, 1], 's-', c=O, label='network of Lecture 13', **PT); a.plot(e[e[:, 0] >= 0, 0], 100 * e[e[:, 0] >= 0, 1], 'o-', c=G, label='walking network', **PT); a.set(xlabel='digit moved by (points)', ylabel='test error (%)', xlim=(-.3, 8.3), ylim=(-3, 100)); a.legend(loc='center right'); save(f, 'moved')
# ---- pulled apart
f, a = plt.subplots(figsize=(4.8, 3.1)); d = np.array(P['halves']); a.plot(d[:, 0], 100 * d[:, 1], 'o-', c=V, **PT); a.set(xlabel='gap between the two halves (points)', ylabel='test error (%)', xlim=(-.6, 16.6), ylim=(0, 14)); save(f, 'halves')
