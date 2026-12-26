"""cards.py OUT.json : the cuttings shown on the board of Lecture 5 (card.js).
E. N. Lorenz, Deterministic Nonperiodic Flow, J. Atmos. Sci. 20, 130 (1963): title, some rows of Table 1 and Table 2 (page 136), the acknowledgment (page 141): lorenz.pdf from the journal (journals.ametsoc.org, free to read).
Put the file in $PDFS and run this again; the pictures are not kept in the repository."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../engine')); from cards import *; import cards
def piece(k, page, x0, y0, x1, y1, marks, W=1770, H=2335):              # corners read off a page drawn W x H; marks in the same measure
    w, h = x1 - x0, y1 - y0; cut(k, 'lorenz.pdf', page, (x0 / W, y0 / H, x1 / W, y1 / H), [((a - x0) / w, (b - y0) / h, (c - x0) / w, (d - y0) / h) for a, b, c, d in marks], 400)
piece('ltitle', 1, 440, 385, 1340, 600, [])
piece('table1', 7, 160, 1275, 880, 1949, [(740, 1852, 818, 1876)])
piece('table2', 7, 890, 1050, 1235, 1251, [(1158, 1131, 1226, 1155)])
piece('thanks', 12, 900, 1000, 1610, 1220, [(960, 1118, 1595, 1143)])
finish()
