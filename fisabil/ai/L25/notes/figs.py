"""figs.py: the figures of the notes of Lecture 25, drawn from sim.json (sim/pack.py, which reads sim/sample.py, sim/dist.py, sim/puzzle.py, sim/coin.py).
   python figs.py SIM.json OUTDIR
Symbols are those of the notes: tau (temperature), \\mathcal L(tau) (surprise of the real next letter on unseen text, bits per letter), H(tau) (entropy of p_tau, bits),
K (number of heads in N = 100 tosses of a coin with heads probability q = 0.6), w (share of real words), rho (share of repeated 12-letter strings), k (top-k), p (top-p)."""
import json, sys, math, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
S, OUT = json.load(open(sys.argv[1], encoding='utf-8')), sys.argv[2]; B, O, G, P, GR = '#0b5fa5', '#c4470f', '#17845a', '#7b3fa0', '#7d8b93'
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in',
                     'xtick.top': True, 'ytick.right': True, 'xtick.minor.visible': True, 'ytick.minor.visible': True, 'legend.frameon': False, 'legend.fontsize': 9, 'lines.linewidth': 1.4,
                     'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
PT = dict(mfc='white', mew=1.2, ms=5)
def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)
def tag(a, s, x=.015, y=.96): a.text(x, y, s, transform=a.transAxes, ha='left', va='top', fontsize=11, fontweight='bold')
W, R = S['ways'], S['real']
# ---- temperature: (a) surprise on unseen text and entropy against tau; (b) what the writing looks like against tau
t = np.array(S['taus'], float); Lc = np.array([S['cross'][str(x)] if str(x) in S['cross'] else S['cross'][repr(x)] for x in S['taus']]); H = np.array([S['H'][str(x)] for x in S['taus']])
f, (a1, a2) = plt.subplots(2, 1, figsize=(5.2, 5.8), sharex=True, gridspec_kw=dict(hspace=.08))
a1.plot(t, Lc, c=B, marker='o', **PT, label=r'$\mathcal{L}(\tau)$: surprise of the real next letter')
a1.plot(t, H, c=O, marker='s', **PT, label=r'$H(\tau)$: entropy of $p_\tau$')
i = int(np.argmin(Lc)); a1.annotate(r'minimum at $\tau=%g$' % t[i], xy=(t[i], Lc[i]), xytext=(t[i] * 1.25, Lc[i] - .85), fontsize=9, arrowprops=dict(arrowstyle='->', lw=.8))
a1.set(xscale='log', ylabel='bits per letter', ylim=(0, 5)); a1.legend(loc='upper left', bbox_to_anchor=(.07, 1)); tag(a1, '(a)')
TW = [k for k in W if k.startswith('tau ') and k != 'tau 0']; tw = np.array([float(k[4:]) for k in TW])
a2.plot(tw, [W[k]['words'] for k in TW], c=G, marker='o', **PT, label=r'$w$: share of real words')
a2.plot(tw, [W[k]['repeat'] for k in TW], c=P, marker='^', **PT, label=r'$\rho$: share of repeated strings')
a2.axhline(R['words'], c=G, ls='--', lw=.9); a2.axhline(R['repeat'], c=P, ls='--', lw=.9)
a2.text(2.9, R['words'] + .02, 'real text', color=G, fontsize=8.5, ha='right', va='bottom'); a2.text(2.9, R['repeat'] + .02, 'real text', color=P, fontsize=8.5, ha='right', va='bottom')
a2.set(xscale='log', xlabel=r'temperature $\tau$', ylabel='share of the writing', ylim=(-.03, 1.12), xlim=(.26, 3.4)); a2.set_xticks([.3, .5, 1, 2, 3], ['0.3', '0.5', '1', '2', '3'])
a2.xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter()); a2.legend(loc='center left', bbox_to_anchor=(.0, .62)); tag(a2, '(b)')
save(f, 'temperature')
# ---- the coin: (a) one sequence and the number of sequences with K heads; (b) their product, the chance of K heads
C = S['coin']; N, p = C['N'], C['p']; K = np.arange(N + 1)
lc = np.array([math.lgamma(N + 1) - math.lgamma(k + 1) - math.lgamma(N - k + 1) for k in K]) / math.log(10); lo = (K * math.log10(p) + (N - K) * math.log10(1 - p))
f, (a1, a2) = plt.subplots(2, 1, figsize=(5.2, 5.6), sharex=True, gridspec_kw=dict(hspace=.08))
a1.plot(K, lo, c=O, label=r'one sequence: $q^K(1-q)^{N-K}$'); a1.plot(K, lc, c=B, ls='--', label=r'number of sequences: $\binom{N}{K}$')
a1.plot(N, lo[-1], 'o', c=O, **PT); a1.annotate('all heads:\nthe most likely sequence', xy=(N, lo[-1]), xytext=(78, -12), fontsize=8.5, ha='center', arrowprops=dict(arrowstyle='->', lw=.8))
a1.set(ylabel=r'$\log_{10}$ of the number', ylim=(-42, 34)); a1.legend(loc='center left', bbox_to_anchor=(0, .6), fontsize=8.5); tag(a1, '(a)', x=.9)
d = np.array(C['dist']); band = (K >= 55) & (K <= 65)
a2.bar(K[band], d[band], 1, color=B, alpha=.35, lw=0, label=r'$55\leq K\leq 65$: %.2f of all runs' % C['band_55_65'])
a2.plot(K, d, c=B, marker='.', ms=3, lw=1, label=r'$P(K)=\binom{N}{K}q^K(1-q)^{N-K}$')
a2.plot(N, d[-1], 'o', c=O, **PT); m, e = ('%.1e' % C['all_heads']).split('e'); a2.annotate(r'$P(K=N)=q^N=%s\times10^{%d}$' % (m, int(e)), xy=(N, d[-1]), xytext=(56, 1e-17), fontsize=8.5, arrowprops=dict(arrowstyle='->', lw=.8))
a2.set(yscale='log', ylim=(1e-26, 1), xlabel=r'number of heads $K$ in $N=100$ tosses, $q=0.6$', ylabel=r'$P(K)$', xlim=(20, 101)); a2.legend(loc='lower left', fontsize=8.5); tag(a2, '(b)', x=.9)
save(f, 'coin')
# ---- every way of choosing on one plane: repetition against real words
f, a = plt.subplots(figsize=(5.2, 4.2))
rr = lambda v: max(v, 3e-4)                                       # strings never repeated are drawn on the lower edge
TT = ['tau 0'] + TW; a.plot([rr(W[k]['repeat']) for k in TT], [W[k]['words'] for k in TT], c=GR, lw=1, marker='o', ms=4, mfc='white', mec=GR, label=r'temperature $\tau$ from 0 to 3')
LB = {'tau 0': (.62, .915), 'tau 0.5': (.095, .935), 'tau 1': (1.3e-3, .855), 'tau 2': (4.2e-4, .335), 'tau 3': (4.2e-4, .16)}
for k, (x, y) in LB.items(): a.text(x, y, r'$\tau=%s$' % k[4:], fontsize=8.5, va='center', color='#4a565c')
for k, m, c, lab, (x, y) in (('top-k 3', 's', O, '$k=3$', (.024, 1.005)), ('top-k 10', 's', O, '$k=10$', (.0068, .885)), ('top-p 0.5', 'D', B, '$p=0.5$', (.2, 1.005)), ('top-p 0.9', 'D', B, '$p=0.9$', (.0032, 1.0))):
    a.plot(rr(W[k]['repeat']), W[k]['words'], m, c=c, ms=6.5, mfc=c if '0.9' in k or '10' in k else 'white', mew=1.3); a.text(x, y, lab, color=c, fontsize=9, va='center')
a.plot(R['repeat'], R['words'], '*', c='k', ms=12); a.text(.04, .912, 'real text', fontsize=9, va='center')
a.plot([], [], 's', c=O, mfc='white', label='top-$k$'); a.plot([], [], 'D', c=B, mfc='white', label='top-$p$ (nucleus)')
a.set(xscale='log', xlim=(2e-4, 1.6), ylim=(.1, 1.04), xlabel=r'$\rho$: share of 12-letter strings already written', ylabel=r'$w$: share of real words'); a.legend(loc='lower right', fontsize=8.5)
save(f, 'ways')
print('figures: temperature, coin, ways')
