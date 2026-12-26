"""cards.py OUT.json : the cuttings shown on the board of Lecture 3 (card.js).
Real pieces of A. Cayley, A memoir on the theory of matrices, Phil. Trans. R. Soc. London 148, 17 (1858), pages 17, 21 and 22 (cayley.pdf from royalsocietypublishing.org, doi 10.1098/rstl.1858.0002);
two sentences of the abstract of D. M. Hunt, K. S. Dulai, J. K. Bowmaker, J. D. Mollon, Science 267, 984 (1995), set in type with their reference.
Put cayley.pdf in $PDFS and run this again; the pictures are not kept in the repository."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../engine')); from cards import *
def piece(k, page, x0, y0, x1, y1, marks, turn=0, W=667, H=878):                   # corners read off a page drawn W x H; marks in the same measure
    w, h = x1 - x0, y1 - y0; cut(k, 'cayley.pdf', page, (x0 / W, y0 / H, x1 / W, y1 / H), [((a - x0) / w, (b - y0) / h, (c - x0) / w, (d - y0) / h) for a, b, c, d in marks], 400, turn)
piece('birth', 1, 34, 364, 584, 562, [(245, 405, 372, 467), (200, 497, 424, 560)])
piece('title', 1, 34, 128, 584, 194, [])
piece('order', 5, 32, 86, 576, 138, [(490, 86, 572, 103), (36, 104, 387, 121)])
piece('fails', 6, 84, 680, 628, 736, [(465, 682, 621, 698), (88, 699, 512, 716)], turn=2.0)
quote('dna', 13, 'Science 267, 984--988', '1995', "The chemistry of John Dalton's color blindness", 'David M. Hunt, Kanwaljit S. Dulai, James K. Bowmaker, John D. Mollon', 'In experiments presented here, DNA extracted from his preserved eye tissue showed that Dalton was a deuteranope, lacking the middlewave photopigment of the retina.', ['lacking the middlewave photopigment of the retina.'])
finish()
