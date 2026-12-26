"""cards.py OUT.json : the cuttings and pictures shown on the board of Lecture 7 (card.js).
Yi et al. 2023 (Phys. Rev. Research 5, L032016; arXiv 2301.06090): Creative Commons BY, figures 3 and 4 and three sentences. Onishi and Fu 2024 (Phys. Rev. X 14, 011052; arXiv 2306.00078): Creative Commons BY.
Free of copyright by age: Oeuvres de Descartes, ed. Adam and Tannery, vol. I (1897), p. XVIII, and vol. X (1908), p. 265 (archive.org).
Portraits (Wikimedia Commons): Descartes after Frans Hals 1649, Leibniz by Christoph Bernhard Francke about 1695, Dirac 1933 (Nobel Foundation): public domain. Chern is drawn by us (engine/people.js).
Not free: Yang 1977 (last page), Fukui, Hatsugai and Suzuki 2005, Dirac 1931 (title and one sentence of page 71), Kang et al. 2025, Chern 1946, Kim et al. 2025: title or one short sentence, set in type with the full reference.
The marked words are the ones the lecture talks about. The pictures are not kept in the repository; put the files in $PDFS/L7 and run this again."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../engine')); from cards import *
from PIL import ImageCms


def scan(k, f, boxes, marks=(), w=1400):                # pieces of a scanned page set under one another; boxes and marks in pixels of the scan; a mark = (number of the piece, x0, y0, x1, y1)
    im = Image.open(D + 'L7/scan/' + f).convert('RGB'); P = [im.crop(b) for b in boxes]; W, H = max(p.width for p in P), sum(p.height for p in P); out = Image.new('RGB', (W, H), 'white'); y, top = 0, []
    for p in P: out.paste(p, (0, y)); top.append(y); y += p.height
    m = [((a - boxes[i][0]) / W, (b - boxes[i][1] + top[i]) / H, (c - boxes[i][0]) / W, (d - boxes[i][1] + top[i]) / H) for i, a, b, c, d in marks]
    s = min(1, w / W); save(k, out.resize((int(W * s), int(H * s)), Image.LANCZOS) if s < 1 else out, m)


def part(k, page, box, marks=(), dpi=300):              # a piece of the article of 2023; box and marks in points of the page (612 x 792)
    W, H = 612, 792; f = lambda b: ((b[0] - box[0]) / (box[2] - box[0]), (b[1] - box[1]) / (box[3] - box[1]), (b[2] - box[0]) / (box[2] - box[0]), (b[3] - box[1]) / (box[3] - box[1])); cut(k, 'L7/yi.pdf', page, (box[0] / W, box[1] / H, box[2] / W, box[3] / H), [f(m) for m in marks], dpi)


def sheet(k, pdf, page, ends, phrases, px=.02, py=.006):  # a piece of a scanned page with a text layer: the lines from the first words to the last words, cut out in one piece
    ws = words(pdf, page); a, b = lines_of(ws, ends[0])[0], lines_of(ws, ends[1])[-1]; y0, y1 = a[1] - py, b[3] + py; col = [x for x in ws if x[2] > y0 and x[4] < y1]; x0, x1 = min(x[1] for x in col) - px, max(x[3] for x in col) + px
    cut(k, pdf, page, (x0, y0, x1, y1), [((m[0] - x0) / (x1 - x0) - .003, (m[1] - y0) / (y1 - y0) - .02, (m[2] - x0) / (x1 - x0) + .003, (m[3] - y0) / (y1 - y0) + .02) for p in phrases for m in lines_of(ws, p)], 400)


def face(k, box, h=760):                                # a portrait: box in shares of the picture; colours turned into sRGB
    im = Image.open(D + 'L7/photos/' + k + '.jpg'); icc = im.info.get('icc_profile'); im = im.convert('RGB')
    if icc: im = ImageCms.profileToProfile(im, ImageCms.ImageCmsProfile(io.BytesIO(icc)), ImageCms.createProfile('sRGB'))
    W, H = im.size; im = im.crop([int(v) for v in (box[0] * W, box[1] * H, box[2] * W, box[3] * H)]); save('face_' + k, im.resize((int(h * im.width / im.height), h), Image.LANCZOS))


# ---------- the article of 2023 ----------
passage('ytitle', 'L7/yi.pdf', (1, 'Extracting the Quantum Geometric', 'Tomography'), ['Quantum Geometric Tensor'])
part('ymap', 4, (55.0, 64.6, 113.6, 124.2), dpi=600); part('ynum', 4, (55.0, 128.2, 113.6, 186.0), dpi=600); part('yphase', 3, (474.6, 62.4, 537.8, 125.6), dpi=600); part('yhand', 3, (319.2, 61.2, 446.2, 122.8), dpi=600); part('yjump', 4, (56.0, 208.0, 303.0, 343.0), dpi=400)
passage('ysum', 'L7/yi.pdf', (4, 'Berry curvature F xy is mainly', '100 ± 002'), ['mainly localized near the ring structure', '100 ± 002'], xr=(.5, 1), pad=(.012, .0038), top=.0028)
passage('ysquare', 'L7/yi.pdf', (3, 'Red squares mark', 'phase vortices'), ['Red squares', 'phase vortices'], xr=(.5, 1))
# ---------- Descartes ----------
scan('boat', 'd1_18.jpg', [(385, 508, 1785, 816)], [(0, 1124, 630, 1752, 684), (0, 402, 692, 1752, 746), (0, 398, 754, 902, 810)])
scan('octo', 'd10_265.jpg', [(352, 1560, 1742, 1912)], [(0, 1436, 1632, 1726, 1690), (0, 362, 1704, 1726, 1764), (0, 362, 1774, 1190, 1834)]); scan('curva', 'd10_265.jpg', [(352, 1770, 1742, 1912)], [(0, 732, 1846, 1030, 1904)])
scan('dpage', 'd10_265.jpg', [(150, 430, 1900, 2640)], w=900)
# ---------- the others ----------
short('yang', 13, '``No, no, these concepts were not dreamed up. They were natural and real.\'\'', ['natural and real'])
quote('fukui', 15, 'Journal of the Physical Society of Japan 74, 1674', '2005', '', 'Takahiro Fukui, Yasuhiro Hatsugai, Hiroshi Suzuki', 'Chern Numbers in Discretized Brillouin Zone: Efficient Method of Computing (Spin) Hall Conductances', ['Chern Numbers'])
quote('dirac', 13, 'Proceedings of the Royal Society A 133, 60', '1931', '', 'P. A. M. Dirac', 'Quantised Singularities in the Electromagnetic Field', ['Quantised Singularities']); short('nature', 13, '``\\ldots one would be surprised if Nature had made no use of it.\'\'', ['one would be surprised if Nature had made no use of it'])
passage('onishi', 'L7/onishi.pdf', (1, 'Fundamental bound on topological', 'Liang Fu'), ['bound on topological gap'])
quote('kang', 13, 'Nature Physics 21, 110', '2025', '', 'Mingu Kang, Sunje Kim, Yuting Qian et al.', 'Measurements of the quantum geometric tensor in solids', ['quantum geometric tensor'])
quote('kim', 13, 'Science 388, 1050', '5 June 2025', '', 'Sunje Kim, Yoonah Chung, Yuting Qian, Soobin Park, Chris Jozwiak, Eli Rotenberg, Aaron Bostwick, Keun Su Kim and Bohm-Jung Yang', 'Direct measurement of the quantum metric tensor in solids', ['quantum metric tensor'])
quote('chern', 13, 'Annals of Mathematics 47, 85', 'January 1946', '', 'Shiing-Shen Chern', 'Characteristic Classes of Hermitian Manifolds', ['Characteristic Classes'])
# ---------- portraits ----------
face('descartes', (.05, .02, .95, .92)); face('leibniz', (.16, .05, .84, .66)); face('dirac', (.05, .03, .95, .78))
finish()
