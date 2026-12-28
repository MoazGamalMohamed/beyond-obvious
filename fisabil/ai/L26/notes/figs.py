"""figs.py: the figures of the notes of Lecture 26, drawn from sim.json (sim/pack.py, which reads sim/tune.py and sim/spring.py).
   python figs.py SIM.json OUTDIR
Symbols are those of the notes: k (solved examples in the prompt), n (lessons), r (rank), \\mathcal L (surprise, bits per letter), \\Delta (displacement of the weights),
H (curvature of the old loss), K (curvature of the new loss), \\Delta_n (bottom of the new loss), \\Delta^* (balance), \\log_2 V (blind guessing among V = 38 symbols)."""
import json, sys, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
S, OUT = json.load(open(sys.argv[1])), sys.argv[2]; B, O, G, P, GR = '#0b5fa5', '#c4470f', '#17845a', '#7b3fa0', '#7d8b93'
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in',
                     'xtick.top': True, 'ytick.right': True, 'xtick.minor.visible': True, 'ytick.minor.visible': True, 'legend.frameon': False, 'legend.fontsize': 9, 'lines.linewidth': 1.4,
                     'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
PT = dict(mfc='white', mew=1.2, ms=5)
def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)
def tag(a, s, x=.012): a.text(x, .96, s, transform=a.transAxes, ha='left', va='top', fontsize=11, fontweight='bold')
W = S['ways']
ORDER = [('ask 3', 'prompt only\n$k=0,1,3$'), ('full', 'full'), ('all', 'all letters'), ('mix', 'replay'), ('lora 1', 'LoRA\n$r=1$'), ('lora 4', 'LoRA\n$r=4$'),
         ('lora 16', 'LoRA\n$r=16$'), ('few 30', 'full\n$n=30$'), ('few 300', 'full\n$n=300$')]
assert all(W[k]['test'] == 0 and W[k]['made'] == 0 for k in ('ask 0', 'ask 1', 'ask 3'))
# ---- the ways: right answers (a) and forgetting (b), one column, shared ways
x = np.arange(len(ORDER)); f, (a1, a2) = plt.subplots(2, 1, figsize=(6.4, 5.6), sharex=True, gridspec_kw=dict(hspace=.08))
te = [W[k]['test'] for k, _ in ORDER]; ma = [W[k]['made'] / 24 for k, _ in ORDER]
a1.bar(x - .19, te, .36, color=B, label='hidden real nouns (200 per training set)'); a1.bar(x + .19, ma, .36, color='white', edgecolor=O, hatch='///', lw=1, label='invented words (24 questions)')
for i, (t, m) in enumerate(zip(te, ma)):
    if t > 0: a1.text(i - .19, t + .015, f'{t:.2f}', ha='center', fontsize=7.5, color=B, rotation=90, va='bottom')
    if m > 0: a1.text(i + .19, m + .015, f"{W[ORDER[i][0]]['made']}", ha='center', fontsize=7.5, color=O, va='bottom')
a1.text(0, .02, '0      0', ha='center', fontsize=8, color='k', va='bottom'); a1.set(ylabel='fraction right', ylim=(0, 1.32)); a1.set_yticks([0, .25, .5, .75, 1]); a1.legend(loc='upper left', bbox_to_anchor=(.08, 1.0), ncol=2, fontsize=8.5); tag(a1, '(a)')
bi = [W[k]['bits'] for k, _ in ORDER]; a2.bar(x, bi, .5, color=[GR, P, P, G, B, B, B, P, P])
a2.axhline(S['base_bits'], ls='--', c='k', lw=1, label=rf"before fine-tuning: $\mathcal{{L}}={S['base_bits']:.2f}$")
a2.axhline(S['blind'], ls=':', c=O, lw=1.2, label=rf"blind guessing: $\log_2 V={S['blind']:.2f}$"); a2.legend(loc='upper right', bbox_to_anchor=(.99, .97))
for i, b in enumerate(bi):
    if i: a2.text(i, b + .15, f'{b:.1f}', ha='center', fontsize=8)
a2.set(ylabel=r'$\mathcal{L}$ on unseen pages (bits/letter)', ylim=(0, 12)); a2.set_xticks(x, [l for _, l in ORDER], fontsize=8.5); a2.xaxis.set_minor_locator(matplotlib.ticker.NullLocator()); tag(a2, '(b)')
save(f, 'ways')
# ---- learning curves: loss on the answer letters (a), loss on every letter with its floor (b)
st = S['steps']; nC = len(W['full']['curve']); xs = (np.arange(nC) + .5) * st / nC
f, (a1, a2) = plt.subplots(2, 1, figsize=(5.0, 5.4), sharex=True, gridspec_kw=dict(hspace=.08))
for k, c, m, lab in (('full', P, 'o', 'full'), ('lora 1', B, 's', 'LoRA $r=1$'), ('lora 16', G, '^', 'LoRA $r=16$'), ('few 30', O, 'D', 'full, $n=30$')):
    a1.plot(xs, W[k]['curve'], c=c, marker=m, markevery=4, **PT, label=lab)
a1.set(yscale='log', ylim=(1e-5, 4), ylabel=r'$\mathcal{L}$ on answer letters (bits/letter)'); a1.legend(loc='upper right', ncol=2); tag(a1, '(a)', .05)
F = S['floor']; a2.plot(xs, W['all']['curve'], c=P, marker='o', markevery=4, **PT, label='all letters')
a2.axhline(F['floor'], ls='--', c=O, lw=1.1, label=r'lower bound $\log_2(2n)/\bar\ell=%.2f$' % F['floor'])
a2.set(xlabel='training step', ylabel=r'$\mathcal{L}$ on every letter (bits/letter)', ylim=(0, 1.05), xlim=(0, st)); a2.legend(loc='upper right'); tag(a2, '(b)', .05)
save(f, 'curves')
# ---- the harmonic picture in two weights (sim/spring.py)
Sp = S['spring']; H = np.array(Sp['H']); Dn = np.array(Sp['Dn']); u = np.linspace(-1, 3, 300); X, Y = np.meshgrid(u, np.linspace(-1, 2.5, 300))
Lo = .5 * (H[0, 0] * X ** 2 + 2 * H[0, 1] * X * Y + H[1, 1] * Y ** 2); Ln = .5 * ((X - Dn[0]) ** 2 + (Y - Dn[1]) ** 2)
f, a = plt.subplots(figsize=(4.8, 4.2)); a.contour(X, Y, Lo, levels=[.25, 1, 2.25, 4, 6.25], colors=GR, linewidths=.9); a.contour(X, Y, Ln, levels=[.25, 1, 2.25], colors=O, linewidths=.8, linestyles='--')
P1 = np.array(Sp['lesson']['path']); P2 = np.array(Sp['replay']['path'])
a.plot(P1[:, 0], P1[:, 1], c=P, label=r'new data only: $\mathcal{L}_{\rm old}=%.2f$' % Sp['lesson']['old']); a.plot(P2[:, 0], P2[:, 1], c=G, label=r'replay: $\mathcal{L}_{\rm old}=%.2f$' % Sp['replay']['old'])
a.plot(0, 0, 'o', c='k', ms=5); a.text(-.08, -.22, r'$\theta_0$', ha='right'); a.plot(*Dn, 's', c=O, **PT); a.text(Dn[0] + .07, Dn[1] + .07, r'$\Delta_n$', color=O)
D2 = Sp['replay']['formula']; a.plot(*D2, 'o', c=G, **PT); a.text(D2[0] + .08, D2[1] - .2, r'$\Delta^*$', color=G)
ang = np.deg2rad(Sp['angle_deg']); us, ut = np.array([np.cos(ang), np.sin(ang)]), np.array([-np.sin(ang), np.cos(ang)])
o = np.array([-.72, .95]); a.annotate('', xy=o + .9 * us, xytext=o, arrowprops=dict(arrowstyle='->', color='k', lw=.9)); a.text(*(o + .9 * us + np.array([.05, -.05])), rf"soft, $h={Sp['h_soft']:g}$", fontsize=8.5, va='top')
a.annotate('', xy=o + .4 * ut, xytext=o, arrowprops=dict(arrowstyle='->', color='k', lw=.9)); a.text(*(o + .4 * ut + np.array([.06, .02])), rf"stiff, $h={Sp['h_stiff']:g}$", fontsize=8.5)
a.set(xlabel=r'$\Delta_1$', ylabel=r'$\Delta_2$', xlim=(-1, 3), ylim=(-1, 2.5), aspect='equal'); a.legend(loc='upper left', fontsize=8.5)
save(f, 'spring')
print('figures: ways, curves, spring')
