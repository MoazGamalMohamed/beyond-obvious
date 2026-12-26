"""cards.py OUT.json : the cuttings and pictures shown on the board of Lecture 6 (card.js).
Free of copyright by age: Nature 51, 22 November 1894, pages 79, 80, 81 (Foucault's pendulum, Marey's falling cat) and Abu al-Fida, Taqwim al-buldan, Paris 1840, pages 3 and 4 (archive.org).
Tonomura 2006 (Proc. Japan Acad. B 82, 45), figure 2: Creative Commons BY. Not free to copy: Berry 1984, Xiao, Chang and Niu 2010, Aharonov and Bohm 1959, Tonomura et al. 1986: a few words, a formula or the title, set in type with the full reference;
Leek et al. 2007 (their points read off and drawn again). Only the line with the title: Leek et al. (0711.0218), Overstreet et al. 2022, Atala et al. 2013 (1212.0572), Barge et al. 2026 (2605.16559).
The marked words are the ones the lecture talks about. The pictures are not kept in the repository; put the files in $PDFS/L6 and run this again."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../engine')); from cards import *


def scan(k, f, boxes, marks=(), w=1400, unit=1):        # pieces of a scanned page set under one another; boxes and marks in pixels of the scan divided by unit; a mark = (number of the piece, x0, y0, x1, y1)
    im = Image.open(D + 'L6/' + f).convert('L'); P = [im.crop([int(v * unit) for v in b]) for b in boxes]; W, H = max(p.width for p in P), sum(p.height for p in P); out = Image.new('L', (W, H), 247); y, top = 0, []
    for p in P: out.paste(p, (0, y)); top.append(y); y += p.height
    m = [((a * unit - boxes[i][0] * unit) / W, (b * unit - boxes[i][1] * unit + top[i]) / H, (c * unit - boxes[i][0] * unit) / W, (d * unit - boxes[i][1] * unit + top[i]) / H) for i, a, b, c, d in marks]
    s = min(1, w / W); save(k, out.resize((int(W * s), int(H * s)), Image.LANCZOS) if s < 1 else out, m)


# ---------- 1894: the cat (page 80), Marey's explanation (page 81), Foucault's pendulum (page 79) ----------
scan('strip1', 'np_07.jp2', [(571, 697, 2577, 1322)], w=2006); scan('strip2', 'np_07.jp2', [(585, 1408, 2589, 1968)], w=2004)
scan('page80', 'np_07.jp2', [(150, 150, 2690, 3850)], w=1100); scan('page79', 'np_06.jp2', [(75, 130, 2640, 3830)], w=1100)
scan('dignity', 'np_07.jp2', [(1600, 608, 2665, 656), (1642, 3396, 2707, 3482)], [(0, 2168, 611, 2652, 653), (1, 1646, 3400, 2134, 3441), (1, 1822, 3443, 2638, 3479)], w=1100)
scan('noturn', 'np_08.jp2', [(168, 684, 1232, 852)], [(0, 476, 767, 1226, 808), (0, 166, 809, 688, 850)], w=1100)
scan('marey', 'np_08.jp2', [(168, 1226, 1232, 1436)], [(0, 832, 1269, 1226, 1309), (0, 170, 1311, 920, 1350), (0, 956, 1311, 1226, 1350), (0, 170, 1353, 716, 1392)], w=1100)
scan('foucault', 'np_06.jp2', [(1200, 1738, 2290, 1948)], [(0, 1375, 1745, 2124, 1786)], w=1100)
# ---------- Abu al-Fida: the question (page 3) and the answer (page 4) ----------
scan('abuask', 'ab_4.jp2', [(146, 2390, 1984, 2632)], [(0, 718, 2405, 1144, 2500), (0, 1500, 2530, 1960, 2622), (0, 1020, 2530, 1480, 2622), (0, 696, 2530, 1008, 2622)])
scan('abupage', 'ab_4.jp2', [(90, 130, 2050, 2960)], w=760); scan('abuseven', 'ab_5.jp2', [(146, 222, 1984, 582)], [(0, 422, 232, 800, 350), (0, 640, 352, 1530, 470)])
scan('abuday', 'ab_5.jp2', [(146, 845, 1984, 1196)], [(0, 1100, 975, 1530, 1072), (0, 1520, 1096, 1784, 1192), (0, 160, 1096, 446, 1192)])
# ---------- Berry 1984: page 49 (the pleasant result), page 53 (the box) and page 55 (clocks and history): a few words and the formulas, set in type ----------
short('pleasant', 12.4, r"``\dots\ the pleasant result \dots''\\[4mm]\hspace*{12mm}$\exp\{\mathrm{i}\gamma_\pm(C)\} \;=\; \exp\{\mp\tfrac{1}{2}\,\mathrm{i}\,\Omega(C)\}$\hfill(18)", ['the pleasant result']); out['pleasant']['mark'].append([.143, .52, .81, .90])
short('history', 10.4, r"``\dots\ records its history\\in a deeply geometrical way \dots''", ['records its history', 'in a deeply geometrical way'])
short('box', 11.4, r"$\gamma_n(C) \;=\; \dfrac{q}{\hbar}\displaystyle\oint_C \mathbf{A}(\mathbf{R})\cdot\mathrm{d}\mathbf{R} \;=\; \dfrac{q\,\Phi}{\hbar}$\hfill(35)"); out['box']['mark'].append([.695, .10, .775, .90])
# ---------- the other papers ----------
short('fock', 9.6, r"``\dots\ has led Fock (1928) \dots\ the phase $\gamma_n$ has long been deemed unimportant''", ['Fock 1928', 'long been deemed unimportant'])
passage('zurich', 'L6/leek.pdf', (1, 'Observation of Berrys Phase in', 'Solid State Qubit'), ['Berrys Phase'])
def zline():                                                                # the measured phases of Leek et al., read point by point from their Fig. 3 (L06/data/leek_points.json) and drawn again
    import json, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; plt.rcParams.update({'font.family': 'cmr10', 'mathtext.fontset': 'cm', 'axes.formatter.use_mathtext': True, 'axes.unicode_minus': False, 'font.size': 15, 'axes.linewidth': 1.1, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True})
    P = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data/leek_points.json'))); f, ax = plt.subplots(figsize=(5.3, 5.6)); blue, orange, grey = '#0b5fa5', '#c4470f', '#5b6470'
    for s, c, m in ((3, orange, 'o'), (-3, orange, 'o'), (2, blue, 's'), (-2, blue, 's'), (0, grey, '^')):
        q = P[str(s)][::2]; ax.plot([0, 2.8], [0, 2.8 * s], color=c, lw=1.2, zorder=1); ax.plot([v[0] for v in q], [v[1] for v in q], m, color=c, ms=5.6, mec='white', mew=.5, zorder=2)
    for x, y, t, c in ((1.52, 7.0, r'$n = 1.5$', orange), (2.02, 2.35, r'$n = 1$', blue), (1.52, -7.6, r'$n = 1.5$', orange), (2.02, -2.85, r'$n = 1$', blue)): ax.text(x, y, t, color=c, fontsize=18)
    ax.text(.12, 7.35, r'$n$: turns in each loop', fontsize=15); ax.set(xlim=(0, 2.8), ylim=(-8.8, 8.8), xticks=[0, 1, 2], yticks=[-6, -3, 0, 3, 6]); ax.set_xlabel(r'solid angle $\Omega$ (rad)', fontsize=18); ax.set_ylabel(r'measured phase (rad)', fontsize=18); f.tight_layout(pad=.5)
    d = tempfile.mkdtemp() + '/z.png'; f.savefig(d, dpi=200); save('zline', Image.open(d).convert('RGB'))


zline()
passage('leaky', 'L6/cx.pdf', (1, 'Measurement and Control of the', 'Quantum System'), ['Complex Berry Phase'])
passage('stanford', 'L6/over.pdf', (1, 'Observation of a gravitational', 'effect'), ['gravitational AharonovBohm effect'], xr=(0, .66))
passage('munich', 'L6/atala.pdf', (1, 'Direct Measurement of the', 'Bloch Bands'), ['Direct Measurement of the Zak phase'])
im = Image.open(D + 'L6/fo/to_82_45f2.jpg'); save('hitachi', im)
quote('bohm', 13, 'Physical Review 115, 485', '1 August 1959', '', 'Y. Aharonov and D. Bohm', 'Significance of Electromagnetic Potentials in the Quantum Theory', ['Electromagnetic Potentials'])
quote('shield', 13, 'Physical Review Letters 56, 792', '24 February 1986', '', 'Akira Tonomura, Nobuyuki Osakabe, Tsuyoshi Matsuda, Takeshi Kawasaki, Junji Endo, Shinichiro Yano and Hiroji Yamada', 'Evidence for Aharonov--Bohm Effect with Magnetic Field Completely Shielded from Electron Wave', ['Completely Shielded'])
finish()
