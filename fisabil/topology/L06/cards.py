"""cards.py OUT.json : the cuttings and pictures shown on the board of Lecture 6 (card.js).
Free of copyright by age: Nature 51, 22 November 1894, pages 79, 80, 81 (Foucault's pendulum, Marey's falling cat) and Abu al-Fida, Taqwim al-buldan, Paris 1840, pages 3 and 4 (archive.org).
Tonomura and Nomura 2006 (Proc. Japan Acad. B 82, 45), figure 2: Creative Commons BY. Small cuttings: Berry 1984 (pages 49 and 55), Xiao, Chang and Niu (arXiv 0907.2021), Leek et al. 2007 (0711.0218),
Overstreet et al. 2022, Atala et al. 2013 (1212.0572), Barge et al. 2026 (2605.16559). Aharonov and Bohm 1959 and Tonomura et al. 1986 are not free: their titles are set in type with the full reference.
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
# ---------- Berry 1984: page 49 (the pleasant result) and page 55 (clocks and history) ----------
def berry(k, page, box, marks): W, H = 888, 1247; cut(k, 'L6/berry84.pdf', page, (box[0] / W, box[1] / H, box[2] / W, box[3] / H), [((a - box[0]) / (box[2] - box[0]), (b - box[1]) / (box[3] - box[1]), (c - box[0]) / (box[2] - box[0]), (d - box[1]) / (box[3] - box[1])) for a, b, c, d in marks])   # places on the page drawn at 130 dots an inch


berry('box', 11, (286, 190, 790, 258), [(488, 207, 568, 242)]); berry('pleasant', 6, (80, 943, 782, 1108), [(150, 991, 303, 1017), (300, 1045, 558, 1080)])
berry('history', 12, (90, 171, 784, 335), [(501, 196, 776, 220), (98, 220, 242, 243), (166, 267, 546, 291)])
# ---------- the other papers ----------
passage('fock', 'L6/xiao.pdf', (5, 'This observation has led Fock', 'the theoretical treatment'), ['led Fock 1928', 'long been deemed unimportant'], xr=(0, .52))
passage('zurich', 'L6/leek.pdf', (1, 'Observation of Berrys Phase in', 'Solid State Qubit'), ['Berrys Phase'])
cut('zline', 'L6/leek.pdf', 3, (.562, .060, .895, .352), [])
passage('leaky', 'L6/cx.pdf', (1, 'Measurement and Control of the', 'Quantum System'), ['Complex Berry Phase'])
passage('stanford', 'L6/over.pdf', (1, 'Observation of a gravitational', 'effect'), ['gravitational AharonovBohm effect'], xr=(0, .66))
passage('munich', 'L6/atala.pdf', (1, 'Direct Measurement of the', 'Bloch Bands'), ['Direct Measurement of the Zak phase'])
im = Image.open(D + 'L6/fo/to_82_45f2.jpg'); save('hitachi', im)
quote('bohm', 13, 'Physical Review 115, 485', '1 August 1959', '', 'Y. Aharonov and D. Bohm', 'Significance of Electromagnetic Potentials in the Quantum Theory', ['Electromagnetic Potentials'])
quote('shield', 13, 'Physical Review Letters 56, 792', '24 February 1986', '', 'Akira Tonomura, Nobuyuki Osakabe, Tsuyoshi Matsuda, Takeshi Kawasaki, Junji Endo, Shinichiro Yano and Hiroji Yamada', 'Evidence for Aharonov--Bohm Effect with Magnetic Field Completely Shielded from Electron Wave', ['Completely Shielded'])
finish()
