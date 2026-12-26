"""cards.py OUT.json : the cuttings shown on the board of Lecture 7 (card.js).
hubble.pdf  E. Hubble, A relation between distance and radial velocity among extra-galactic nebulae, Proc. Natl. Acad. Sci. 15, 168-173 (1929); scan with the six pages 168-173 (more than 95 years old, public domain in the USA)
h0dn.pdf    H0DN Collaboration, The Local Distance Network, Astron. Astrophys. 708, A166 (2026), licence CC BY 4.0
Put both in $PDFS and run this again; the pictures are not kept in the repository."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../engine')); from cards import *; import cards
def piece(k, page, x0, y0, x1, y1, marks, W=721, H=1109):              # corners read off a page drawn W x H; marks in the same measure
    w, h = x1 - x0, y1 - y0; cut(k, 'hubble.pdf', page, (x0 / W, y0 / H, x1 / W, y1 / H), [((a - x0) / w, (b - y0) / h, (c - x0) / w, (d - y0) / h) for a, b, c, d in marks], 450)
piece('title', 1, 140, 440, 640, 565, [])
piece('table', 2, 80, 203, 585, 629, [(296, 262, 345, 632), (366, 262, 420, 632)])
piece('equation', 3, 140, 438, 645, 548, [(210, 522, 575, 544)])
piece('result', 3, 205, 620, 610, 702, [(222, 686, 345, 701)])
piece('residuals', 4, 80, 736, 585, 773, [(420, 738, 540, 754)])
piece('figure', 5, 190, 345, 590, 586, [])
piece('test', 6, 80, 335, 585, 481, [(388, 371, 580, 389), (84, 390, 245, 407), (84, 462, 430, 480)])
quote('today', 13, 'Astron. Astrophys. 708, A166', '10 April 2026', r'The Local Distance Network: A community consensus report on the measurement of the Hubble constant at $\sim$1\% precision', 'H0DN Collaboration', r'The baseline result is $H_0=73.50\pm0.81$ km\,s$^{-1}$\,Mpc$^{-1}$, 7.1$\sigma$ from the early Universe plus $\Lambda$CDM result $67.24\pm0.35$ km\,s$^{-1}$\,Mpc$^{-1}$', [])
finish()
