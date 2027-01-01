"""cards.py: cuttings from papers for card.js. LNN/cards.py names the passages and calls these tools.
quote   the sentence itself, word for word, set in type with its full reference (papers without a free PDF); the phrases are marked
only    a short sentence alone, nothing of the text round it
cut     a piece of a PDF page; marks in shares of the piece.  passage: the same, but finds the piece and the marks from the words
PDFs lie in $PDFS, the pictures also go to $CARDJPG to be looked at"""
import sys, os, re, json, base64, io, subprocess, tempfile
import xml.etree.ElementTree as ET
from PIL import Image
D = os.environ.get('PDFS', '/home/user/work/dl/'); JPG = os.environ.get('CARDJPG', '/home/user/work/cards'); out = {}
PRE = r'''\documentclass[10pt]{article}\usepackage[T1]{fontenc}\usepackage[utf8]{inputenc}\usepackage{mathptmx,amsmath,array,xcolor}\usepackage[paperwidth=%scm,paperheight=22cm,margin=7mm]{geometry}\pagestyle{empty}\parindent0pt\linespread{1.08}\hyphenpenalty10000\begin{document}
{\footnotesize\scshape\color{black!60}%s}\hfill{\footnotesize\color{black!60}%s}\\[-1mm]\textcolor{black!30}{\rule{\linewidth}{.4pt}}\\[1.6mm]
{\raggedright\bfseries\large %s\par}\vspace{1.4mm}{\small\color{black!75}%s\par}\vspace{2.8mm}{\Large\raggedright %s\par}\end{document}'''


def save(k, im, mark=(), **o):
    b = io.BytesIO(); im.convert('RGB').save(b, 'JPEG', quality=92); out[k] = dict(src='data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode(), mark=[[round(v, 4) for v in m] for m in mark], **o); im.convert('RGB').save(f'{JPG}/{k}.jpg', quality=92)


def quote(k, w, jour, date, title, auth, text, phrases, dpi=300, wide=0):
    d = tempfile.mkdtemp(); open(d + '/a.tex', 'w').write(PRE % (w, jour, date, title, auth, text)); r = subprocess.run(['pdflatex', '-interaction=nonstopmode', '-halt-on-error', 'a.tex'], cwd=d, capture_output=True, text=True, errors='replace')
    if r.returncode: sys.exit(r.stdout[-1500:])
    subprocess.run(['pdftoppm', '-r', str(dpi), '-png', '-singlefile', 'a.pdf', 'a'], cwd=d, check=True); subprocess.run(['pdftotext', '-bbox', 'a.pdf', 'a.html'], cwd=d, check=True)
    im = Image.open(d + '/a.png').convert('L'); W, H = im.size; bb = im.point(lambda v: 255 * (v < 200)).getbbox(); m = int(.35 / 2.54 * dpi); box = (0, max(0, bb[1] - m), W, min(H, bb[3] + m)); s = dpi / 72
    t = re.sub(r'&(?!amp;|lt;|gt;|quot;)', '&amp;', open(d + '/a.html', encoding='utf8').read()); ws = [(m2[5], *[float(m2[i]) * s for i in (1, 2, 3, 4)]) for m2 in re.finditer(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>', t)]
    cln = lambda x: re.sub(r'[^\w./±−-]', '', x).strip('.,').lower(); marks = []
    for ph in phrases:
        p = [cln(x) for x in ph.split()]; c = [cln(x[0]) for x in ws]; hit = next((i for i in range(len(c)) if c[i:i + len(p)] == p), None)
        if hit is None: sys.exit(f'{k}: phrase not found: {ph}\n{c}')
        rows = []
        for x in ws[hit:hit + len(p)]:
            if rows and abs(rows[-1][1] - x[2]) < 14: r0 = rows[-1]; r0[2] = max(r0[2], x[3]); r0[3] = max(r0[3], x[4]); r0[1] = min(r0[1], x[2])
            else: rows.append([x[1], x[2], x[3], x[4]])
        h = box[3] - box[1]; marks += [[(a - 5) / W, (b - 2 - box[1]) / h, (c2 + 5) / W, (e + 2 - box[1]) / h] for a, b, c2, e in rows]
    if wide: marks[-1][2] += wide                                           # a formula after the last words is marked too
    save(k, im.crop(box), marks)


def short(k, w, text, phrases=(), wide=0):                                  # a few words of a paper that is not free to copy, set in type; the full reference stands beside the card on the board
    global PRE; keep = PRE; PRE = keep.split('{\\footnotesize')[0].replace('\\pagestyle', '\\usepackage{lmodern}\\pagestyle') + '%.0s%.0s%.0s%.0s{\\LARGE\\raggedright %s\\par}\\end{document}'
    try: quote(k, w, '', '', '', '', text, phrases, wide=wide)
    finally: PRE = keep


def plots():                                                               # our own drawing of measured points: framed axes and the letters of the notes
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    plt.rcParams.update({'font.family': 'cmr10', 'mathtext.fontset': 'cm', 'axes.formatter.use_mathtext': True, 'axes.unicode_minus': False, 'font.size': 15, 'axes.linewidth': 1.4, 'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.top': True, 'ytick.right': True, 'xtick.major.size': 7, 'ytick.major.size': 7, 'xtick.major.width': 1.2, 'ytick.major.width': 1.2, 'legend.frameon': False}); return plt


def drawn(k, f, dpi=100, marks=()): d = tempfile.mkdtemp() + '/f.png'; f.savefig(d, dpi=dpi); save(k, Image.open(d).convert('RGB'), marks)


def data(k): return json.load(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[0])), 'data', k + '.json'), encoding='utf8'))      # points read from a printed figure, kept beside the lecture


def fit(k, r):                                                             # white paper round a card until width / height = r; the marks move with the words
    im = Image.open(io.BytesIO(base64.b64decode(out[k]['src'].split(',')[1]))).convert('RGB'); w, h = im.size; W, H = max(w, round(h * r)), max(h, round(w / r)); x, y = (W - w) // 2, (H - h) // 2
    o = Image.new('RGB', (W, H), 'white'); o.paste(im, (x, y)); save(k, o, [((a * w + x) / W, (b * h + y) / H, (c * w + x) / W, (d * h + y) / H) for a, b, c, d in out[k]['mark']])


def cut(k, pdf, page, box, marks, dpi=300, wipe=()):                     # box in shares of the page, marks in shares of the cutting; wipe = corners (shares of the cutting) painted white: the letter of a neighbouring panel
    f = tempfile.mkdtemp() + '/p'; subprocess.run(['pdftoppm', '-r', str(dpi), '-f', str(page), '-l', str(page), '-png', '-singlefile', D + pdf, f], check=True, stderr=subprocess.DEVNULL); im = Image.open(f + '.png').convert('RGB'); W, H = im.size
    c = im.crop([int(v) for v in (box[0] * W, box[1] * H, box[2] * W, box[3] * H)])
    for a in wipe: c.paste('white', [int(v) for v in (a[0] * c.width, a[1] * c.height, a[2] * c.width, a[3] * c.height)])
    save(k, c, marks)


def words(pdf, page):                                                    # every word of a page with its box in shares of the page
    f = tempfile.mkdtemp() + '/p.html'; subprocess.run(['pdftotext', '-bbox', '-f', str(page), '-l', str(page), D + pdf, f], check=True, stderr=subprocess.DEVNULL); t = open(f, encoding='utf8').read(); m = re.search(r'<page width="([\d.]+)" height="([\d.]+)"', t); W, H = float(m[1]), float(m[2])
    return [(x[5], float(x[1]) / W, float(x[2]) / H, float(x[3]) / W, float(x[4]) / H) for x in re.finditer(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word', t)]


def lines_of(ws, phrase, must=1):        # boxes, one per printed line, that hold the phrase; (a, b) = everything from the words a to the words b
    phrase, to = phrase if isinstance(phrase, tuple) else (phrase, ''); cln = lambda x: re.sub(r'[^\w]', '', x).lower(); p = [cln(x) for x in phrase.split()]; c = [cln(x[0]) for x in ws]; i = next((i for i in range(len(c)) if c[i:i + len(p)] == p), None)
    n = len(p)
    if i is not None and to: q = [cln(x) for x in to.split()]; j = next(j for j in range(i, len(c)) if c[j:j + len(q)] == q); n = j + len(q) - i
    if i is None:
        if must: sys.exit('not on this page: ' + phrase)
        return None
    R = []
    for _, a, b, x, y in ws[i:i + n]:
        if R and R[-1][1] - .002 < (b + y) / 2 < R[-1][3] + .002 and a > R[-1][0]: R[-1] = [R[-1][0], min(R[-1][1], b), max(R[-1][2], x), max(R[-1][3], y)]     # signs set higher or lower belong to the line
        else: R.append([a, b, x, y])
    return R


def passage(k, pdf, parts, phrases, pad=(.012, .001), dpi=300, gap=.012, rim=.008, xr=(0, 1), top=0):   # parts = [(page, first words, last words), ...]: the lines between them, set under one another when the sentence runs over a page; the phrases are marked; top = height of a strip at the upper edge that is painted white (feet of letters of the line above); xr = the column (shares of the page)
    if isinstance(parts, tuple): parts = [parts]
    P = []
    for page, first, last in parts:
        ws = [x for x in words(pdf, page) if x[1] >= xr[0] and x[3] <= xr[1]]; y0, y1 = lines_of(ws, first)[0][1] - pad[1], lines_of(ws, last)[-1][3] + pad[1]; col = [x for x in ws if x[2] > y0 and x[4] < y1]; P.append([page, ws, min(x[1] for x in col) - pad[0], y0, max(x[3] for x in col) + pad[0], y1])
    w = max(p[4] - p[2] for p in P); H = sum(p[5] - p[3] for p in P) + gap * (len(P) - 1) + 2 * rim; im, marks, y = None, [], rim
    for page, ws, x0, y0, x1, y1 in P:
        f = tempfile.mkdtemp() + '/p'; subprocess.run(['pdftoppm', '-r', str(dpi), '-f', str(page), '-l', str(page), '-png', '-singlefile', D + pdf, f], check=True, stderr=subprocess.DEVNULL); pg = Image.open(f + '.png').convert('RGB'); W, Z = pg.size; im = im or Image.new('RGB', (int(w * W), int(H * Z)), 'white'); im.paste(pg.crop((int(x0 * W), int(y0 * Z), int((x0 + w) * W), int(y1 * Z))), (0, int(y * Z))); top and im.paste('white', (0, int(y * Z), im.size[0], int((y + top) * Z)))
        for ph in phrases:
            for m in (lines_of(ws, ph, 0) or []):
                if y0 < m[1] < y1: marks.append([(m[0] - x0) / w - .004, (y + m[1] - y0) / H - .008, (m[2] - x0) / w + .004, (y + m[3] - y0) / H + .008])
        y += y1 - y0 + gap
    if len(marks) < len(phrases): sys.exit(f'{k}: a phrase was not found')
    save(k, im, marks)


def only(k, pdf, page, ends, phrases, dpi=400, px=.006, py=.003):          # a short sentence alone: only the words from ends[0] to ends[1], line under line, nothing of the text round it
    ws = words(pdf, page); L = lines_of(ws, ends); f = tempfile.mkdtemp() + '/p'; subprocess.run(['pdftoppm', '-r', str(dpi), '-f', str(page), '-l', str(page), '-png', '-singlefile', D + pdf, f], check=True, stderr=subprocess.DEVNULL); pg = Image.open(f + '.png').convert('RGB'); W, H = pg.size
    P = [pg.crop([int(v) for v in ((a - px) * W, (b - py) * H, (c + px) * W, (d + py) * H)]) for a, b, c, d in L]; w, h = max(p.width for p in P), sum(p.height for p in P); im = Image.new('RGB', (w, h), P[0].getpixel((2, 2))); y, m = 0, []
    for p, (a, b, c, d) in zip(P, L):
        im.paste(p, (0, y)); m += [((q[0] - a + px) * W / w - .003, (y + (q[1] - b + py) * H) / h - .01, (q[2] - a + px) * W / w + .003, (y + (q[3] - b + py) * H) / h + .01) for t in phrases for q in lines_of(ws, t) if b - .001 < (q[1] + q[3]) / 2 < d + .001]; y += p.height
    save(k, im, m)


def finish():
    json.dump(out, open(sys.argv[1], 'w')); print({k: (Image.open(f'{JPG}/{k}.jpg').size, len(v['mark'])) for k, v in out.items()})

