"""cards.py OUT.json : the cuttings and pictures shown on the board of Lecture 8 (card.js).
Xie et al. 2019 (npj Quantum Information 5, 55; arXiv 1906.12019): Creative Commons BY, figures 2(b) and 3 and the title. Cardano et al. 2017 (Nature Communications 8, 15516; arXiv 1610.06322): Creative Commons BY, the title.
Small cuttings of one short phrase or a title: Shirakawa, Nobel lecture 2000, page 455; Atala et al. 2013 (arXiv 1212.0572), one line of the abstract; Meier et al. 2018 (arXiv 1802.02109) and Peng et al. 2025 (arXiv 2508.02365), the titles.
Chiang et al. 1977, Su, Schrieffer and Heeger 1979 and Zak 1989 are not free: their titles are set in type with the full reference.
Portraits (Wikimedia Commons): see PHOTOS below, with licence and author. The marked words are the ones the lecture talks about. The pictures are not kept in the repository; put the files in $PDFS/L8 and $PDFS/L6 and run this again."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../engine')); from cards import *
from PIL import ImageCms


def scan(k, f, boxes, marks=(), w=1400):                # pieces of a scanned page set under one another; boxes and marks in pixels of the scan; a mark = (number of the piece, x0, y0, x1, y1)
    im = Image.open(D + 'L8/scan/' + f).convert('RGB'); P = [im.crop(b) for b in boxes]; W, H = max(p.width for p in P), sum(p.height for p in P); out = Image.new('RGB', (W, H), 'white'); y, top = 0, []
    for p in P: out.paste(p, (0, y)); top.append(y); y += p.height
    m = [((a - boxes[i][0]) / W, (b - boxes[i][1] + top[i]) / H, (c - boxes[i][0]) / W, (d - boxes[i][1] + top[i]) / H) for i, a, b, c, d in marks]
    s = min(1, w / W); save(k, out.resize((int(W * s), int(H * s)), Image.LANCZOS) if s < 1 else out, m)


def part(k, pdf, page, box, marks=(), dpi=400):         # a piece of a page; box and marks in pixels of the page at 400 dots per inch (3400 x 4400)
    W, H = 3400, 4400; f = lambda b: ((b[0] - box[0]) / (box[2] - box[0]), (b[1] - box[1]) / (box[3] - box[1]), (b[2] - box[0]) / (box[2] - box[0]), (b[3] - box[1]) / (box[3] - box[1])); cut(k, pdf, page, (box[0] / W, box[1] / H, box[2] / W, box[3] / H), [f(m) for m in marks], dpi)


def row(k, pdf, page, ends, phrases, dpi=400, e=14):    # one printed line alone, with a white rim, so that nothing of the lines above and below is seen
    ws = words(pdf, page); a, b, c, d = lines_of(ws, ends)[0]; f = tempfile.mkdtemp() + '/p'; subprocess.run(['pdftoppm', '-r', str(dpi), '-f', str(page), '-l', str(page), '-png', '-singlefile', D + pdf, f], check=True, stderr=subprocess.DEVNULL); pg = Image.open(f + '.png').convert('RGB'); W, H = pg.size
    p = pg.crop([int(a * W) - 4, int(b * H) - 3, int(c * W) + 6, int(d * H) + 1]); w, h = p.width + 2 * e, p.height + 2 * e; im = Image.new('RGB', (w, h), 'white'); im.paste(p, (e, e)); save(k, im, [(((q[0] - a) * W + e - 2) / w, .08, ((q[2] - a) * W + e + 10) / w, .92) for t in phrases for q in lines_of(ws, t) if abs(q[1] - b) < .004])


def face(k, box, h=760):                                # a portrait: box in shares of the picture; colours turned into sRGB; never enlarged; left out when the file is not there
    f = D + 'L8/photos/' + k + '.jpg'
    if not os.path.exists(f) or os.path.getsize(f) < 9000: print('no portrait of', k); return
    im = Image.open(f); icc = im.info.get('icc_profile'); im = im.convert('RGB')
    if icc: im = ImageCms.profileToProfile(im, ImageCms.ImageCmsProfile(io.BytesIO(icc)), ImageCms.createProfile('sRGB'))
    W, H = im.size; im = im.crop([int(v) for v in (box[0] * W, box[1] * H, box[2] * W, box[3] * H)]); h = min(h, im.height); save('face_' + k, im.resize((int(h * im.width / im.height), h), Image.LANCZOS))


# ---------- portraits, Wikimedia Commons ----------
PHOTOS = dict(                                          # name: (file on Wikimedia Commons, who made it, licence, crop)
    shirakawa=('Hideki Shirakawa', 'The Japan Academy, web page of the Ministry of Education (MEXT), Japan', 'Government of Japan Standard Terms of Use 2.0, compatible with CC BY 4.0', (0, .05, 1, 1)),
    heeger=('Alan J. Heeger, 2013', 'Vogler', 'CC BY-SA 3.0', (0, .03, 1, 1)),
    peierls=('Rudolf Peierls, Goettingen 1966', 'GFHund', 'CC BY 3.0', (0, 0, 1, 1)),
    schrieffer=('John Robert Schrieffer, 1972', 'Nationaal Archief, the Netherlands', 'no known restrictions', (0, 0, 1, 1)))
for k, v in PHOTOS.items(): face(k, v[3])
# ---------- the happy mistake ----------
scan('shira', 's3.png', [(240, 2061, 1664, 2107), (240, 2167, 1664, 2215), (240, 2222, 812, 2272)], [(0, 1192, 2063, 1490, 2106), (1, 1196, 2168, 1654, 2214), (2, 250, 2224, 390, 2270)])
# ---------- the article of 2019 ----------
passage('xtitle', 'L8/xie.pdf', (1, 'Topological characterizations of an', 'SuSchriefferHeeger model'), ['SuSchriefferHeeger model'])
part('xfig', 'L8/xie.pdf', 15, (1200, 2590, 2200, 3320)); part('xrung', 'L8/xie.pdf', 15, (1196, 820, 2184, 1518))
# ---------- the others ----------
row('munich', 'L6/atala.pdf', 1, ('which models polyacetylene we measure', '0972π'), ['0972π'])
passage('atala', 'L6/atala.pdf', (1, 'Direct measurement of the Zak phase', 'Bloch bands'), ['Zak phase'])
passage('meier', 'L8/meier.pdf', (1, 'Observation of the topological', 'atomic wires'), ['topological Anderson insulator'])
passage('peng', 'L8/peng.pdf', (1, 'Breaking Peierls', 'topological design'), ['Breaking Peierls theorem'])
passage('cardano', 'L8/cardano.pdf', (1, 'Detection of Zak phases', 'photons'), ['chiral quantum walk'])
quote('ssh', 13, 'Phys. Rev. Lett. 42, 1698', '18 June 1979', '', 'W. P. Su, J. R. Schrieffer and A. J. Heeger', 'Solitons in Polyacetylene', ['Polyacetylene'])
quote('zak', 13, 'Phys. Rev. Lett. 62, 2747', '5 June 1989', '', 'J. Zak', "Berry's phase for energy bands in solids", ["Berry's phase"])
quote('chiang', 13, 'Phys. Rev. Lett. 39, 1098', '24 October 1977', '', 'C. K. Chiang, C. R. Fincher, Jr., Y. W. Park, A. J. Heeger, H. Shirakawa, E. J. Louis, S. C. Gau and Alan G. MacDiarmid', 'Electrical Conductivity in Doped Polyacetylene', ['Doped Polyacetylene'])
finish()
