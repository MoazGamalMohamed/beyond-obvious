"""cards.py OUT.json : the cuttings shown on the board of Lecture 12 (card.js).
Real cuttings from two open articles (CC BY 4.0): Li et al., arXiv:2509.08701 (2025) and Yu et al., arXiv:2511.00156 (2025). Madathil et al., arXiv:2306.03704 (CC BY 4.0): one sentence, set in type.
Papers without a free PDF: the title, with the full reference. The pictures are not kept in the repository; put the PDFs in $PDFS/l12 and run this again."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../engine')); from cards import *

L, Y = 'l12/2509.08701.pdf', 'l12/2511.00156.pdf'
cut('li', L, 1, (.10, .118, .90, .2465), [], 300)                          # title and authors
cut('chip', L, 13, (.150, .3005, .3925, .4235), [], 600)                  # Fig. 1b: the chip with two rings
cut('pump', L, 14, (.137, .318, .432, .4315), [], 600)                    # Fig. 2b: the charge that leaves at the inner and at the outer edge
cut('yu', Y, 1, (.10, .078, .905, .190), [], 300)                         # title and authors
for k, x in ((1, .1588), (2, .3541), (4, .5482)): cut(f'lane{k}', Y, 17, (x, .2584, x + .1671, .4452), [], 600)      # Fig. 2h-j: one, two and four edge channels, 200 nm wide
quote('laughlin', 11, 'Physical Review B 23, 5632', '1981', '', 'R. B. Laughlin', 'Quantized Hall conductivity in two dimensions', ['Quantized Hall conductivity'])
quote('halperin', 12, 'Physical Review B 25, 2185', '1982', '', 'B. I. Halperin', 'Quantized Hall conductance, current-carrying edge states, and the existence of extended states in a two-dimensional disordered potential', ['current-carrying edge states'])
quote('gale', 11, 'The American Mathematical Monthly 86, 818', '1979', '', 'David Gale', 'The Game of Hex and the Brouwer Fixed-Point Theorem', ['The Game of Hex'])
quote('madathil', 12, 'arXiv:2306.03704', '2023', 'Delocalization and Universality of the Fractional Quantum Hall Plateau-to-Plateau Transitions', 'P. T. Madathil, K. A. Villegas Rosales, C. T. Tai et al.', '… a scaling picture with a single extended state, characterized by a power-law divergence of the localization length …', ['a single extended state', 'power-law divergence'])
finish()
