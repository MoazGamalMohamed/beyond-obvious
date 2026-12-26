"""cards.py OUT.json : the cuttings shown on the board of Lecture 6 (card.js).
S. Linnainmaa, Algoritmin kumulatiivinen pyoristysvirhe yksittaisten pyoristysvirheiden Taylor-kehitelmana, master's thesis, University of Helsinki 1970: title page, algorithm L, step L12 (page 27) and step L20 (page 28);
the scan is at people.idsia.ch/~juergen/linnainmaa1970thesis.pdf. Put it as thesis.pdf in $PDFS and run this again; the pictures are not kept in the repository."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../engine')); from cards import *; import cards
def piece(k, page, x0, y0, x1, y1, marks, W=662, H=936):               # corners read off a page drawn W x H; marks in the same measure
    w, h = x1 - x0, y1 - y0; cut(k, 'thesis.pdf', page, (x0 / W, y0 / H, x1 / W, y1 / H), [((a - x0) / w, (b - y0) / h, (c - x0) / w, (d - y0) / h) for a, b, c, d in marks], 400)
piece('title', 1, 80, 160, 600, 420, [])
piece('l12', 30, 100, 452, 545, 526, [(150, 500, 505, 524)])
piece('l20', 31, 100, 82, 560, 146, [(150, 104, 540, 142)])
finish()
