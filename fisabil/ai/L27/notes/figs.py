"""figs.py: the figures of the notes of Lecture 27, drawn from sim.json (sim/pack.py, which reads sim/fit.py and sim/law.py).
   python figs.py SIM.json OUTDIR
Symbols are those of the notes: C (compute of one training, FLOP), N (weights), D (letters read), \\mathcal L (surprise on unseen text at the end of training, bits per letter),
N_opt, D_opt (vertex of the valley of one budget), a (N_opt ~ C^a), alpha, beta (exponents of the surface L = E + A/N^alpha + B/D^beta),
q_agr (share of right ة agreements), q_copy (share of right letters in the second copy of a random string), rho_S (Spearman rank correlation over the finished trainings)."""
import json, sys, math, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
S, OUT = json.load(open(sys.argv[1], encoding='utf-8')), sys.argv[2]
COL = {'1e14': '#0b5fa5', '3e14': '#17845a', '1e15': '#c4470f', '3e15': '#7b3fa0'}; GR = '#7d8b93'
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in',
                     'xtick.top': True, 'ytick.right': True, 'xtick.minor.visible': True, 'ytick.minor.visible': True, 'legend.frameon': False, 'legend.fontsize': 9, 'lines.linewidth': 1.4,
                     'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)
def tag(a, s, x=.015, y=.96): a.text(x, y, s, transform=a.transAxes, ha='left', va='top', fontsize=11, fontweight='bold')
def sci(c): m, e = ('%.0e' % c).split('e'); return r'%s\times10^{%d}' % (m, int(e))
Bd, L3, Lb = S['budgets'], S['law'], S['law_big']; surf = lambda N, D, L: L['E'] + L['A'] / N ** L['alpha'] + L['B'] / D ** L['beta']
# ---- the valleys: approach 2 (parabola through the points) and approach 3 (the surface) on the same axes
f, a = plt.subplots(figsize=(5.2, 4.0))
for k in ('1e14', '3e14', '1e15'):
    b = Bd[k]; C = b['C']; x = np.log10(b['N']); xx = np.linspace(x.min() - .1, x.max() + .1, 200); c = COL[k]
    a.plot(10 ** xx, np.polyval(b['par'], xx), c=c, lw=1.3)
    a.plot(10 ** xx, surf(10 ** xx, C / (6 * 10 ** xx), L3), c=c, lw=1, ls='--')
    a.plot(b['N'], b['val'], 'o', c=c, mfc='white', mew=1.2, ms=5, label=r'$C=%s$' % sci(C))
    a.plot(b['N_opt'], b['L_opt'], 'D', c=c, ms=6)
b = Bd['3e15']; a.plot(b['N'], b['val'], 'o', c=COL['3e15'], ms=5, label=r'$C=%s$ (finished)' % sci(b['C']))
cut = [t for t in S['tests'] if not t['done']]; a.plot([t['N'] for t in cut], [t['val'] for t in cut], 'o', c=COL['3e15'], mfc='white', mew=1, ms=5, alpha=.6, label=r'$C=%s$ (stopped early)' % sci(b['C']))
a.plot([], [], c='k', lw=1.3, label=r'parabola in $\log_{10}N$ (approach 2)'); a.plot([], [], c='k', lw=1, ls='--', label=r'surface $\mathcal{L}(N,D)$ (approach 3)'); a.plot([], [], 'D', c='k', ms=5, label=r'vertex $(N_{\rm opt},\mathcal{L}_{\min})$')
a.set(xscale='log', xlabel=r'weights $N$', ylabel=r'$\mathcal{L}$ (bits per letter)', ylim=(1.85, 3.25)); a.legend(loc='upper center', bbox_to_anchor=(.5, -.15), fontsize=8.3, ncol=2)
save(f, 'valleys')
# ---- the frontier: (a) N_opt against C with three slopes; (b) letters per weight at the vertex
f, (a1, a2) = plt.subplots(2, 1, figsize=(5.2, 6.2), sharex=True, gridspec_kw=dict(hspace=.08))
ks = ['1e14', '3e14', '1e15']; C = np.array([Bd[k]['C'] for k in ks]); No = np.array([Bd[k]['N_opt'] for k in ks]); se = np.array(S['slope']['vertex_se'])
a1.errorbar(C, No, yerr=[No - No / 10 ** se, No * 10 ** se - No], fmt='D', c='k', ms=5, capsize=3, lw=1, label=r'vertices $N_{\rm opt}$ (error from leaving one training out)')
cc = np.logspace(13.8, 15.2, 50); fa = S['fits']; a1.plot(cc, 10 ** (fa['a0'] + fa['a'] * np.log10(cc)), c=COL['1e14'], label=r'line through all three: $a=%.2f$' % fa['a'])
ab = Lb['a']; a1.plot(cc, No[2] * (cc / C[2]) ** ab, c=COL['1e15'], ls='--', label=r'surface without $C=10^{14}$: $a=%.2f$' % ab)
a1.plot(cc, No[2] * (cc / C[2]) ** .5, c=GR, ls=':', label=r'Hoffmann et al.: $a=0.50$')
a1.set(xscale='log', yscale='log', ylabel=r'$N_{\rm opt}$ (weights)', ylim=(1.5e5, 6e6)); a1.legend(loc='upper left', fontsize=8.3); tag(a1, '(a)', x=.92, y=.08)
DN = np.array([Bd[k]['D_over_N'] for k in ks]); a2.plot(C, DN, 'D-', c='k', ms=5, lw=1, label=r'$D_{\rm opt}/N_{\rm opt}$ at our vertices')
a2.axhline(1.4e12 / 70e9, c=GR, ls=':', label=r'Hoffmann et al. (Chinchilla): $D/N=20$')
for x, y in zip(C, DN): a2.annotate('%.0f' % y, (x, y), textcoords='offset points', xytext=(6, 4), fontsize=9)
a2.set(xscale='log', yscale='log', ylim=(10, 150), xlabel=r'compute $C$ (FLOP)', ylabel=r'$D_{\rm opt}/N_{\rm opt}$ (letters per weight)'); a2.legend(loc='upper right', fontsize=8.3); tag(a2, '(b)', x=.015, y=.08)
save(f, 'frontier')
# ---- abilities against the surprise
f, (a1, a2) = plt.subplots(2, 1, figsize=(5.2, 5.6), sharex=True, gridspec_kw=dict(hspace=.08))
for t in S['tests']:
    k = t['name'].split('_')[0][1:]; kw = dict(c=COL[k], ms=5, mew=1.1, mfc=COL[k] if t['done'] else 'white')
    a1.plot(t['val'], t['agree'], 'o', **kw); a2.plot(t['val'], t['copy'], 'o', **kw)
for k in ('1e14', '3e14', '1e15', '3e15'): a1.plot([], [], 'o', c=COL[k], ms=5, label=r'$C=%s$' % sci(float(k)))
a1.plot([], [], 'o', c='k', mfc='white', ms=5, label='stopped early')
a1.axhline(.5, c=GR, ls=':', label='chance: 1/2'); a1.set(ylabel=r'$q_{\rm agr}$', ylim=(.3, 1.04)); a1.legend(loc='lower right', bbox_to_anchor=(1, .26), fontsize=8.3, ncol=2); tag(a1, '(a)', x=.015)
a2.axhline(S['copy_chance'], c=GR, ls=':', label='chance: 1/36'); a2.set(ylabel=r'$q_{\rm copy}$', xlabel=r'$\mathcal{L}$ at the end of training (bits per letter)', ylim=(-.01, .2)); a2.legend(loc='upper right', fontsize=8.3); tag(a2, '(b)', x=.015)
R = S['ranks']
a1.text(.015, .85, r'$\rho_S(q_{\rm agr},-\mathcal{L})=%.2f$' '\n' r'$\rho_S(q_{\rm agr},N)=%.2f$' % (R['agree_L'], R['agree_N']), transform=a1.transAxes, ha='left', va='top', fontsize=9)
a2.text(.015, .85, r'$\rho_S(q_{\rm copy},-\mathcal{L})=%.2f$' '\n' r'$\rho_S(q_{\rm copy},N)=%.2f$' % (R['copy_L'], R['copy_N']), transform=a2.transAxes, ha='left', va='top', fontsize=9)
a2.invert_xaxis()
save(f, 'abilities')
print('figures written to', OUT)
