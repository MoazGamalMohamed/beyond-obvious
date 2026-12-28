"""figs.py: the figures of the notes of Lecture 31, drawn from the files written by sim/*.py.
   python figs.py RESULTS OUTDIR
Symbols are those of the notes and the boards: sigma (standard deviation of the noise), x_0 (a clean picture), hat x_0 (the estimate of it), p (probability density of the particles of ink, or of the pictures), beta (variance of one kick),
Lambda (largest eigenvalue of the covariance matrix of the digits), P(c | x) (probability of digit c given by the network that reads), w (guidance weight: the request term times 1 + w), N (number of training pictures)."""
import json, sys, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
SIM, OUT = sys.argv[1], sys.argv[2]; B, O, G, P, GR = '#0b5fa5', '#c4470f', '#17845a', '#7b3fa0', '#7d8b93'; J = lambda n: json.load(open(f'{SIM}/{n}.json'))
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True,
                     'xtick.minor.visible': True, 'ytick.minor.visible': True, 'legend.frameon': False, 'legend.fontsize': 9, 'lines.linewidth': 1.4, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})
PT = dict(mfc='white', mew=1.2, ms=5); made = []
def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f); made.append(name)
def noise(a, lo, hi, t): a.set_xscale('log'); a.set_xlim(lo, hi); a.set_xticks(t); a.set_xticklabels([str(v) for v in t]); a.xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter()); a.set_xlabel(r'strength of the noise $\sigma$')
# ---- how much of the digit is left
R = np.array(J('reader')['right']); f, a = plt.subplots(figsize=(4.8, 3.5)); s = np.geomspace(.2, 80, 300)
a.plot(R[:, 0], R[:, 1], 'o-', c=B, **PT, lw=1.1, label='network that reads'); a.plot(s, np.minimum(1.2, .1 + 14 / s), ':', c=O, lw=1.6, label=r'no network that reads can do better, $\frac{1}{10}+\frac{14}{\sigma}$'); a.axhline(.1, ls='--', c=GR, lw=1.1, label='random guess, 1/10')
noise(a, .22, 70, (.25, .5, 1, 2, 5, 10, 20, 60)); a.set(ylabel='share of digits read right', ylim=(0, 1.08)); a.legend(loc='lower left', bbox_to_anchor=(0, .12)); save(f, 'reader')
# ---- one step back, counted
S = J('step'); c, w, h = map(np.array, S['heaps']); b = S['b']; x = np.linspace(-3.6, 3.8, 900); D = lambda x: (w / np.sqrt(2 * np.pi * (h ** 2 + b)) * np.exp(-(x[:, None] - c) ** 2 / 2 / (h ** 2 + b))); p = D(x).sum(1); d = (D(x) * (c - x[:, None]) / (h ** 2 + b)).sum(1) / p; r = np.array(S['rows'])
f, a = plt.subplots(figsize=(4.8, 3.5)); a.fill_between(x, -.2, -.2 + .28 * p, color=GR, alpha=.3, lw=0, label=r'density $p(x)$, own scale'); a.axhline(0, c=GR, lw=.7); a.plot(x, b * d, c=O, label=r'theory, $\beta\,\frac{d}{dx}\ln p(x)$'); a.plot(r[:, 0], r[:, 1], 'o', c=B, **PT, label=r'count over $10^8$ particles')
a.set(xlabel='where the particle stands now, $x$', ylabel=r"where it was: mean of $x'-x$", xlim=(-3.6, 3.8), ylim=(-.2, .3)); a.legend(loc='upper right'); save(f, 'step')
# ---- the error of the estimate of the clean picture
E = np.array(J('draw')['error']); V = J('cloud')['total'] / 784; f, a = plt.subplots(figsize=(4.8, 3.5)); a.plot(E[:, 0], E[:, 1], 's-', c=B, **PT, lw=1.1, label='trained network, new writers'); a.plot(s, s ** 2 / (1 + s ** 2), '--', c=O, lw=1.3, label=r'knows only the normal distribution, $\sigma^2/(1+\sigma^2)$'); a.axhline(V, ls=':', c=GR, lw=1.6, label='always the mean picture')
noise(a, .22, 50, (.25, .5, 1, 2, 5, 10, 20, 40)); a.set(yscale='log', ylabel=r'mean of $(\hat x_0-x_0)^2$ for one point', ylim=(3e-3, 1.5)); a.legend(loc='lower right'); save(f, 'error')
# ---- digits nobody wrote
L = J('new')['pictures']; f, A = plt.subplots(8, 8, figsize=(4.6, 4.6)); f.subplots_adjust(wspace=.06, hspace=.06)
for a, q in zip(A.flat, L): a.imshow(np.array(q).reshape(28, 28), cmap='gray_r', vmin=0, vmax=255); a.set_xticks([]); a.set_yticks([]); a.minorticks_off(); [v.set_linewidth(.5) for v in a.spines.values()]
save(f, 'samples')
# ---- the smallest data set: two pictures
T = np.array(S['two']); f, a = plt.subplots(figsize=(4.8, 3.4)); a.plot(T[:, 0], T[:, 2], c=O, label=r'theory, mean of $\frac{1}{2}(1+\hat x_0^2)$'); a.plot(T[:, 0], T[:, 1], 'o', c=B, **PT, label=r'$4\times10^4$ particles, gone back twice'); a.axvline(1, c=P, ls='--', lw=1.1, label=r'$\sigma^2=\Lambda=1$'); a.axhline(.5, c=GR, ls=':', lw=1.3, label='random guess, 1/2')
noise(a, .15, 5.2, (.2, .5, 1, 2, 5)); a.set(ylabel='chance of the same picture twice', ylim=(.42, 1.04)); a.legend(loc='lower left', fontsize=8.5, bbox_to_anchor=(0, .16)); save(f, 'two')
# ---- when does it choose?
D = J('decide'); y, t = np.array(sorted(D['same'])), np.array(sorted(D['theory'])); L1 = J('cloud')['first']; f, a = plt.subplots(figsize=(4.8, 3.5)); a.plot(t[:, 0], t[:, 1], c=O, label=r'from the network that reads, mean of $\sum_c P(c\mid x)^2$'); a.errorbar(y[:, 0], y[:, 1], np.sqrt(y[:, 1] * (1 - y[:, 1]) / 400), fmt='o', c=B, **PT, lw=1, capsize=2, label='the diffusion model, 400 times')
a.axvline(L1, c=P, ls='--', lw=1.1, label=r'$\sigma=\sqrt{\Lambda}=%.1f$' % L1); a.axhline(.1, c=GR, ls=':', lw=1.3, label='random guess, 1/10'); noise(a, .4, 45, (.5, 1, 2, 5, 10, 20, 40)); a.set(ylabel='chance of the same digit twice', ylim=(0, 1.08)); a.legend(loc='lower left', fontsize=8.5, bbox_to_anchor=(0, .12)); save(f, 'decide')
# ---- the request and guidance
W = np.array(J('wish')['rows']); f, a = plt.subplots(figsize=(4.8, 3.2)); a.plot(W[:, 0], W[:, 1], 's-', c=G, **PT, lw=1.1, label='the requested digit came'); a.plot(W[:, 0], W[:, 3], 'o-', c=B, **PT, lw=1.1, label="variance of the pictures of one digit, over that of people's writing"); a.set(xlabel='guidance weight $w$', ylabel='share', xlim=(-.25, 8.25), ylim=(.75, 1.08)); a.legend(loc='center right', bbox_to_anchor=(1, .62)); save(f, 'guide')
# ---- the optimal estimate copies: how many training pictures share the estimate
V = np.array(J('exact')['live']); f, a = plt.subplots(figsize=(4.8, 3.3)); a.plot(V[:, 0], V[:, 1], c=B, lw=1.6, label='training pictures that share the estimate'); a.axhline(59999, c=GR, ls='--', lw=1.1, label=r'all $N=6\times10^4$ training pictures'); a.axhline(1, c=O, ls=':', lw=1.4, label='one training picture: a copy')
noise(a, .5, 70, (.5, 1, 2, 5, 10, 20, 60)); a.set(yscale='log', ylabel=r'$\exp(-\sum_i w_i\ln w_i)$', ylim=(.6, 2e5)); a.legend(loc='center left', bbox_to_anchor=(0, .55)); save(f, 'copier')
# ---- two halves of the writers
H = J('halves'); q = np.array(H['rows']); f, a = plt.subplots(figsize=(4.8, 3.6)); a.plot(q[:, 0], q[:, 1], 'o-', c=B, **PT, lw=1.1, label='the two networks, same noise'); a.plot(q[:, 0], q[:, 2], 's-', c=O, **PT, lw=1.1, label='a drawn picture and its nearest training picture'); a.plot(q[:, 0], q[:, 3], '^:', c=GR, **PT, lw=1.1, label="a new writer's digit and its nearest training picture"); a.axhline(H['strangers'], c=P, ls='--', lw=1.1, label='two digits at random')
a.set(xscale='log', xlabel='training pictures of each network $N$', ylabel='correlation coefficient', xlim=(7, 45000), ylim=(0, 1.45)); a.set_yticks([0, .2, .4, .6, .8, 1]); a.legend(loc='upper left', fontsize=8.5); save(f, 'halves')
print('figures:', ', '.join(made))
