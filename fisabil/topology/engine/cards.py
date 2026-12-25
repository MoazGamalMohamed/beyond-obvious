"""cards.py: cuttings from papers for card.js. LNN/cards.py names the passages and calls these tools.
quote   the sentence itself, word for word, set in type with its full reference (papers without a free PDF); the phrases are marked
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


def cut(k, pdf, page, box, marks, dpi=300):                              # box in shares of the page, marks in shares of the cutting
    f = tempfile.mkdtemp() + '/p'; subprocess.run(['pdftoppm', '-r', str(dpi), '-f', str(page), '-l', str(page), '-png', '-singlefile', D + pdf, f], check=True, stderr=subprocess.DEVNULL); im = Image.open(f + '.png').convert('RGB'); W, H = im.size
    save(k, im.crop([int(v) for v in (box[0] * W, box[1] * H, box[2] * W, box[3] * H)]), marks)


def words(pdf, page):                                                    # every word of a page with its box in shares of the page
    f = tempfile.mkdtemp() + '/p.html'; subprocess.run(['pdftotext', '-bbox', '-f', str(page), '-l', str(page), D + pdf, f], check=True, stderr=subprocess.DEVNULL); t = open(f, encoding='utf8').read(); m = re.search(r'<page width="([\d.]+)" height="([\d.]+)"', t); W, H = float(m[1]), float(m[2])
    return [(x[5], float(x[1]) / W, float(x[2]) / H, float(x[3]) / W, float(x[4]) / H) for x in re.finditer(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word', t)]


def lines_of(ws, phrase):                                                # boxes, one per printed line, that hold the phrase
    cln = lambda x: re.sub(r'[^\w]', '', x).lower(); p = [cln(x) for x in phrase.split()]; c = [cln(x[0]) for x in ws]; i = next((i for i in range(len(c)) if c[i:i + len(p)] == p), None)
    if i is None: sys.exit('not on this page: ' + phrase)
    R = []
    for _, a, b, x, y in ws[i:i + len(p)]:
        if R and abs(R[-1][1] - b) < .006: R[-1][2] = max(R[-1][2], x); R[-1][3] = max(R[-1][3], y)
        else: R.append([a, b, x, y])
    return R


def passage(k, pdf, page, first, last, phrases, pad=(.012, .008), dpi=300):       # the lines from the words `first` to the words `last`, the phrases marked
    ws = words(pdf, page); a, b = lines_of(ws, first), lines_of(ws, last); y0, y1 = a[0][1] - pad[1], b[-1][3] + pad[1]; col = [x for x in ws if y0 < x[2] < y1]; x0, x1 = min(x[1] for x in col) - pad[0], max(x[3] for x in col) + pad[0]; w, h = x1 - x0, y1 - y0
    cut(k, pdf, page, (x0, y0, x1, y1), [[(m[0] - x0) / w - .004, (m[1] - y0) / h - .01, (m[2] - x0) / w + .004, (m[3] - y0) / h + .01] for ph in phrases for m in lines_of(ws, ph)], dpi)


def finish():
    json.dump(out, open(sys.argv[1], 'w')); print({k: (Image.open(f'{JPG}/{k}.jpg').size, len(v['mark'])) for k, v in out.items()})

