"""cards.py OUT.json : the cuttings shown on the board of Lecture 3 (card.js).
Real cuttings from the arXiv versions: Neubauer et al. 2009 (0902.1933), Muehlbauer et al. 2009 (0902.1968), Ritz et al. 2013 (1404.3734), Pham et al. 2024 (2404.13017), Jin et al. 2024 (2407.03959) and the
comment on it, Bechler and Masell 2026 (2610.22486). Papers without a free PDF: the sentence itself, word for word, set in type with its full reference. The marked words are the ones the lecture talks about.
The pictures are not kept in the repository; put the PDFs in $PDFS/l3 and run this again."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../engine')); from cards import *

quote('ktnot', 13, 'J. Phys. C: Solid State Physics 6, 1181', '1973', 'Ordering, metastability and phase transitions in two-dimensional systems', 'J. M. Kosterlitz and D. J. Thouless',
      'This type of phase transition cannot occur in a superconductor nor in a Heisenberg ferromagnet.', ['nor in a Heisenberg ferromagnet'])
quote('skyrme', 13, 'Nuclear Physics 31, 556', '1962', '', 'T. H. R. Skyrme', 'A Unified Field Theory of Mesons and Baryons', ['Mesons and Baryons'])
finish()
