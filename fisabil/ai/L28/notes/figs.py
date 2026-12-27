"""figs.py: the figures of the notes of Lecture 28, drawn from the files written by sim/calib.py, sim/facts.py and sim/align.py.
   python figs.py RESULTS OUTDIR
Symbols are those of the notes: c (confidence), a (accuracy), tau (temperature), t' (answer threshold), t (grading threshold), r (true reward),
r_hat (reward model), beta (strength of the rope), KL(pi_beta || pi_ref) (distance from the old model)."""
import json, os, sys, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
SIM, OUT = sys.argv[1], sys.argv[2]; B, O, G, P, GR = '#0b5fa5', '#c4470f', '#17845a', '#7b3fa0', '#7d8b93'; J = lambda n: json.load(open(f'{SIM}/{n}.json'))
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'legend.frameon': False, 'legend.fontsize': 9, 'lines.linewidth': 1.4, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
PT = dict(mfc='white', mew=1.2, ms=5)
def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)
made = []
# ---- calibration of the Lecture 24 model at three temperatures (sim/calib.py)
C = J('calib'); f, a = plt.subplots(figsize=(4.2, 4.0)); a.plot([0, 1], [0, 1], ls='--', c=GR, lw=1, label='perfect calibration')
for tau, c, m in (('0.5', O, 's'), ('1.0', B, 'o'), ('2.0', G, '^')):
    rows = [u for u in C[tau]['rows'] if u['n'] >= 30]
    a.plot([u['conf'] for u in rows], [u['acc'] for u in rows], marker=m, c=c, **PT, label=rf"$\tau={float(tau):g}$, ECE $={C[tau]['ece']:.2f}$")
a.set(xlabel=r'confidence $\bar c_b$', ylabel=r'accuracy $\bar a_b$', xlim=(0, 1), ylim=(0, 1), aspect='equal'); a.legend(loc='lower right'); save(f, 'calib'); made.append('calib')
# ---- arbitrary facts: error by how often the person was in the text, and the grading curves (sim/facts.py)
if os.path.exists(f'{SIM}/facts.json'):
    F = J('facts'); keys = [k for k in ('0', '1', '2', '3+') if k in F['by_count']]; x = np.arange(len(keys))
    f, a = plt.subplots(figsize=(4.6, 3.3)); err = [F['by_count'][k]['error'] for k in keys]; share = [F['by_count'][k]['share'] for k in keys]
    a.bar(x - .19, err, .36, color=B, label='error rate'); a.bar(x + .19, share, .36, color='white', edgecolor=O, hatch='///', lw=1, label='share of questions')
    a.axhline(11 / 12, ls=':', c=GR, lw=1.1); a.text(len(keys) - .5, 11 / 12 + .02, 'guessing among 12 months', ha='right', fontsize=8.5, color=GR)
    lab = lambda e: '0' if e == 0 else (f'{e:.2f}' if e >= .01 else f'{e:.3f}')
    for i, e in enumerate(err): a.text(i - .19, e - .06 if e > .5 else e + .015, lab(e), ha='center', fontsize=8.5, color='white' if e > .5 else B)
    a.set_xticks(x, keys); a.xaxis.set_minor_locator(matplotlib.ticker.NullLocator()); a.set(xlabel='times the person is mentioned in the text', ylabel='fraction', ylim=(0, 1.08), xlim=(-.6, len(keys) - .4)); a.legend(loc='upper center', bbox_to_anchor=(.5, .86)); save(f, 'facts'); made.append('facts')
    g = F['grading']; t = np.array(g['t']); f, a = plt.subplots(figsize=(4.6, 3.3))
    for y, c, lab, best in ((g['binary'], B, 'binary grading', g['best_binary_t']), (g['penalized'], O, rf"grading with threshold $t={g['t0']:g}$", g['best_penalized_t'])):
        y = np.array(y); a.plot(t, y, c=c, label=lab); i = int(np.argmin(abs(t - best))); a.plot(t[i], y[i], 'o', c=c, **PT)
    a.plot(t, g['answered'], ls='--', c=GR, lw=1.1, label="share answered")
    a.set(xlabel=r"answer threshold $t^{\prime}$", ylabel='average score, share answered', xlim=(0, 1), ylim=(.6, 1.03)); a.legend(loc='center left', bbox_to_anchor=(0, .5)); save(f, 'grade'); made.append('grade')
# ---- Goodhart: true reward and the reward model's own score against the distance from the old model (sim/align.py)
Q = J('align')['overopt']; ref = Q['ref']['true']; f, a = plt.subplots(figsize=(4.8, 3.5))
a.plot(Q['ideal']['kl'], Q['ideal']['true'], c=GR, lw=4.5, alpha=.45, label=r'$\hat r=r$ (knows the truth)')
for m, c in (('A', O), ('B', B)):
    R = Q['models'][m]['1000']; kl, tr, se, px = (np.array(R[k]) for k in ('kl', 'true', 'true_se', 'proxy'))
    a.fill_between(kl, tr - se, tr + se, color=c, alpha=.25, lw=0); a.plot(kl, tr, c=c, label=rf'true $\mathbb{{E}}_{{\pi_\beta}}[r]$, model {m}')
    a.plot(kl, px + ref, ls=':', c=c, lw=1.6, label=rf'estimator $\mathbb{{E}}_{{\pi_\beta}}[\hat r]$, model {m}')
    if m == 'A': a.plot(R['peak']['kl'], R['peak']['true'], 'o', c=c, **PT)
a.axhline(ref, ls='-.', c=GR, lw=.9); a.text(9.9, ref + .12, r'$\mathbb{E}_{\pi_{\mathrm{ref}}}[r]$', ha='right', fontsize=9, color=GR)
a.set(xlabel=r'$\mathrm{KL}(\pi_\beta\,\|\,\pi_{\mathrm{ref}})$', ylabel='reward', xlim=(0, 10.5), ylim=(-2.4, 5.6)); a.legend(loc='lower left', fontsize=8.3); save(f, 'goodhart'); made.append('goodhart')
print('figures:', *made)
