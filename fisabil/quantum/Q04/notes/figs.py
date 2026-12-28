"""figs.py: the data figures of the notes of Lecture 4, drawn from the files that sim/square.py, sim/zeno.py and sim/packets.py write.
   python figs.py square.json zeno.json packets.json OUTDIR
Symbols are those of the notes: p, N, P(1), k, h, t, x, y, z."""
import base64, json, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
S, Z, W, OUT = *(json.load(open(f)) for f in sys.argv[1:4]), sys.argv[4]; B, O, G, V, K = '#0b5fa5', '#c4470f', '#17845a', '#6b3fa0', '#222222'
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral', 'DejaVu Serif'], 'mathtext.fontset': 'stix', 'font.size': 11, 'axes.linewidth': .9, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True,
                     'ytick.right': True, 'xtick.minor.visible': True, 'ytick.minor.visible': True, 'xtick.major.size': 5, 'ytick.major.size': 5, 'xtick.minor.size': 2.5, 'ytick.minor.size': 2.5, 'legend.frameon': False, 'legend.fontsize': 9.5,
                     'legend.handlelength': 1.8, 'lines.linewidth': 1.5, 'lines.markersize': 4.6, 'savefig.bbox': 'tight', 'savefig.pad_inches': .03})


def save(f, name): f.savefig(f'{OUT}/{name}.pdf'); f.savefig(f'{OUT}/{name}.png', dpi=300); plt.close(f)


def letters(a, c=K):
    for x, t in zip(a, 'ab'): x.text(.018, .955, f'({t})', transform=x.transAxes, va='top', ha='left', fontsize=11.5, color=c)


# 1. the smallest error for every power
f, a = plt.subplots(figsize=(4.6, 3.1)); a.plot(S['p'], S['best'], '-', c='#9db8d2', lw=1); a.plot(S['p'], S['best'], 'o', c=B, ms=4.2); a.plot([2], [S['best'][S['p'].index(2.0)]], 'o', c=O, ms=7)
a.annotate(r'$p=2$', (2, .004), (2.18, .30), fontsize=11.5, color=O, arrowprops=dict(arrowstyle='->', color=O, lw=1, shrinkB=5)); a.set(xlim=(.9, 4.1), ylim=(-.02, .65), xticks=(1, 2, 3, 4), xlabel='$p$', ylabel='smallest error'); save(f, 'square')

# 2. the experiment of Boulder from the Schroedinger equation, and a single ion
f, (a, c) = plt.subplots(2, 1, figsize=(4.6, 5.4), height_ratios=(1.75, 1)); f.subplots_adjust(hspace=.34); b = Z['boulder']; n = np.arange(1, 65)
a.plot(n, (1 - np.cos(np.pi / n) ** n) / 2, '-', c=K, lw=1.2, label=r'$\frac{1}{2}\,[1-\cos^N(\pi/N)]$'); a.plot(Z['N'], Z['P1'], 'o', c=B, mfc='none', mew=1.2, ms=6, label='Schrödinger equation')
a.errorbar(b['n'], b['seen'], yerr=b['err'], fmt='s', c=O, ms=4.2, lw=1, capsize=2.5, label='Boulder, 1990'); a.plot(Z['N'], Z['same'], '^', c=G, mfc='none', mew=1.1, ms=5, label='light without a trace')
a.set_xscale('log', base=2); a.set(xlim=(.88, 75), ylim=(-.06, 1.5), yticks=(0, .5, 1), xticks=(1, 2, 4, 8, 16, 32, 64), xticklabels=(1, 2, 4, 8, 16, 32, 64), xlabel='$N$', ylabel='$P(1)$'); a.xaxis.set_minor_locator(matplotlib.ticker.NullLocator()); a.legend(loc='upper right', ncol=2, columnspacing=1.1, handletextpad=.5)
h = np.array(Z['history']); k = np.arange(1, len(h) + 1); c.step(k, h, where='mid', c=B, lw=1.3); c.set(xlim=(0, len(h)), ylim=(-.25, 1.55), yticks=(0, 1), yticklabels=(r'$|0\rangle$', r'$|1\rangle$'), xlabel='$k$', ylabel='state'); c.yaxis.set_minor_locator(matplotlib.ticker.NullLocator()); letters((a, c)); save(f, 'zeno')

# 3. two packets in the magnet: where they are, and what is left of the horizontal part of the Bloch vector. Units: hbar = m = 1
A, Q, (t0, t1), s0 = W['apart'], W['back'], W['magnet'], W['S0']; t = np.array(A['t']); pic = [np.frombuffer(base64.b64decode(A[q]), np.uint8).reshape(A['n'], A['w']).T / 255. for q in ('up', 'down')]
rgb = np.ones(pic[0].shape + (3,)); [rgb.__imul__(1 - q[..., None] * (1 - np.array(matplotlib.colors.to_rgb(col)))) for q, col in zip(pic, (B, O))]
F = .36; on = np.clip(t - t0, 0, t1 - t0); kap = 2 * F * on; d = F * on ** 2 + 2 * F * on * np.clip(t - t1, 0, None); start = np.hypot(*A['r'][0][:2]); line = start * np.exp(-(d - kap * t) ** 2 / (8 * s0 ** 2) - s0 ** 2 * kap ** 2 / 2)      # the free flight changes nothing, so the packets are brought back to t = 0
f, (a, c) = plt.subplots(2, 1, figsize=(4.6, 5.6), sharex=True); f.subplots_adjust(hspace=.08); a.imshow(rgb, origin='lower', aspect='auto', extent=(t[0], t[-1], -A['zmax'], A['zmax']), interpolation='bilinear')
a.axvspan(t0, t1, ymax=.06, color=G, alpha=.35, lw=0); a.text((t0 + t1) / 2, -28.5, 'force', color=G, ha='center', fontsize=10); a.text(12.2, 13, r'$|0\rangle$', color=B, fontsize=12); a.text(12.2, -17, r'$|1\rangle$', color=O, fontsize=12); a.set(ylabel='$h$', ylim=(-34, 34), yticks=(-30, -15, 0, 15, 30))
rA, rQ = np.array(A['r']), np.array(Q['r']); c.plot(t, line, c=K, lw=1.2, label='formula'); c.plot(t[::4], np.hypot(rA[::4, 0], rA[::4, 1]), 'o', c=B, mfc='none', mew=1.1, label='force once'); c.plot(np.array(Q['t'])[::3], np.hypot(rQ[::3, 0], rQ[::3, 1]), 's', c=O, mfc='none', mew=1.1, ms=3.8, label='force reversed')
c.plot(t, rA[:, 2], ':', c=G, lw=1.6, label='$z$'); c.set(xlim=(0, t[-1]), ylim=(-.06, 1.48), yticks=(0, .5, 1), xlabel='$t$', ylabel=r'$\sqrt{x^2+y^2}$'); c.legend(loc='upper right', ncol=2, columnspacing=1.1); letters((a, c)); save(f, 'packets')
print('packets: largest distance of the points from the formula %.4f' % np.abs(np.hypot(rA[:, 0], rA[:, 1]) - line).max(), '| zeno: from the law %.1e' % Z['err'], '| changes of the single ion', int(np.abs(np.diff(h)).sum()))
