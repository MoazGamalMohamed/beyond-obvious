"""figs.py: the figures of the notes of Lecture 13, drawn from the files written by read.py, batch.py, inside.py, fool.py and trust.py.
   python figs.py SIMDIR OUTDIR
Symbols are those of the notes: B, sigma_g, |grad L|, eta, epsilon. Circles and squares are measured, lines are formulas or guides."""
import json, sys, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
SIM, OUT = sys.argv[1], sys.argv[2]; B, O, G, V = '#0b5fa5', '#c4470f', '#17845a', '#7a4fa3'; J = lambda n: json.load(open(f'{SIM}/{n}.json')); R, Q, I, F = J('read'), J('batch'), J('inside'), J('fool'); K, C = J('maps'), J('trust')
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'legend.frameon': False, 'legend.fontsize': 9.5, 'lines.linewidth': 1.4, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
PT = dict(mfc='white', mew=1.2, ms=5.5); NL, SF = matplotlib.ticker.NullFormatter(), matplotlib.ticker.ScalarFormatter


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


# ---- noise of the slope against the number of pictures
f, a = plt.subplots(figsize=(4.8, 3.3)); N = np.array(Q['noise']); c = np.exp(np.mean(np.log(N[:, 1] * np.sqrt(N[:, 0])))); x = np.array([7, 4500]); a.loglog(x, c / np.sqrt(x), c=O, label=r'$\sigma_g/(\sqrt{B}\,|\nabla L|)$'); a.loglog(N[:, 0], N[:, 1], 'o', c=B, label='measured, 40 lots each', **PT)
a.set(xlabel=r'number of pictures $B$', ylabel=r'$|\mathbf{g}_B-\nabla L|\,/\,|\nabla L|$ (rms)', xlim=x, ylim=(.08, 4)); a.legend(loc='lower left'); save(f, 'noise'); print('sigma_g / |grad L| =', c)
# ---- error against the pictures read
f, a = plt.subplots(figsize=(4.8, 3.3))
for k, m, co, l in (('50000', 's-', O, r'$B=50000$ (all)'), ('1000', '^-', V, r'$B=1000$'), ('100', 'o-', B, r'$B=100$')): D = np.array(Q['seen'][k]); a.loglog(D[:, 0], 100 * D[:, 1], m, c=co, label=l, **PT)
a.set(xlabel='pictures read', ylabel='validation error (%)', xlim=(7e2, 5e6), ylim=(1, 100)); a.yaxis.set_major_formatter(lambda v, _: f'{v:g}'); a.legend(loc='upper right'); save(f, 'race')
# ---- twenty epochs
f, a = plt.subplots(figsize=(4.8, 3.3)); D = np.array(R['passes']); a.plot(D[:, 0], 100 * D[:, 2], 's-', c=O, label='validation', **PT); a.plot(D[:, 0], 100 * D[:, 1], 'o-', c=B, label='training', **PT); k = D[:, 2].argmin(); a.axvline(D[k, 0], c=G, ls=':', lw=1.2); a.text(D[k, 0] + .3, 2.6, 'chosen', color=G, fontsize=10); a.set(xlabel='epoch', ylabel='error (%)', xlim=(0, 21), ylim=(0, 3.6)); a.set_xticks([0, 5, 10, 15, 20]); a.legend(loc='upper right'); save(f, 'epochs')
# ---- three neurons: what each learned, and its mean answer to each digit
f, ax = plt.subplots(2, 3, figsize=(6.2, 3.9), gridspec_kw=dict(height_ratios=[2.1, 1], hspace=.12, wspace=.12)); cm = matplotlib.colors.LinearSegmentedColormap.from_list('x', ['#0b5fa5', '#ffffff', '#c4470f'])
for j, (n, t) in enumerate(zip(K, 'abc')):
    w = np.array(n['learnt']).reshape(28, 28); w = w / np.abs(w).max(); p = ax[0, j]; im = p.imshow(w, cmap=cm, vmin=-1, vmax=1); p.set_xticks([]); p.set_yticks([]); p.minorticks_off(); p.set_title(f'({t}) neuron {n["k"]}', fontsize=10.5)
    p = ax[1, j]; p.bar(range(10), n['mean'], color=[O if v > .99 else '#9fb3c4' for v in n['mean']], width=.72); p.set(ylim=(0, 1.15), xticks=range(10), xlabel='digit'); p.xaxis.set_minor_locator(matplotlib.ticker.NullLocator()); p.tick_params(axis='x', top=False, length=0)
    if j: p.set_yticklabels([])
    else: p.set_ylabel('mean answer')
cb = f.colorbar(im, ax=ax[0, :], fraction=.02, pad=.015); cb.set_ticks([-1, 0, 1]); cb.set_label(r'$W-W_0$ (scaled)', fontsize=9.5); f.canvas.draw()
for j in range(3): u, d = ax[0, j].get_position(), ax[1, j].get_position(); ax[1, j].set_position([u.x0, d.y0, u.width, d.height])
save(f, 'neurons')
# ---- neurons cut out
f, a = plt.subplots(figsize=(4.8, 3.3)); D = np.array(I['cut']); a.fill_between(D[:, 0], 100 * D[:, 2], 100 * D[:, 3], color=B, alpha=.16, lw=0, label='smallest to largest of 20 lots'); a.plot(D[:, 0], 100 * D[:, 1], 'o-', c=B, label='mean', **PT); a.set(xlabel='hidden neurons cut out (of 128)', ylabel='test error (%)', xlim=(0, 124), ylim=(0, 90)); a.legend(loc='upper left'); save(f, 'cut')
# ---- on purpose and by lot
f, a = plt.subplots(figsize=(4.8, 3.3)); D = np.array(F['small']); a.plot(D[:, 0], 100 * D[:, 1], 's-', c=O, label='on purpose', **PT); a.plot(D[:, 0], 100 * D[:, 2], 'o-', c=B, label='by lot', **PT); a.set(xlabel=r'change of every dot, $\epsilon$', ylabel='test error (%)', xlim=(0, .31), ylim=(0, 104)); a.legend(loc='center right'); save(f, 'fool')
# ---- moved digits
f, a = plt.subplots(figsize=(4.8, 3.3)); D, M = np.array(F['shift']), np.array(R['moved']); a.plot(D[:, 0], 100 * D[:, 1], 's-', c=O, label='trained on still digits', **PT); a.plot(M[:, 0], 100 * M[:, 1], 'o-', c=B, label=r'trained on digits moved by up to $\pm2$', **PT); a.set(xlabel='digit moved by (dots)', ylabel='test error (%)', xlim=(-.15, 6.2), ylim=(0, 100)); a.legend(loc='upper left', fontsize=9); save(f, 'shift')
# ---- the right to be silent
f, a = plt.subplots(figsize=(4.8, 3.3)); D = np.array(F['refuse']); a.plot(100 * (1 - D[:, 1]), 100 * D[:, 2], 'o-', c=B, **PT); [a.annotate(f'{t:g}', (100 * (1 - x), 100 * e), textcoords='offset points', xytext=(7, 4), fontsize=9.5) for t, x, e in D if t in (0, .8, .95, .99, .999)]; a.set(xlabel='pictures given to a person (%)', ylabel='error on the rest (%)', xlim=(-1, 36), ylim=(0, 2.2)); save(f, 'silent')
# ---- the confusion matrix
f, a = plt.subplots(figsize=(5.2, 5.0)); M = np.array(R['table']); I = np.ones((10, 10, 3))
for r in range(10):
    for c in range(10): v = M[r, c]; I[r, c] = 1 - (.45 if r == c else min(.85, .1 + v / 20) if v else 0) * (1 - np.array(matplotlib.colors.to_rgb(G if r == c else O))); v and a.text(c, r, v, ha='center', va='center', fontsize=9.5)
a.imshow(I); a.set(xlabel='answer of the network', ylabel='digit that was written', xticks=range(10), yticks=range(10)); a.minorticks_off(); a.tick_params(length=0); save(f, 'confusion')
# ---- is its confidence honest, before and after one temperature
f, a = plt.subplots(figsize=(4.8, 3.6)); a.plot([.35, 1.02], [.35, 1.02], '--', c='#7d8b95', lw=1.1)
for k, m, co, l in (('before', 's', O, r'$T=1$'), ('after', 'o', B, r'$T=%.1f$' % C['T'])): D = np.array(C[k]); a.errorbar(D[:, 0], D[:, 1], np.sqrt(D[:, 1] * (1 - D[:, 1]) / D[:, 2]), fmt=m, c=co, label=l, capsize=2.5, elinewidth=1, **PT)
a.set(xlabel='confidence (largest probability)', ylabel='share of right answers', xlim=(.35, 1.02), ylim=(.3, 1.04)); a.legend(loc='upper left'); save(f, 'trust')
# ---- confidence and right answers after every epoch
f, a = plt.subplots(figsize=(4.8, 3.3)); D = np.array(C['growth']); a.plot(D[:, 0], 100 * D[:, 2], 'o-', c=B, label='mean confidence', **PT); a.plot(D[:, 0], 100 * D[:, 3], 's-', c=O, label='right answers', **PT); k = np.array(R['passes'])[:, 2].argmin(); a.axvline(D[k, 0], c=G, ls=':', lw=1.2); a.text(D[k, 0] + .3, 99.12, 'chosen', color=G, fontsize=10); a.set(xlabel='epoch', ylabel='validation pictures (%)', xlim=(0, 21), ylim=(94.6, 99.4)); a.set_xticks([0, 5, 10, 15, 20]); a.legend(loc='lower right'); save(f, 'louder')
