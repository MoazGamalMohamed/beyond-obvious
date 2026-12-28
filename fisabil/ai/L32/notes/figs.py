"""figs.py: the figures, tables and numbers of the notes of Lecture 32, all drawn from the files that sim/*.py wrote.
   python figs.py RESULTS OUTDIR
Writes the figures roof, bits, family, teach, experts, draft (PDF and PNG), the tables bitstable.tex and groupstable.tex,
and numbers.tex: every measured number that the notes quote, as a LaTeX command, so that no number is typed by hand.
Symbols are those of the notes:
  N weights read for one letter, b bits of a weight, W memory bandwidth (bytes per second), F operations per second, m letters served by one reading,
  I arithmetic intensity (operations per byte), Delta step of the grid, G weights in a group, K curvature sum, S test loss (bits per letter),
  p the big model's (teacher's, writer's) distribution, q the small model's (student's, draft's), E experts, f_i share of letters of expert i,
  alpha chance of keeping a draft letter, gamma letters in a draft."""
import json, math, sys, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
SIM, OUT = sys.argv[1], sys.argv[2]; B, O, G, P, GR, K = '#0b5fa5', '#c4470f', '#17845a', '#7b3fa0', '#7d8b93', '#222222'; J = lambda n: json.load(open(f'{SIM}/{n}.json'))
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in',
                     'xtick.top': True, 'ytick.right': True, 'xtick.minor.visible': True, 'ytick.minor.visible': True, 'legend.frameon': False, 'legend.fontsize': 9, 'lines.linewidth': 1.4,
                     'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
PT = dict(mfc='white', mew=1.2, ms=5); made = []; NUM = {}


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f); made.append(name)


def sci(x, d=2):
    """x with d significant digits: plain decimals between 0.01 and 999, otherwise a x 10^k"""
    if x == 0: return '0'
    k = int(math.floor(math.log10(abs(x))))
    if -2 <= k <= 2: return '%.*f' % (max(0, d - 1 - k), x)
    a = round(x / 10 ** k, d - 1)
    if abs(a) >= 10: a /= 10; k += 1
    return '%.*f' % (d - 1, a) + r'\times10^{%d}' % k


def put(name, text): NUM[name] = text


def panel(a, s, x=.025, y=.955): a.text(x, y, s, transform=a.transAxes, ha='left', va='top', fontsize=11)


# ---------------------------------------------------------------- the limit of memory bandwidth
R = J('roof'); n = R['n']; Nw = n * n; F, Wb = R['F'], R['W']; m = np.array([r['m'] for r in R['rows']]); t = np.array([r['t'] for r in R['rows']]); ops = 2 * Nw * m / t
put('roofF', sci(F)); put('roofW', sci(Wb)); put('roofWbits', sci(8 * Wb)); put('roofIstar', '%.0f' % (F / Wb)); put('roofRidge', '%.0f' % R['ridge']); put('roofN', sci(Nw, 3))
put('roofTone', sci(t[0])); put('roofPredOne', sci(4 * Nw / Wb)); put('roofEff', '%.0f' % (100 * (4 * Nw / Wb) / t[0]))
i16 = int(np.where(m == 16)[0][0]); put('roofTsixteen', sci(t[i16])); put('roofRatioSixteen', '%.1f' % (t[i16] / t[0]))
put('roofMlast', '%d' % m[-1]); put('roofOpsLast', sci(ops[-1])); put('roofOpsOne', sci(ops[0])); put('roofThreads', '%d' % R['threads'])
f, a = plt.subplots(figsize=(4.8, 3.5)); mm = np.geomspace(.7, 900, 400)
a.plot(mm, np.minimum(F, 2 * Wb * mm / 4), c=O, lw=1.6, label=r'roofline, $\min(F,\;Wm/2)$')
a.plot(m, ops, 'o', c=B, **PT, label=r'measured, $2Nm/t(m)$')
a.axvline(R['ridge'], c=GR, ls=':', lw=1.2); a.text(R['ridge'] * 1.12, F * .05, r'$m^*=%s$' % NUM['roofRidge'], color=GR, fontsize=10)
a.text(.03, .62, 'limited by\nthe memory', transform=a.transAxes, fontsize=9, color=K); a.text(.97, .93, 'limited by\nthe processor', transform=a.transAxes, fontsize=9, color=K, ha='right', va='top')
a.set(xscale='log', yscale='log', xlim=(.7, 900), ylim=(F / 60, F * 3), xlabel='letters served by one reading, $m$', ylabel='operations per second')
top = a.secondary_xaxis('top', functions=(lambda v: v / 2, lambda v: 2 * v)); top.set_xlabel('arithmetic intensity $I=m/2$ (operations per byte)', fontsize=10)
a.legend(loc='lower right'); save(f, 'roof')

# ---------------------------------------------------------------- weights rounded to few bits
Bt = J('bits'); big = Bt['big']; rows = [r for r in big['rows'] if r['b'] < 16]; b = np.array([r['b'] for r in rows]); rise = np.array([r['rise'] for r in rows])
law = np.array([r['law'] for r in rows]); tay = np.array([r['taylor'] for r in rows]); first = big['first'] / (2. ** b - 1); Kv, dK = big['K'], big['dK']
put('bigN', sci(big['weights'])); put('bigS', '%.3f' % big['base']); put('Kval', sci(Kv)); put('Kerr', sci(dK, 1)); put('Gsize', '%d' % Bt['G'])
row = lambda bb: next(r for r in big['rows'] if r['b'] == bb)
for bb, w in ((8, 'Eight'), (6, 'Six'), (5, 'Five'), (4, 'Four'), (3, 'Three'), (2, 'Two')):
    r = row(bb); put('rise' + w, sci(r['rise'])); put('law' + w, sci(r['law'])); put('taylor' + w, sci(r['taylor'])); put('first' + w, sci(big['first'] / (2 ** bb - 1)))
    put('werr' + w, '%.2f' % (r['werr'] / r['wpred'])); put('out' + w, '%.2f' % r['out_ratio']); put('lawratio' + w, '%.2f' % (r['rise'] / r['law']))
    put('mem' + w, '%.2f' % (r['memory'] / 8e6)); put('exam' + w, '%.3f' % r['test'])
r16 = row(16); put('riseSixteen', sci(r16['rise'])); put('memSixteen', '%.2f' % (r16['memory'] / 8e6)); put('memFull', '%.1f' % (32 * big['weights'] / 8e6))
put('outlier', '%.0f' % big['ratio'][0][0]); put('outlierName', big['ratio'][0][1].replace('_', r'\_'))
with open(f'{OUT}/bitstable.tex', 'w') as T:
    T.write('\\begin{tabular}{@{}rrrrrrr@{}}\\toprule\n$b$ & \\en{MB} & $S$ & $\\Delta S$ & \\en{Taylor} & $K/2(2^b-1)^2$ & \\en{out}\\\\\\midrule\n')
    for r in big['rows']:
        if r['b'] == 16: T.write('$16$ & $%.2f$ & $%.4f$ & $%s$ & & & \\\\\n' % (r['memory'] / 8e6, r['test'], sci(r['rise'])))
        else: T.write('$%d$ & $%.2f$ & $%.4f$ & $%s$ & $%s$ & $%s$ & $%.2f$\\\\\n' % (r['b'], r['memory'] / 8e6, r['test'], sci(r['rise']), sci(r['taylor']), sci(r['law']), r['out_ratio']))
    T.write('\\bottomrule\\end{tabular}\n')
f, a = plt.subplots(figsize=(4.8, 3.6)); bb = np.linspace(1.8, 8.2, 200); lawc = Kv / (2 * (2 ** bb - 1) ** 2)
a.fill_between(bb, (Kv - 2 * dK) / (2 * (2 ** bb - 1) ** 2), (Kv + 2 * dK) / (2 * (2 ** bb - 1) ** 2), color=O, alpha=.18, lw=0)
a.plot(bb, lawc, c=O, label=r'law, $K/2(2^b-1)^2$')
a.plot(bb, big['first'] / (2 ** bb - 1), ':', c=GR, lw=1.4, label=r'spread of $\mathbf{g}\cdot\mathbf{e}$')
pos = rise > 0; a.plot(b[pos], rise[pos], 'o', c=B, **PT, label=r'measured rise, $\Delta S$')
if (~pos).any(): a.plot(b[~pos], -rise[~pos], 'o', c=B, ms=5, mfc=B, label=r'measured fall, $-\Delta S$')
okt = tay > 0; a.plot(b[okt], tay[okt], 'x', c=K, ms=6, mew=1.3, label=r'$\mathbf{g}\cdot\mathbf{e}+\frac{1}{2}\mathbf{e}\cdot H\mathbf{e}$')
a.set(yscale='log', xlim=(1.7, 8.3), xlabel='bits of a weight, $b$', ylabel='rise of the test loss (bits per letter)'); a.set_xticks(range(2, 9)); a.minorticks_on(); a.xaxis.set_minor_locator(matplotlib.ticker.NullLocator())
a.legend(loc='upper right', fontsize=8.5); save(f, 'bits')

# groups and family
with open(f'{OUT}/groupstable.tex', 'w') as T:
    T.write('\\begin{tabular}{@{}rrrr@{}}\\toprule\n$b$ & $G$ & \\ar{بتّات كلّ وزن} & $S$\\\\\\midrule\n')
    for r in Bt['groups']: T.write('$%d$ & %s & $%.2f$ & $%.4f$\\\\\n' % (r['b'], ('$%d$' % r['g']) if r['g'] else '\\ar{المصفوفة كلّها}', r['memory'] / big['weights'], r['test']))
    T.write('\\bottomrule\\end{tabular}\n')
gr = {(r['b'], r['g']): r['test'] for r in Bt['groups']}; put('grpFourWhole', '%.3f' % gr[(4, 0)]); put('grpFourSixtyfour', '%.3f' % gr[(4, 64)]); put('grpThreeWhole', '%.3f' % gr[(3, 0)]); put('grpThreeSixteen', '%.3f' % gr[(3, 16)])
fam = Bt['family']; f, a = plt.subplots(figsize=(4.8, 3.7)); cols = plt.cm.viridis(np.linspace(0, .88, len(fam))); env = []
for c, md in zip(cols, fam):
    rr = sorted(md['rows'], key=lambda r: r['memory']); x = np.array([r['memory'] / 8e6 for r in rr]); y = np.array([r['test'] for r in rr]); env += list(zip(x, y))
    a.plot(x, y, '-', c=c, lw=1.1, label=r'$%s$ weights' % sci(md['weights'])); a.plot(x, y, 'o', c=c, ms=3.5)
    r4 = next(r for r in rr if r['b'] == 4); a.plot(r4['memory'] / 8e6, r4['test'], 's', c=c, ms=7, mfc=c, mec='k', mew=.6)
a.plot([], [], 's', c='w', mec='k', mew=.6, ms=7, label='$b=4$'); a.set(xscale='log', xlabel='memory (megabytes)', ylabel='test loss $S$ (bits per letter)')
ys = [y for _, y in env]; a.set_ylim(min(ys) - .05, min(max(ys), min(ys) + 1.6)); a.legend(loc='upper right', fontsize=8); save(f, 'family')
pts = sorted((r['memory'], r['test'], md['name'], r['b']) for md in fam for r in md['rows']); front = []; lo = 1e9
for mem, ex, name, bb in pts:                                       # the frontier: no point with less memory has a lower loss
    if ex < lo: front.append((mem, ex, name, bb)); lo = ex
put('frontierBits', ',\\,'.join('%d' % v for v in sorted({q[3] for q in front}))); put('frontierCount', '%d' % len(front)); put('frontierFour', '%d' % sum(q[3] == 4 for q in front))
json.dump([dict(memory=q[0], test=q[1], model=q[2], b=q[3]) for q in front], open(f'{OUT}/frontier.json', 'w'), indent=0)

# ---------------------------------------------------------------- teacher and student
Tc = J('teach'); te = Tc['teacher']; ch = Tc['check']; runs = {k: np.array(v) for k, v in Tc['runs'].items()}
put('teachExam', '%.3f' % te['test']); put('teachEntropy', '%.2f' % te['entropy']); put('teachColl', '%.2f' % te['collision']); put('teachNoise', '%.2f' % (1 - te['collision']))
put('teachOnLetters', '%.3f' % te['on_letters']); put('checkSoft', sci(ch['soft_minus_formula'], 1)); put('checkMean', sci(ch['mean_hard_minus_soft'], 1)); put('checkSpread', '%.4f' % ch['spread']); put('checkSpreadF', '%.4f' % ch['spread_formula'])
put('teachD', sci(Tc['D'], 1)); put('teachSteps', '%d' % Tc['steps']); put('teachPages', '%d' % Tc['windows']); put('nStudent', sci(Tc['student']))
for k, w in (('hard', 'Hard'), ('soft', 'Soft'), ('plenty', 'Plenty')): put('last' + w, '%.3f' % runs[k][-1, 1]); put('best' + w, '%.3f' % runs[k][:, 1].min()); put('bestStep' + w, '%d' % runs[k][runs[k][:, 1].argmin(), 0])
f, a = plt.subplots(figsize=(4.8, 3.5))
a.plot(runs['hard'][:, 0], runs['hard'][:, 1], '-', c=O, label='from the letters, one million')
a.plot(runs['soft'][:, 0], runs['soft'][:, 1], '-', c=B, label=r"from the teacher's $p$, the same letters")
a.plot(runs['plenty'][:, 0], runs['plenty'][:, 1], '--', c=G, label='from the letters, fresh text every step')
a.axhline(te['test'], c=GR, ls=':', lw=1.3, label='the teacher itself')
lo = min(te['test'], *(runs[k][:, 1].min() for k in runs)); a.set(xlabel='training step', ylabel='test loss $S$ (bits per letter)', xlim=(0, runs['hard'][-1, 0]), ylim=(lo - .08, lo + 1.5)); a.legend(loc='lower left', bbox_to_anchor=(.0, .08), fontsize=8.5); save(f, 'teach')

# ---------------------------------------------------------------- mixture of experts
Ex = J('experts'); E = Ex['E']; d, e_, g_ = Ex['dense'], Ex['experts'], Ex['greedy']
put('nE', '%d' % E); put('lamBal', '%.2f' % Ex['lam']); put('denseW', sci(d['weights'], 3)); put('expW', sci(e_['weights'], 3)); put('wRatio', '%.2f' % (e_['weights'] / d['weights']))
put('denseOps', sci(d['flops_per_letter'], 4)); put('expOps', sci(e_['flops_per_letter'], 4)); put('opsRise', '%.2f' % (100 * (e_['flops_per_letter'] / d['flops_per_letter'] - 1)))
for k, w in (('dense', 'Dense'), ('experts', 'Exp'), ('greedy', 'Greedy')): put('last' + w, '%.3f' % Ex[k]['log'][-1][1])
for k, w in (('experts', 'Exp'), ('greedy', 'Greedy')):
    for j, fl in enumerate(Ex[k]['layers']): put('eff' + w + 'ABCDEFG'[j], '%.1f' % fl['effective']); put('bal' + w + 'ABCDEFG'[j], '%.2f' % fl['balance']); put('maxshare' + w + 'ABCDEFG'[j], '%.0f' % (100 * max(fl['share'])))
f, (a, c) = plt.subplots(2, 1, figsize=(4.8, 6.0), gridspec_kw=dict(height_ratios=[1.25, 1], hspace=.32))
for k, col, ls, lab in (('dense', GR, '-', 'dense: one feed-forward network'), ('experts', B, '-', r'$E=%d$ experts, with the penalty' % E), ('greedy', O, '--', r'$E=%d$ experts, no penalty' % E)):
    L = np.array(Ex[k]['log']); a.plot(L[:, 0], L[:, 1], ls, c=col, label=lab)
yy = np.array(Ex['dense']['log'])[:, 1]; a.set(xlabel='training step', ylabel='test loss $S$ (bits per letter)', xlim=(0, np.array(Ex['dense']['log'])[-1, 0]), ylim=(min(np.array(Ex[k]['log'])[:, 1].min() for k in ('dense', 'experts', 'greedy')) - .05, yy[2] + .1))
a.legend(loc='upper right', fontsize=8.5); panel(a, '(a)', y=.12)
xs = np.arange(1, E + 1); wdt = .38
c.bar(xs - wdt / 2, e_['layers'][0]['share'], wdt, color=B, label='with the penalty'); c.bar(xs + wdt / 2, g_['layers'][0]['share'], wdt, color=O, label='no penalty')
c.axhline(1 / E, c=K, ls=':', lw=1.2, label=r'equal share $1/E$'); c.set(xlabel='expert $i$ (first layer)', ylabel=r'share of the letters, $f_i$', xlim=(.4, E + .6), ylim=(0, 1.05 * max(max(e_['layers'][0]['share']), max(g_['layers'][0]['share'])) + .08))
c.set_xticks(xs); c.xaxis.set_minor_locator(matplotlib.ticker.NullLocator()); c.legend(loc='upper center', fontsize=8.5); panel(c, '(b)'); save(f, 'experts')

# ---------------------------------------------------------------- the draft and the check
Dr = J('draft'); f, (a, c) = plt.subplots(2, 1, figsize=(4.8, 6.0), gridspec_kw=dict(hspace=.34))
for k, col, mk in (('small', O, 's'), ('mid', B, 'o')):
    rr = Dr[k]['runs']; gm = np.array([r['gamma'] for r in rr]); pp = np.array([r['per_pass'] for r in rr]); al = np.mean([r['overlap'] for r in rr]); gg = np.linspace(0, 8.3, 100)
    a.plot(gg, (1 - al ** (gg + 1)) / (1 - al), '-', c=col, lw=1.2, label=r'$(1-\alpha^{\gamma+1})/(1-\alpha)$, $\alpha=%.2f$' % al)
    a.plot(gm, pp, mk, c=col, **PT, label=r'draft of $%s$ weights' % sci(Dr[k]['weights']))
    put('n' + k.title(), sci(Dr[k]['weights'])); put('ov' + k.title(), '%.2f' % Dr[k]['overlap_test']); put('tv' + k.title(), '%.2f' % Dr[k]['tv_test']); put('al' + k.title(), '%.2f' % al)
    r4 = next(r for r in rr if r['gamma'] == 4); put('pp' + k.title(), '%.2f' % r4['per_pass']); put('fm' + k.title(), '%.2f' % r4['formula']); put('kept' + k.title(), '%.3f' % r4['kept_share']); put('over' + k.title(), '%.3f' % r4['overlap'])
a.plot([0, 8.3], [1, 1], ':', c=GR, lw=1.1); a.text(5.6, 1.06, 'no draft', color=GR, fontsize=9)
a.set(xlim=(0, 8.3), ylim=(.8, None), xlabel=r'letters in a draft, $\gamma$', ylabel='letters per pass of the big model'); a.legend(loc='upper left', fontsize=8); panel(a, '(a)', x=.9, y=.12)
X = Dr['exact']; Ns = np.array([r['N'] for r in X['rows']])
for k, col, mk, lab in (('spec', B, 'o', 'speculative rule'), ('plain', G, '^', r'drawing from $p$ itself'), ('lazy', O, 's', 'simpler rule')):
    c.plot(Ns, [r[k]['tv'] for r in X['rows']], mk + '-', c=col, **PT, lw=1, label=lab)
c.plot(Ns, [r['floor'] for r in X['rows']], ':', c=K, lw=1.3, label='finite sample alone')
c.axhline(X['lazy_tv'], c=O, ls='--', lw=1, label=r'simpler rule, exact distance')
c.set(xscale='log', yscale='log', xlabel='number of draws', ylabel='distance from $p(x_1)\\,p(x_2|x_1)$', xlim=(Ns[0] / 1.6, Ns[-1] * 1.6)); c.legend(loc='lower left', fontsize=8.5); panel(c, '(b)', x=.9, y=.8)
save(f, 'draft')
last = X['rows'][-1]; put('lazyTV', '%.3f' % X['lazy_tv']); put('tvPQ', '%.2f' % X['tv_pq']); put('pSpec', '%.2f' % last['spec']['p']); put('pPlain', '%.2f' % last['plain']['p'])
put('chiLazy', sci(last['lazy']['chi2'])); put('dofLazy', '%d' % last['lazy']['dof']); put('tvSpecLast', sci(last['spec']['tv'])); put('floorLast', sci(last['floor'])); put('startText', X['start'])

# ---------------------------------------------------------------- the floor of physics (constants, not measurements)
kB, Tr = 1.380649e-23, 300.; Lan = kB * Tr * math.log(2); put('landauer', sci(Lan, 3)); put('dramBit', sci(640e-12 / 32)); put('landRatio', sci(640e-12 / 32 / Lan, 1))
with open(f'{OUT}/numbers.tex', 'w') as T: T.write(''.join('\\newcommand{\\%s}{%s}\n' % (k, v) for k, v in NUM.items()))
print('figures:', ', '.join(made), '; numbers:', len(NUM))
