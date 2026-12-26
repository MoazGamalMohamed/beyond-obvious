"""cards.py OUT.json : the cuttings shown on the board of Lecture 4 (card.js).
A. Cauchy, Methode generale pour la resolution des systemes d'equations simultanees, C. R. Acad. Sci. Paris 25, 536 (18 October 1847), pages 536 and 537: cauchy.pdf = archive.org/details/comptes-rendus-hebdomadaires-academie-des-sciences_1847-10-18_25_16 (public domain).
R. M. Macnab, D. E. Koshland, The gradient-sensing mechanism in bacterial chemotaxis, Proc. Natl. Acad. Sci. USA 69, 2509 (1972), title, one sentence of the abstract, and two parts of Fig. 2: mk.pdf from PubMed Central, PMC426976.
Put both files in $PDFS and run this again; the pictures are not kept in the repository."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../engine')); from cards import *; import cards
def piece(k, pdf, page, W, H, x0, y0, x1, y1, marks):                   # corners read off a page drawn W x H; marks in the same measure
    w, h = x1 - x0, y1 - y0; cut(k, pdf, page, (x0 / W, y0 / H, x1 / W, y1 / H), [((a - x0) / w, (b - y0) / h, (c - x0) / w, (d - y0) / h) for a, b, c, d in marks], 400)
piece('cauchy', 'cauchy.pdf', 24, 764, 996, 172, 121, 692, 170, [])
piece('step', 'cauchy.pdf', 25, 754, 993, 64, 62, 584, 230, [(176, 90, 470, 113), (113, 146, 536, 172)])
piece('repeat', 'cauchy.pdf', 25, 754, 993, 64, 405, 584, 501, [(230, 425, 512, 443), (271, 464, 402, 482)])
piece('mktitle', 'mk.pdf', 1, 1118, 1464, 88, 196, 790, 296, [])
piece('mksense', 'mk.pdf', 1, 1118, 1464, 86, 576, 533, 642, [(203, 593, 529, 608), (88, 609, 529, 624), (88, 625, 134, 641)])
f = tempfile.mkdtemp(); subprocess.run(['pdfimages', '-f', '2', '-l', '2', '-png', cards.D + 'mk.pdf', f + '/m'], check=True); im = Image.open(f + '/m-001.png').convert('RGB')
save('tracks_up', im.crop((0, 0, 1001, 735))); save('tracks_same', im.crop((0, 757, 1001, 1487)))
finish()
