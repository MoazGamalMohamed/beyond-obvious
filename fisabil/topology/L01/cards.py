"""cards.py OUT.json : the cuttings shown on the board (card.js).
Real cuttings: Klitzing's Nobel lecture (nobelprize.org PDF) and Yang et al. 2026 (arXiv, CC BY 4.0), taken from the PDF pages.
Papers without a free PDF: the sentence itself, word for word, set in type with its full reference. The marked words are the ones the lecture talks about.
The pictures are not kept in the repository; put the two PDFs in $PDFS and run this again."""
import sys, os, re, json, base64, io, subprocess, tempfile
import xml.etree.ElementTree as ET
from PIL import Image
D = os.environ.get('PDFS', '/home/user/work/dl/'); out = {}
PRE = r'''\documentclass[10pt]{article}\usepackage[T1]{fontenc}\usepackage[utf8]{inputenc}\usepackage{mathptmx,amsmath,array,xcolor}\usepackage[paperwidth=%scm,paperheight=22cm,margin=7mm]{geometry}\pagestyle{empty}\parindent0pt\linespread{1.08}\hyphenpenalty10000\begin{document}
{\footnotesize\scshape\color{black!60}%s}\hfill{\footnotesize\color{black!60}%s}\\[-1mm]\textcolor{black!30}{\rule{\linewidth}{.4pt}}\\[1.6mm]
{\raggedright\bfseries\large %s\par}\vspace{1.4mm}{\small\color{black!75}%s\par}\vspace{2.8mm}{\Large\raggedright %s\par}\end{document}'''


def save(k, im, mark=(), **o):
    b = io.BytesIO(); im.convert('RGB').save(b, 'JPEG', quality=92); out[k] = dict(src='data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode(), mark=[[round(v, 4) for v in m] for m in mark], **o); im.convert('RGB').save(f'/home/user/work/cards/{k}.jpg', quality=92)


def quote(k, w, jour, date, title, auth, text, phrases, dpi=300):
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
    if k == 'graph': marks[-1][2] += .17                                  # the number itself, set as a formula
    save(k, im.crop(box), marks)


def cut(k, pdf, page, box, marks, dpi=300):                              # box in shares of the page, marks in shares of the cutting
    f = tempfile.mkdtemp() + '/p'; subprocess.run(['pdftoppm', '-r', str(dpi), '-f', str(page), '-l', str(page), '-png', '-singlefile', D + pdf, f], check=True, stderr=subprocess.DEVNULL); im = Image.open(f + '.png').convert('RGB'); W, H = im.size
    save(k, im.crop([int(v) for v in (box[0] * W, box[1] * H, box[2] * W, box[3] * H)]), marks)


quote('kl80', 13, 'Physical Review Letters 45, 494', '11 August 1980', 'New Method for High-Accuracy Determination of the Fine-Structure Constant Based on Quantized Hall Resistance', 'K. v.\\,Klitzing, G. Dorda, and M. Pepper',
      '\\ldots\\ the Hall resistance at particular, experimentally well-defined surface carrier concentrations has fixed values which depend only on the fine-structure constant and speed of light, and is insensitive to the geometry of the device.', ['fixed values', 'insensitive to the geometry of the device'])
quote('graph', 13, 'Nature Nanotechnology 10, 965', '2015', 'Quantum Hall resistance standard in graphene devices under relaxed experimental conditions', 'R. Ribeiro-Palau \\emph{et al.}',
      'We also measured an agreement of the quantized Hall resistance in graphene and GaAs/AlGaAs with an ultimate relative uncertainty of $8.2\\times10^{-11}$.', ['graphene and GaAs/AlGaAs', 'ultimate relative uncertainty of'])
quote('deaver', 12.4, 'Physical Review Letters 7, 43', 'July 1961', 'Experimental Evidence for Quantized Flux in Superconducting Cylinders', 'Bascom S. Deaver, Jr., and William M. Fairbank, Stanford University',
      'The quantized unit we find experimentally is not $hc/e$, but $hc/2e$ within experimental error.', ['but hc/2e'])
quote('doll', 12.4, 'Physical Review Letters 7, 51', 'July 1961', 'Experimental Proof of Magnetic Flux Quantization in a Superconducting Ring', 'R. Doll and M. N\\"abauer, Bayerische Akademie der Wissenschaften',
      'It is found that the trapped magnetic flux is quantized, in units of about 40\\% of $hc/e$.', ['about 40% of hc/e'])
quote('file', 13.6, 'Physical Review Letters 10, 93', '1963', 'Observation of Persistent Current in a Superconducting Solenoid', 'J. File and R. G. Mills, Plasma Physics Laboratory, Princeton University',
      '{\\normalsize Table I, one row, and the length of each run}\\\\[1mm]\\large\\begin{tabular}{@{}lcc@{}}\\hline & Run one & Run two\\\\ Length of the run & 21 days & 37 days\\\\ Time constant (yr) & 144,500 $\\pm$ 16,300 & 119,450 $\\pm$ 8,700\\\\ \\hline\\end{tabular}', ['37 days', '144,500', '119,450'])
for k, f, box, marks in [('nobel', 'c1.png', (75, 395, 1310, 588), [[.094, .03, .975, .25], [0, .26, .975, .48], [0, .5, .985, .72], [0, .74, .09, .97]]), ('fig10', 'c2.png', (55, 40, 800, 853), [])]:
    im = Image.open(D + f).convert('L'); im = im.crop(box); im = im.resize((im.width * 2, im.height * 2), Image.LANCZOS); save(k, im, marks)
cut('yang', 'yang2026.pdf', 5, (.06, .30, .512, .722), [[.585, .455, .965, .545]])
json.dump(out, open(sys.argv[1], 'w')); print({k: (Image.open(f'/home/user/work/cards/{k}.jpg').size, v['mark']) for k, v in out.items()})
