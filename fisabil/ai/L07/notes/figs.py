"""figs.py: the figures of the notes of Lecture 7, drawn from the tables in sim/data.py and the files written by fit.py and trust.py.
   python figs.py SIMDIR OUTDIR
Symbols are those of the notes: r, v, w. Points are data, lines are fits."""
import json, os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../sim'))
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from data import *
SIM, OUT = sys.argv[1], sys.argv[2]; B, O, G, K = '#0b5fa5', '#c4470f', '#17845a', '#222222'; J = lambda n: json.load(open(f'{SIM}/{n}.json')); F, S = J('fit'), J('trust')
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'legend.frameon': False, 'legend.fontsize': 9.5, 'lines.linewidth': 1.6, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
PT = dict(mfc='white', mew=1.2, ms=5.5)


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


# ---- hub: Hubble's table and the two lines
f, a = plt.subplots(figsize=(4.6, 3.5)); x = np.array([0, 2.2]); w, b, s = F['line']['w'], F['line']['b'], F['swapped']
a.plot(x, w * x + b, c=O, label=r'$\hat v=w\,r+b$, $w=454$'); a.plot(x, s * (x - r.mean()) + v.mean(), c='#7a4fa3', ls='--', label=r'$\hat r$ from $v$, slope 728'); a.plot(r, v, 'o', c=B, label='24 nebulae (1929)', **PT); a.plot(r.mean(), v.mean(), 'D', c=G, ms=7, label=r'centre $(\bar r,\bar v)$')
a.set(xlabel='distance $r$ (Mpc)', ylabel='velocity $v$ (km/s)', xlim=(0, 2.2), ylim=(-400, 1500)); a.legend(loc='upper left'); save(f, 'hub')
# ---- boot: the slope in 20000 drawings
f, a = plt.subplots(figsize=(4.6, 3.2)); e = np.array(S['bins']); h = np.array(S['hist']) / S['N'] * 100; a.axvspan(S['w5'], S['w95'], color=O, alpha=.14, lw=0, label='90 of every 100'); a.stairs(h, e, color=B, lw=1.6, label='drawings'); a.axvline(w, c=O, label='$w$ of the table')
a.set(xlabel='slope $w$ (km/s per Mpc)', ylabel='share of the drawings (%)', xlim=(150, 800), ylim=(0, 20)); a.legend(loc='upper right'); save(f, 'boot')
# ---- sn: the table of 2001
f, a = plt.subplots(figsize=(4.6, 3.5)); x = np.array([0, 500]); a.plot(x, F['sn']['origin'] * x / 1e4, c=O, label=r'$\hat v=w\,r$, $w=71$'); a.plot(D, V / 1e4, 'o', c=B, label='36 supernovae (2001)', **PT); a.plot([1], [.04], 's', c=G, ms=7, clip_on=False, zorder=5, label="all of Hubble's plot")
a.set(xlabel='distance $r$ (Mpc)', ylabel=r'velocity $v$ ($10^4$ km/s)', xlim=(0, 500), ylim=(0, 3.6)); a.legend(loc='upper left'); save(f, 'sn')
